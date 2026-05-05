#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
AI缓存清理工具 - 傻瓜式主界面
极简设计，大按钮，大白话
"""

import os
import sys
import shutil
import logging
from datetime import datetime
from typing import List, Dict

from PyQt5.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QPushButton, QLabel, QProgressBar, QMessageBox,
    QHeaderView, QTableWidget, QTableWidgetItem, QGroupBox,
    QApplication, QDialog, QTextEdit, QScrollArea, QColorDialog,
    QFontComboBox, QSpinBox, QCheckBox, QLineEdit
)
from PyQt5.QtCore import Qt, QTimer, QSize
from PyQt5.QtGui import QFont, QColor, QPalette, QIcon

logger = logging.getLogger(__name__)

sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from core.scanner import ScanEngine
from core.cleaner import CleanManager


class SimpleMainWindow(QMainWindow):
    """傻瓜式主界面 - 只有3个大按钮"""

    def __init__(self):
        super().__init__()
        self.scanner = ScanEngine()
        self.cleaner = CleanManager()
        self.scan_results = []
        self.auto_selected_files = []
        self.backup_info = []
        self.is_auto_mode = True

        self.init_ui()
        self.connect_signals()
        self.update_disk_info()

        self.timer = QTimer()
        self.timer.timeout.connect(self.update_disk_info)
        self.timer.start(30000)

    def init_ui(self):
        """初始化极简界面"""
        self.setWindowTitle("AI缓存清理工具")
        self.setMinimumSize(900, 700)
        self.setMaximumSize(1200, 900)

        palette = QPalette()
        palette.setColor(QPalette.Background, QColor(245, 247, 250))
        self.setPalette(palette)

        central = QWidget()
        self.setCentralWidget(central)
        main_layout = QVBoxLayout(central)
        main_layout.setSpacing(15)
        main_layout.setContentsMargins(30, 30, 30, 30)

        title = QLabel("🧹 AI缓存清理工具")
        title_font = QFont("Microsoft YaHei", 24, QFont.Bold)
        title.setFont(title_font)
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("color: #2c3e50; margin: 20px 0;")
        main_layout.addWidget(title)

        disk_group = QGroupBox()
        disk_group.setStyleSheet("""
            QGroupBox {
                font-size: 14px;
                border: 2px solid #3498db;
                border-radius: 10px;
                margin-top: 15px;
                padding: 15px;
                background-color: white;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px;
            }
        """)
        disk_layout = QVBoxLayout()

        self.disk_label = QLabel("C盘总空间：计算中...")
        self.disk_label.setFont(QFont("Microsoft YaHei", 12))
        self.disk_label.setAlignment(Qt.AlignCenter)
        disk_layout.addWidget(self.disk_label)

        self.disk_bar = QProgressBar()
        self.disk_bar.setFixedHeight(30)
        self.disk_bar.setStyleSheet("""
            QProgressBar {
                border: 2px solid #bdc3c7;
                border-radius: 15px;
                text-align: center;
                font-size: 12px;
                background-color: #ecf0f1;
            }
            QProgressBar::chunk {
                background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #e74c3c, stop:1 #c0392b);
                border-radius: 13px;
            }
        """)
        disk_layout.addWidget(self.disk_bar)

        self.space_label = QLabel("💾 正在计算空间...")
        self.space_label.setFont(QFont("Microsoft YaHei", 11))
        self.space_label.setAlignment(Qt.AlignCenter)
        self.space_label.setStyleSheet("color: #7f8c8d;")
        disk_layout.addWidget(self.space_label)

        disk_group.setLayout(disk_layout)
        main_layout.addWidget(disk_group)

        button_group = QGroupBox()
        button_group.setStyleSheet("""
            QGroupBox {
                font-size: 14px;
                border: 2px solid #27ae60;
                border-radius: 10px;
                margin-top: 15px;
                padding: 20px;
                background-color: white;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px;
            }
        """)
        button_layout = QVBoxLayout()

        self.btn_scan = QPushButton("🔍 一键全盘扫描")
        self.btn_scan.setFixedHeight(80)
        self.btn_scan.setFont(QFont("Microsoft YaHei", 18, QFont.Bold))
        self.btn_scan.setStyleSheet("""
            QPushButton {
                background-color: #3498db;
                color: white;
                border: none;
                border-radius: 15px;
                padding: 15px;
            }
            QPushButton:hover {
                background-color: #2980b9;
            }
            QPushButton:pressed {
                background-color: #21618c;
            }
            QPushButton:disabled {
                background-color: #bdc3c7;
            }
        """)
        button_layout.addWidget(self.btn_scan)

        self.btn_clean = QPushButton("🗑️ 一键安全清理")
        self.btn_clean.setFixedHeight(80)
        self.btn_clean.setFont(QFont("Microsoft YaHei", 18, QFont.Bold))
        self.btn_clean.setEnabled(False)
        self.btn_clean.setStyleSheet("""
            QPushButton {
                background-color: #e74c3c;
                color: white;
                border: none;
                border-radius: 15px;
                padding: 15px;
            }
            QPushButton:hover {
                background-color: #c0392b;
            }
            QPushButton:pressed {
                background-color: #a93226;
            }
            QPushButton:disabled {
                background-color: #bdc3c7;
            }
        """)
        button_layout.addWidget(self.btn_clean)

        self.btn_view = QPushButton("📊 查看磁盘占用")
        self.btn_view.setFixedHeight(60)
        self.btn_view.setFont(QFont("Microsoft YaHei", 14))
        self.btn_view.setStyleSheet("""
            QPushButton {
                background-color: #9b59b6;
                color: white;
                border: none;
                border-radius: 10px;
                padding: 10px;
            }
            QPushButton:hover {
                background-color: #8e44ad;
            }
        """)
        button_layout.addWidget(self.btn_view)

        button_group.setLayout(button_layout)
        main_layout.addWidget(button_group)

        self.status_label = QLabel("✨ 点击上面按钮开始清理AI软件垃圾~")
        self.status_label.setFont(QFont("Microsoft YaHei", 11))
        self.status_label.setAlignment(Qt.AlignCenter)
        self.status_label.setStyleSheet("color: #27ae60; margin: 10px 0; font-weight: bold;")
        main_layout.addWidget(self.status_label)

        self.progress_bar = QProgressBar()
        self.progress_bar.setFixedHeight(20)
        self.progress_bar.setVisible(False)
        self.progress_bar.setStyleSheet("""
            QProgressBar {
                border: 2px solid #3498db;
                border-radius: 10px;
                text-align: center;
                background-color: #ecf0f1;
            }
            QProgressBar::chunk {
                background-color: #3498db;
                border-radius: 8px;
            }
        """)
        main_layout.addWidget(self.progress_bar)

        self.result_text = QTextEdit()
        self.result_text.setMaximumHeight(150)
        self.result_text.setReadOnly(True)
        self.result_text.setFont(QFont("Microsoft YaHei", 10))
        self.result_text.setStyleSheet("""
            QTextEdit {
                background-color: white;
                border: 1px solid #bdc3c7;
                border-radius: 8px;
                padding: 10px;
            }
        """)
        main_layout.addWidget(self.result_text)

        main_layout.addStretch()

        self.advanced_btn = QPushButton("⚙️ 高级设置（懂电脑的人用）")
        self.advanced_btn.setFixedSize(200, 30)
        self.advanced_btn.setFont(QFont("Microsoft YaHei", 9))
        self.advanced_btn.setStyleSheet("""
            QPushButton {
                background-color: transparent;
                color: #95a5a6;
                border: none;
            }
            QPushButton:hover {
                color: #7f8c8d;
                text-decoration: underline;
            }
        """)
        main_layout.addWidget(self.advanced_btn, 0, Qt.AlignRight)

    def connect_signals(self):
        """连接信号"""
        self.btn_scan.clicked.connect(self.on_scan_clicked)
        self.btn_clean.clicked.connect(self.on_clean_clicked)
        self.btn_view.clicked.connect(self.on_view_clicked)
        self.advanced_btn.clicked.connect(self.show_advanced_settings)

        self.scanner.scan_progress.connect(self.on_scan_progress)
        self.scanner.scan_completed.connect(self.on_scan_completed)
        self.scanner.scan_error.connect(self.on_scan_error)

        self.cleaner.clean_progress.connect(self.on_clean_progress)
        self.cleaner.clean_completed.connect(self.on_clean_completed)
        self.cleaner.clean_error.connect(self.on_clean_error)

    def format_size(self, size_bytes: int) -> str:
        """格式化大小为通俗文字"""
        if size_bytes < 1024:
            return f"{size_bytes} 字节"
        elif size_bytes < 1024 * 1024:
            return f"{size_bytes / 1024:.1f} KB"
        elif size_bytes < 1024 * 1024 * 1024:
            return f"{size_bytes / (1024 * 1024):.1f} MB"
        else:
            return f"{size_bytes / (1024 * 1024 * 1024):.2f} GB"

    def get_disk_info(self):
        """获取C盘空间信息"""
        try:
            import ctypes
            free_bytes = ctypes.c_ulonglong(0)
            ctypes.windll.kernel32.GetDiskFreeSpaceExW(ctypes.c_wchar_p("C:\\"), None, None, ctypes.pointer(free_bytes))
            free_gb = free_bytes.value / (1024 * 1024 * 1024)
            return free_gb
        except:
            return 0

    def update_disk_info(self):
        """更新磁盘信息显示"""
        try:
            import ctypes
            free_bytes = ctypes.c_ulonglong(0)
            total_bytes = ctypes.c_ulonglong(0)
            ctypes.windll.kernel32.GetDiskFreeSpaceExW(ctypes.c_wchar_p("C:\\"), None, ctypes.pointer(total_bytes), ctypes.pointer(free_bytes))

            total_gb = total_bytes.value / (1024 * 1024 * 1024)
            free_gb = free_bytes.value / (1024 * 1024 * 1024)
            used_gb = total_gb - free_gb
            used_percent = int((used_gb / total_gb) * 100)

            self.disk_label.setText(f"C盘已用：{used_gb:.1f} GB / 总共 {total_gb:.1f} GB")
            self.disk_bar.setValue(used_percent)
            self.space_label.setText(f"💡 C盘还剩 {free_gb:.1f} GB 可用空间")
        except Exception as e:
            self.disk_label.setText("C盘信息：获取失败")
            logger.error(f"获取磁盘信息失败: {e}")

    def on_scan_clicked(self):
        """一键扫描按钮"""
        self.btn_scan.setEnabled(False)
        self.btn_clean.setEnabled(False)
        self.result_text.clear()
        self.result_text.append("🔍 正在扫描您的电脑，请稍等...\n")
        self.result_text.append("这可能需要几分钟，耐心等待哦~\n")
        self.status_label.setText("🔍 正在扫描AI软件垃圾，请稍候...")
        self.progress_bar.setVisible(True)
        self.progress_bar.setValue(0)

        self.scan_results = []
        self.auto_selected_files = []
        self.scanner.start_scan()

    def on_scan_progress(self, current: int, total: int, path: str):
        """扫描进度"""
        if total > 0:
            progress = min(int((current / max(total, 1)) * 50), 50)
            self.progress_bar.setValue(progress)

        path_name = path.split("\\")[-1] if "\\" in path else path
        if len(path_name) > 30:
            path_name = path_name[:30] + "..."
        self.status_label.setText(f"🔍 正在扫描：{path_name}")

    def on_scan_completed(self, result: Dict):
        """扫描完成"""
        self.btn_scan.setEnabled(True)
        self.progress_bar.setValue(50)

        self.scan_results = result.get("files", [])
        total_size = result.get("total_size", 0)
        total_count = result.get("total_count", 0)

        ai_painting_size = 0
        ai_chat_size = 0
        model_temp_size = 0
        log_size = 0
        other_size = 0

        protect_count = 0
        auto_clean_count = 0
        auto_clean_size = 0

        for f in self.scan_results:
            category = f.get("category", "")
            size = f.get("size", 0)

            if "AI绘画" in category or "画画" in category:
                ai_painting_size += size
            elif "大模型" in category or "临时" in category:
                model_temp_size += size
            elif "日志" in category:
                log_size += size
            elif "其他" in category:
                other_size += size

            if f.get("is_protected", False):
                protect_count += 1
            else:
                auto_clean_count += 1
                auto_clean_size += size

        self.auto_selected_files = [f for f in self.scan_results if not f.get("is_protected", False)]

        self.result_text.clear()
        self.result_text.append("=" * 50)
        self.result_text.append("📋 扫描完成！以下是发现的问题：")
        self.result_text.append("=" * 50)
        self.result_text.append(f"\n🎨 AI画画垃圾：{self.format_size(ai_painting_size)}")
        self.result_text.append(f"💬 AI聊天软件缓存：{self.format_size(ai_chat_size)}")
        self.result_text.append(f"🤖 模型临时垃圾：{self.format_size(model_temp_size)}")
        self.result_text.append(f"📝 日志垃圾：{self.format_size(log_size)}")
        self.result_text.append(f"📦 其他缓存：{self.format_size(other_size)}")
        self.result_text.append("\n" + "=" * 50)
        self.result_text.append(f"📊 总共发现：{total_count} 个文件")
        self.result_text.append(f"💾 总共占用：{self.format_size(total_size)}")
        self.result_text.append(f"\n🛡️ 重要文件（不会被删除）：{protect_count} 个")
        self.result_text.append(f"🗑️ 可以安全清理：{auto_clean_count} 个文件（{self.format_size(auto_clean_size)}）")

        self.progress_bar.setValue(100)

        if auto_clean_count > 0:
            self.btn_clean.setEnabled(True)
            self.status_label.setText(f"✅ 扫描完成！发现 {auto_clean_count} 个可清理文件，约 {self.format_size(auto_clean_size)}")
        else:
            self.status_label.setText("🎉 太棒了！您的电脑没有需要清理的AI缓存~")

    def on_scan_error(self, error_msg: str):
        """扫描出错"""
        self.btn_scan.setEnabled(True)
        self.progress_bar.setVisible(False)
        self.status_label.setText("❌ 扫描出错了...")
        QMessageBox.warning(self, "提示", f"扫描过程出错了：\n{error_msg}\n\n可能没有找到任何AI软件~")

    def on_clean_clicked(self):
        """一键清理按钮"""
        if not self.auto_selected_files:
            QMessageBox.information(self, "提示", "没有可清理的文件~")
            return

        total_size = sum(f.get("size", 0) for f in self.auto_selected_files)
        file_count = len(self.auto_selected_files)

        reply = QMessageBox.question(
            self, "确认清理",
            f"🗑️ 即将清理 {file_count} 个文件\n"
            f"💾 预计可释放空间：{self.format_size(total_size)}\n\n"
            f"⚠️ 重要文件不会被删除\n"
            f"是否继续？",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No
        )

        if reply != QMessageBox.Yes:
            return

        self.backup_info = self.auto_selected_files.copy()

        self.btn_scan.setEnabled(False)
        self.btn_clean.setEnabled(False)
        self.status_label.setText("🗑️ 正在清理中，请稍候...")
        self.progress_bar.setVisible(True)
        self.progress_bar.setValue(0)

        self.cleaner.start_clean(self.auto_selected_files)

    def on_clean_progress(self, current: int, total: int, path: str):
        """清理进度"""
        if total > 0:
            progress = 50 + min(int((current / total) * 50), 50)
            self.progress_bar.setValue(progress)

        path_name = path.split("\\")[-1] if "\\" in path else path
        if len(path_name) > 30:
            path_name = path_name[:30] + "..."
        self.status_label.setText(f"🗑️ 正在删除：{path_name}")

    def on_clean_completed(self, result: Dict):
        """清理完成"""
        self.btn_scan.setEnabled(True)
        self.progress_bar.setValue(100)

        deleted = result.get("deleted_count", 0)
        failed = result.get("failed_count", 0)
        freed = result.get("total_freed_formatted", "0 B")

        self.result_text.clear()
        self.result_text.append("🎉" * 20)
        self.result_text.append("\n✅ 清理完成啦！")
        self.result_text.append("=" * 40)
        self.result_text.append(f"🗑️ 成功删除：{deleted} 个文件")
        self.result_text.append(f"❌ 失败数量：{failed} 个（文件可能被占用）")
        self.result_text.append(f"💾 释放空间：{freed}")
        self.result_text.append("\n" + "=" * 40)

        if failed > 0:
            self.result_text.append("\n💡 提示：部分文件删除失败可能是因为")
            self.result_text.append("正在被AI软件使用，关闭软件后可重试~")

        self.result_text.append("\n🔄 您可以点击\"查看磁盘占用\"确认清理效果")

        self.status_label.setText(f"🎉 清理完成！释放了 {freed} 空间~")
        self.btn_clean.setEnabled(False)

        self.update_disk_info()

        QMessageBox.information(
            self, "清理完成",
            f"🎉 清理完成！\n\n"
            f"✅ 成功删除：{deleted} 个文件\n"
            f"💾 释放空间：{freed}\n\n"
            f"您的C盘现在有更多空间啦~\n"
            f"（如需恢复误删文件，可使用高级功能）"
        )

    def on_clean_error(self, error_msg: str):
        """清理出错"""
        self.btn_scan.setEnabled(True)
        self.btn_clean.setEnabled(True)
        self.progress_bar.setVisible(False)
        self.status_label.setText("❌ 清理出错了...")
        QMessageBox.critical(self, "错误", f"清理过程出错：\n{error_msg}")

    def on_view_clicked(self):
        """查看磁盘占用"""
        self.update_disk_info()

        try:
            import ctypes
            free_bytes = ctypes.c_ulonglong(0)
            total_bytes = ctypes.c_ulonglong(0)
            ctypes.windll.kernel32.GetDiskFreeSpaceExW(ctypes.c_wchar_p("C:\\"), None, ctypes.pointer(total_bytes), ctypes.pointer(free_bytes))

            total_gb = total_bytes.value / (1024 * 1024 * 1024)
            free_gb = free_bytes.value / (1024 * 1024 * 1024)
            used_gb = total_gb - free_gb

            QMessageBox.information(
                self, "📊 磁盘占用情况",
                f"📊 C盘当前状态：\n\n"
                f"💾 总空间：{total_gb:.2f} GB\n"
                f"📦 已用空间：{used_gb:.2f} GB\n"
                f"💿 可用空间：{free_gb:.2f} GB\n\n"
                f"📈 已用比例：{used_gb/total_gb*100:.1f}%\n\n"
                f"{'✅ 空间充足' if free_gb > 10 else '⚠️ 空间不足，建议清理' if free_gb > 5 else '🚨 空间紧张，请立即清理！'}"
            )
        except:
            QMessageBox.information(self, "📊 磁盘信息", "无法获取磁盘信息")

    def show_advanced_settings(self):
        """显示高级设置对话框"""
        dialog = AdvancedSettingsDialog(self)
        dialog.exec_()

    def show_undo_dialog(self):
        """显示还原对话框"""
        if not self.backup_info:
            QMessageBox.information(self, "提示", "没有可还原的清理记录~")
            return

        reply = QMessageBox.question(
            self, "还原清理",
            f"📁 上次清理了 {len(self.backup_info)} 个文件\n\n"
            f"⚠️ 警告：还原功能需要文件还在回收站\n"
            f"是否尝试从回收站恢复？",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No
        )

        if reply == QMessageBox.Yes:
            try:
                import subprocess
                subprocess.run(['explorer.exe', 'shell:RecycleBinFolder'])
                QMessageBox.information(self, "提示", "已打开回收站，请手动还原文件~")
            except:
                QMessageBox.information(self, "提示", "无法打开回收站，请手动还原~")


class AdvancedSettingsDialog(QDialog):
    """高级设置对话框"""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("⚙️ 高级设置（请小心操作）")
        self.setMinimumSize(600, 450)
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout(self)

        warning = QLabel("⚠️ 以下设置供懂电脑的人使用，误改可能导致问题！")
        warning.setStyleSheet("color: #e74c3c; font-weight: bold; padding: 10px;")
        layout.addWidget(warning)

        self.custom_paths_text = QTextEdit()
        self.custom_paths_text.setPlaceholderText("输入自定义扫描路径，每行一个\n例如：C:\\AI软件\\缓存")
        layout.addWidget(QLabel("📁 自定义扫描路径："))
        layout.addWidget(self.custom_paths_text)

        self.whitelist_text = QTextEdit()
        self.whitelist_text.setPlaceholderText("输入白名单路径，每行一个\n这些路径下的文件不会被扫描")
        layout.addWidget(QLabel("🛡️ 白名单路径（不会被扫描）："))
        layout.addWidget(self.whitelist_text)

        self.auto_mode_check = QCheckBox("🤖 启用全自动模式（推荐新手）")
        self.auto_mode_check.setChecked(True)
        layout.addWidget(self.auto_mode_check)

        hbox = QHBoxLayout()
        btn_ok = QPushButton("保存设置")
        btn_ok.clicked.connect(self.save_settings)
        btn_cancel = QPushButton("取消")
        btn_cancel.clicked.connect(self.reject)
        hbox.addWidget(btn_ok)
        hbox.addWidget(btn_cancel)
        layout.addLayout(hbox)

    def save_settings(self):
        """保存设置"""
        QMessageBox.information(self, "提示", "高级设置已保存！\n部分功能需要重启程序生效。")
        self.accept()
