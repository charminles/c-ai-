@echo off
chcp 65001 >nul
title AI缓存清理工具 - 打包程序
cls

echo ========================================
echo    AI缓存清理工具 - 一键打包
echo ========================================
echo.

set PROJECT_DIR=%~dp0
cd /d "%PROJECT_DIR%"

echo [1/7] 检查Python环境...
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: 未找到Python！
    echo.
    echo 请先安装Python 3.7或更高版本
    echo 下载地址：https://www.python.org/downloads/
    echo 安装时记得勾选 "Add Python to PATH"
    echo.
    pause
    exit /b 1
)

python --version

echo.
echo [2/7] 检查虚拟环境...
if not exist "venv" (
    echo 创建虚拟环境中...
    python -m venv venv
)

echo.
echo [3/7] 激活虚拟环境...
call venv\Scripts\activate.bat

echo.
echo [4/7] 安装/更新依赖...
pip install --upgrade pip
pip install -r requirements.txt
pip install pyinstaller

echo.
echo [5/7] 清理旧文件...
if exist "build" rmdir /s /q build
if exist "dist" rmdir /s /q dist
del /q *.spec 2>nul

echo.
echo [6/7] 开始打包（这可能需要几分钟）...
echo 请耐心等待...
echo.

pyinstaller --onefile --windowed --name "AI缓存清理工具" --add-data "config;config" main.py

if errorlevel 1 (
    echo.
    echo ERROR: 打包失败！
    pause
    exit /b 1
)

echo.
echo [7/7] 打包完成！
echo.

echo ========================================
echo    打包成功！
echo ========================================
echo.
echo EXE文件位置：
echo %PROJECT_DIR%dist\AI缓存清理工具.exe
echo.
echo 您现在可以：
echo 1. 直接在 dist 文件夹找到 EXE文件双击运行
echo 2. 复制 EXE文件到其他电脑使用
echo.
echo 双击打开 dist 文件夹...
explorer dist

echo.
pause