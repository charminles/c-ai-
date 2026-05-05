#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
清理管理器模块
负责文件清理操作和安全保障
"""

import os
import shutil
import logging
import threading
from datetime import datetime
from typing import List, Dict
from PyQt5.QtCore import QObject, pyqtSignal

logger = logging.getLogger(__name__)


class CleanManager(QObject):
    """清理管理器类"""
    
    clean_progress = pyqtSignal(int, int, str)  # 当前数, 总数, 当前文件
    clean_completed = pyqtSignal(dict)
    clean_error = pyqtSignal(str)
    
    def __init__(self):
        super().__init__()
        self.is_cleaning = False
        self.should_stop = False
        self.clean_log = []
    
    def _format_size(self, size_bytes: int) -> str:
        """格式化文件大小"""
        for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
            if size_bytes < 1024.0:
                return f"{size_bytes:.2f} {unit}"
            size_bytes /= 1024.0
        return f"{size_bytes:.2f} PB"
    
    def _log_action(self, action: str, file_path: str, success: bool, message: str = ""):
        """记录操作日志"""
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "action": action,
            "path": file_path,
            "success": success,
            "message": message
        }
        self.clean_log.append(log_entry)
        
        if success:
            logger.info(f"{action}: {file_path} - {message}")
        else:
            logger.error(f"{action}: {file_path} - {message}")
    
    def _delete_file(self, file_path: str) -> tuple:
        """删除单个文件"""
        try:
            if os.path.isfile(file_path):
                file_size = os.path.getsize(file_path)
                os.remove(file_path)
                return True, file_size, "删除成功"
            else:
                return False, 0, "不是文件"
        except Exception as e:
            return False, 0, str(e)
    
    def _delete_directory(self, dir_path: str) -> tuple:
        """删除整个目录"""
        try:
            total_size = 0
            if os.path.exists(dir_path):
                for root, dirs, files in os.walk(dir_path):
                    for file in files:
                        file_path = os.path.join(root, file)
                        try:
                            total_size += os.path.getsize(file_path)
                        except:
                            pass
                
                shutil.rmtree(dir_path)
                return True, total_size, "删除成功"
            return False, 0, "目录不存在"
        except Exception as e:
            return False, 0, str(e)
    
    def start_clean(self, files_to_clean: List[Dict], backup: bool = False):
        """开始清理"""
        if self.is_cleaning:
            return
        
        self.is_cleaning = True
        self.should_stop = False
        self.clean_log = []
        
        def clean_thread():
            try:
                total_files = len(files_to_clean)
                deleted_count = 0
                failed_count = 0
                total_freed = 0
                failed_files = []
                
                for idx, file_info in enumerate(files_to_clean):
                    if self.should_stop:
                        break
                    
                    file_path = file_info.get("path", "")
                    self.clean_progress.emit(idx + 1, total_files, file_path)
                    
                    if file_info.get("is_protected", False):
                        self._log_action("跳过", file_path, True, "受保护文件")
                        continue
                    
                    success, size, message = self._delete_file(file_path)
                    
                    if success:
                        deleted_count += 1
                        total_freed += size
                        self._log_action("删除", file_path, True, message)
                    else:
                        failed_count += 1
                        failed_files.append(file_info)
                        self._log_action("删除", file_path, False, message)
                
                result = {
                    "deleted_count": deleted_count,
                    "failed_count": failed_count,
                    "total_freed": total_freed,
                    "total_freed_formatted": self._format_size(total_freed),
                    "failed_files": failed_files,
                    "clean_log": self.clean_log.copy()
                }
                
                self.clean_completed.emit(result)
                
            except Exception as e:
                logger.error(f"清理过程出错: {e}")
                self.clean_error.emit(str(e))
            finally:
                self.is_cleaning = False
        
        thread = threading.Thread(target=clean_thread)
        thread.daemon = True
        thread.start()
    
    def stop_clean(self):
        """停止清理"""
        self.should_stop = True
    
    def get_clean_log(self) -> List[Dict]:
        """获取清理日志"""
        return self.clean_log
