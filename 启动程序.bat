@echo off
chcp 65001 >nul
echo ========================================
echo   AI缓存清理工具 - 启动器
echo ========================================
echo.

echo 正在检查Python环境...
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: 未找到Python！
    echo.
    echo 请先安装Python 3.7+
    echo 下载地址：https://www.python.org/downloads/
    echo.
    echo 安装时记得勾选 "Add Python to PATH"
    echo.
    pause
    exit /b 1
)

echo Python环境检查通过！
echo.

echo 正在启动AI缓存清理工具...
echo.

cd /d "%~dp0"
python main.py

if errorlevel 1 (
    echo.
    echo 程序运行出错了！
    echo.
    pause
)