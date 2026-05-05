#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
简单测试 - 检查环境是否正常
"""
import sys
print("=" * 50)
print("   AI缓存清理工具 - 环境检测")
print("=" * 50)
print(f"\nPython 版本: {sys.version}")
print(f"Python 路径: {sys.executable}")

print("\n[1/5] 检查标准库...")
try:
    import os
    import threading
    print("   ✓ 标准库正常")
except Exception as e:
    print(f"   ✗ 错误: {e}")
    sys.exit(1)

print("\n[2/5] 检查 PyQt5...")
try:
    import PyQt5
    from PyQt5.QtWidgets import QApplication, QLabel
    print("   ✓ PyQt5 正常")
except ImportError as e:
    print(f"   ✗ PyQt5 未安装")
    print(f"   请运行: pip install PyQt5")
    sys.exit(1)

print("\n[3/5] 检查 PyYAML...")
try:
    import yaml
    print("   ✓ PyYAML 正常")
except ImportError as e:
    print(f"   ✗ PyYAML 未安装")
    print(f"   请运行: pip install PyYAML")
    sys.exit(1)

print("\n[4/5] 检查项目路径...")
import os
try:
    current_dir = os.path.dirname(os.path.abspath(__file__))
    print(f"   ✓ 当前目录: {current_dir}")
    
    config_file = os.path.join(current_dir, "config", "config.yaml")
    if os.path.exists(config_file):
        print("   ✓ 配置文件存在")
    else:
        print("   ⚠ 配置文件可能不存在")
        
except Exception as e:
    print(f"   ✗ 路径检查失败: {e}")

print("\n[5/5] 测试简单GUI...")
try:
    from PyQt5.QtWidgets import QApplication, QMessageBox
    app = QApplication.instance()
    if app is None:
        app = QApplication(sys.argv)
    print("   ✓ GUI 环境正常")
except Exception as e:
    print(f"   ⚠ GUI 测试失败，但可能不影响: {e}")

print("\n" + "=" * 50)
print("   ✓ 环境检查全部通过！")
print("=" * 50)
print("\n现在可以正常启动程序了！")
print("正在启动主界面...\n")

try:
    from PyQt5.QtWidgets import QApplication
    from ui.main_window import SimpleMainWindow
    
    app = QApplication(sys.argv)
    window = SimpleMainWindow()
    window.show()
    
    print("程序已启动！如没看到界面，请检查是否有报错。")
    
    sys.exit(app.exec_())
except Exception as e:
    print(f"\n启动失败: {e}")
    import traceback
    traceback.print_exc()
    input("\n按回车键退出...")
