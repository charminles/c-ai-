@echo off
chcp 65001 >nul
title 检测环境 - AI缓存清理工具
color 0A
cls

echo ========================================
echo    AI缓存清理工具 - 环境诊断
echo ========================================
echo.

set "PYTHON_CMD="

echo 正在尝试多种方式找Python...
echo.

REM 方法1
py --version >nul 2>&1
if %errorlevel% equ 0 (
    set "PYTHON_CMD=py"
    echo [1/4] 使用 py 启动器 ✓
    goto run_test
)

REM 方法2
python --version >nul 2>&1
if %errorlevel% equ 0 (
    set "PYTHON_CMD=python"
    echo [1/4] 使用 python 命令 ✓
    goto run_test
)

REM 方法3
python3 --version >nul 2>&1
if %errorlevel% equ 0 (
    set "PYTHON_CMD=python3"
    echo [1/4] 使用 python3 命令 ✓
    goto run_test
)

REM 方法4 - 直接找常见路径
if exist "%LOCALAPPDATA%\Programs\Python\Python310\python.exe" (
    set "PYTHON_CMD=%LOCALAPPDATA%\Programs\Python\Python310\python.exe"
    echo [1/4] 找到 Python310 ✓
    goto run_test
)

echo.
echo ========================================
echo    ❌ 找不到Python！
echo ========================================
echo.
echo 请确保：
echo 1. 已安装 Python 3.7 或更高
echo 2. 安装时勾选了 "Add Python to PATH"
echo.
echo 如果没勾选，建议重新安装
echo 下载：https://www.python.org/downloads/
echo.
pause
exit /b 1

:run_test
echo.
echo [2/4] 找到Python，正在检测环境...
echo.

cd /d "%~dp0"
%PYTHON_CMD% test.py

if errorlevel 1 (
    echo.
    echo ========================================
    echo    诊断完成，请查看上方的错误信息
    echo ========================================
    echo.
    pause
) else (
    echo.
    echo ========================================
    echo    ✓ 诊断完成，环境正常！
    echo ========================================
)
