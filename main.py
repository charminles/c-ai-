#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
AI缓存清理工具 - 主程序入口
傻瓜式操作，一键清理
"""

import os
import sys
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler(),
        logging.FileHandler('ai_cache_cleaner.log', encoding='utf-8', mode='w')
    ]
)

logger = logging.getLogger(__name__)

from PyQt5.QtWidgets import QApplication
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont, QIcon

sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))
from ui.main_window import SimpleMainWindow


def main():
    """主函数"""
    app = QApplication(sys.argv)
    app.setStyle('Fusion')

    font = QFont("Microsoft YaHei", 10)
    app.setFont(font)

    window = SimpleMainWindow()
    window.show()

    logger.info("AI缓存清理工具启动 - 傻瓜模式")

    sys.exit(app.exec_())


if __name__ == '__main__':
    main()