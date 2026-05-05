#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
扫描引擎模块
负责扫描和识别AI软件缓存文件
"""

import os
import sys
import threading
from pathlib import Path
from typing import List, Dict, Set, Any, Optional
import yaml
import logging
from concurrent.futures import ThreadPoolExecutor, as_completed
from PyQt5.QtCore import QObject, pyqtSignal

logger = logging.getLogger(__name__)


class ScanEngine(QObject):
    """扫描引擎类"""
    
    scan_progress = pyqtSignal(int, int, str)  # 当前数, 总数, 当前路径
    scan_completed = pyqtSignal(dict)
    scan_error = pyqtSignal(str)
    
    def __init__(self, config_path: str = None):
        super().__init__()
        self.config = self._load_config(config_path)
        self.scanned_files = []
        self.is_scanning = False
        self.should_stop = False
    
    def _load_config(self, config_path: str = None) -> Dict:
        """加载配置文件"""
        if config_path is None:
            if getattr(sys, 'frozen', False):
                base_path = sys._MEIPASS
            else:
                base_path = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
            config_path = os.path.join(base_path, "config", "config.yaml")
        
        try:
            with open(config_path, 'r', encoding='utf-8') as f:
                return yaml.safe_load(f)
        except Exception as e:
            logger.error(f"加载配置文件失败: {e}")
            return self._get_default_config()
    
    def _get_default_config(self) -> Dict:
        """获取默认配置"""
        return {
            "scan": {
                "default_drives": ["C:"],
                "scan_all_drives": False,
                "exclude_system_directories": ["C:\\Windows", "C:\\Program Files", "C:\\Program Files (x86)"]
            },
            "ai_software": {
                "stable_diffusion": {
                    "name": "Stable Diffusion",
                    "paths": ["%USERPROFILE%\\.stable-diffusion-webui", "%USERPROFILE%\\.automatic1111", "%USERPROFILE%\\ComfyUI", "%LOCALAPPDATA%\\ComfyUI"],
                    "cache_extensions": [".cache", ".tmp", ".temp", ".log", ".jsonl"],
                    "protect_extensions": [".safetensors", ".ckpt", ".pt", ".pth", ".onnx"]
                },
                "ollama": {
                    "name": "Ollama",
                    "paths": ["%USERPROFILE%\\.ollama", "%LOCALAPPDATA%\\Ollama"],
                    "cache_extensions": [".cache", ".tmp", ".log"],
                    "protect_extensions": [".gguf", ".bin"]
                },
                "lm_studio": {
                    "name": "LM Studio",
                    "paths": ["%USERPROFILE%\\.lm-studio", "%APPDATA%\\LM Studio"],
                    "cache_extensions": [".cache", ".tmp", ".log"],
                    "protect_extensions": [".gguf", ".bin", ".safetensors"]
                },
                "doubao": {
                    "name": "豆包",
                    "paths": ["%APPDATA%\\Doubao", "%LOCALAPPDATA%\\Doubao"],
                    "cache_extensions": [".cache", ".tmp", ".log"]
                },
                "wenxin": {
                    "name": "文心一言",
                    "paths": ["%APPDATA%\\wenxin", "%LOCALAPPDATA%\\wenxin"],
                    "cache_extensions": [".cache", ".tmp", ".log"]
                },
                "sparkdesk": {
                    "name": "讯飞星火",
                    "paths": ["%APPDATA%\\SparkDesk", "%LOCALAPPDATA%\\SparkDesk"],
                    "cache_extensions": [".cache", ".tmp", ".log"]
                },
                "jianying": {
                    "name": "剪映",
                    "paths": ["%USERPROFILE%\\AppData\\Local\\JianyingPro", "%APPDATA%\\JianyingPro"],
                    "cache_extensions": [".cache", ".tmp", ".log", ".prproj"]
                }
            },
            "file_categories": {
                "ai_painting_cache": {
                    "name": "AI绘画缓存",
                    "extensions": [".cache", ".tmp", ".temp"],
                    "keywords": ["cache", "temp", "output"]
                },
                "model_temp": {
                    "name": "大模型临时缓存",
                    "extensions": [".tmp", ".temp", ".cache"],
                    "keywords": ["session", "temp", "inference"]
                },
                "logs": {
                    "name": "日志文件",
                    "extensions": [".log", ".txt"],
                    "keywords": ["log", "error", "debug"]
                },
                "thumbnails": {
                    "name": "缩略图缓存",
                    "extensions": [".jpg", ".png", ".webp"],
                    "keywords": ["thumb", "preview", "cache"]
                },
                "install_residual": {
                    "name": "安装包残留",
                    "keywords": ["backup", "old", "update"]
                },
                "temp_files": {
                    "name": "冗余临时文件",
                    "extensions": [".tmp", ".temp", ".swp"]
                }
            },
            "whitelist": {"paths": [], "extensions": [], "keywords": []},
            "schedule": {"enabled": False, "interval": "weekly", "threshold_gb": 10},
            "ui": {"theme": "light", "language": "zh_CN"}
        }
    
    def _expand_path(self, path: str) -> str:
        """展开环境变量路径"""
        return os.path.expandvars(path)
    
    def _is_should_exclude(self, path: str) -> bool:
        """检查路径是否应该排除"""
        exclude_dirs = self.config.get("scan", {}).get("exclude_system_directories", [])
        for exclude in exclude_dirs:
            if path.lower().startswith(exclude.lower()):
                return True
        return False
    
    def _is_whitelisted(self, path: str) -> bool:
        """检查是否在白名单中"""
        whitelist = self.config.get("whitelist", {})
        whitelist_paths = whitelist.get("paths", [])
        for wp in whitelist_paths:
            if path.lower().startswith(wp.lower()):
                return True
        return False
    
    def _categorize_file(self, file_path: str, software_info: Dict = None) -> str:
        """分类文件"""
        categories = self.config.get("file_categories", {})
        file_ext = os.path.splitext(file_path)[1].lower()
        file_name = os.path.basename(file_path).lower()
        
        for cat_key, cat_info in categories.items():
            ext_list = cat_info.get("extensions", [])
            keyword_list = cat_info.get("keywords", [])
            
            if file_ext in ext_list:
                return cat_info.get("name", "其他")
            
            for keyword in keyword_list:
                if keyword in file_name:
                    return cat_info.get("name", "其他")
        
        return "其他"
    
    def _is_protected_file(self, file_path: str, software_info: Dict = None) -> bool:
        """检查文件是否受保护"""
        if software_info:
            protect_exts = software_info.get("protect_extensions", [])
            file_ext = os.path.splitext(file_path)[1].lower()
            if file_ext in protect_exts:
                return True
        return False
    
    def _scan_directory(self, directory: str, software_info: Dict = None, progress_callback=None) -> List[Dict]:
        """扫描单个目录"""
        files = []
        try:
            for root, dirs, filenames in os.walk(directory):
                if self.should_stop:
                    break
                
                if self._is_should_exclude(root) or self._is_whitelisted(root):
                    continue
                
                for filename in filenames:
                    if self.should_stop:
                        break
                    
                    file_path = os.path.join(root, filename)
                    try:
                        if os.path.isfile(file_path):
                            file_size = os.path.getsize(file_path)
                            category = self._categorize_file(file_path, software_info)
                            is_protected = self._is_protected_file(file_path, software_info)
                            
                            file_info = {
                                "path": file_path,
                                "name": filename,
                                "size": file_size,
                                "category": category,
                                "is_protected": is_protected,
                                "software": software_info.get("name", "未知") if software_info else "未知",
                                "modified_time": os.path.getmtime(file_path)
                            }
                            files.append(file_info)
                            
                            if progress_callback:
                                progress_callback(file_path)
                    except Exception as e:
                        logger.warning(f"读取文件 {file_path} 失败: {e}")
                        continue
        except Exception as e:
            logger.error(f"扫描目录 {directory} 失败: {e}")
        
        return files
    
    def start_scan(self, scan_all_drives: bool = False, custom_paths: List[str] = None):
        """开始扫描"""
        if self.is_scanning:
            return
        
        self.is_scanning = True
        self.should_stop = False
        self.scanned_files = []
        
        def scan_thread():
            try:
                all_files = []
                all_paths_to_scan = []
                
                ai_software = self.config.get("ai_software", {})
                
                for software_key, software_info in ai_software.items():
                    paths = software_info.get("paths", [])
                    for path_pattern in paths:
                        expanded_path = self._expand_path(path_pattern)
                        if os.path.exists(expanded_path):
                            all_paths_to_scan.append((expanded_path, software_info))
                
                custom_paths_list = custom_paths or []
                for custom_path in custom_paths_list:
                    if os.path.exists(custom_path):
                        all_paths_to_scan.append((custom_path, None))
                
                total_paths = len(all_paths_to_scan)
                current_count = 0
                
                for path, software_info in all_paths_to_scan:
                    if self.should_stop:
                        break
                    
                    def progress(path):
                        nonlocal current_count
                        current_count += 1
                        self.scan_progress.emit(current_count, total_paths * 100, path)
                    
                    files = self._scan_directory(path, software_info, progress)
                    all_files.extend(files)
                
                result = {
                    "files": all_files,
                    "total_size": sum(f["size"] for f in all_files),
                    "total_count": len(all_files)
                }
                
                self.scanned_files = all_files
                self.scan_completed.emit(result)
                
            except Exception as e:
                logger.error(f"扫描过程出错: {e}")
                self.scan_error.emit(str(e))
            finally:
                self.is_scanning = False
        
        thread = threading.Thread(target=scan_thread)
        thread.daemon = True
        thread.start()
    
    def stop_scan(self):
        """停止扫描"""
        self.should_stop = True
    
    def get_scan_results(self) -> List[Dict]:
        """获取扫描结果"""
        return self.scanned_files
