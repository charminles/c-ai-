@echo off
chcp 65001 >nul
title AI缓存清理工具
mode con cols=80 lines=20
cls

echo ========================================
echo    AI缓存清理工具 - 启动中...
echo ========================================
echo.

set "PYTHON_CMD="
set "FOUND_PYTHON=0"

echo [正在查找Python...]
echo.

REM 方法1: 直接找python命令
python --version >nul 2>&1
if %errorlevel% equ 0 (
    set "PYTHON_CMD=python"
    set "FOUND_PYTHON=1"
    echo 找到：python
    goto found
)

REM 方法2: 找py启动器（Windows Python专用）
py --version >nul 2>&1
if %errorlevel% equ 0 (
    set "PYTHON_CMD=py"
    set "FOUND_PYTHON=1"
    echo 找到：py启动器
    goto found
)

REM 方法3: 找python3
python3 --version >nul 2>&1
if %errorlevel% equ 0 (
    set "PYTHON_CMD=python3"
    set "FOUND_PYTHON=1"
    echo 找到：python3
    goto found
)

REM 方法4: 尝试常见安装路径
if exist "%LOCALAPPDATA%\Programs\Python\Python310\python.exe" (
    set "PYTHON_CMD=%LOCALAPPDATA%\Programs\Python\Python310\python.exe"
    set "FOUND_PYTHON=1"
    echo 找到：Python310
    goto found
)
if exist "%LOCALAPPDATA%\Programs\Python\Python39\python.exe" (
    set "PYTHON_CMD=%LOCALAPPDATA%\Programs\Python\Python39\python.exe"
    set "FOUND_PYTHON=1"
    echo 找到：Python39
    goto found
)
if exist "%LOCALAPPDATA%\Programs\Python\Python38\python.exe" (
    set "PYTHON_CMD=%LOCALAPPDATA%\Programs\Python\Python38\python.exe"
    set "FOUND_PYTHON=1"
    echo 找到：Python38
    goto found
)
if exist "%LOCALAPPDATA%\Programs\Python\Python37\python.exe" (
    set "PYTHON_CMD=%LOCALAPPDATA%\Programs\Python\Python37\python.exe"
    set "FOUND_PYTHON=1"
    echo 找到：Python37
    goto found
)

:found
if %FOUND_PYTHON% equ 0 (
    echo.
    echo ========================================
    echo    ERROR: 找不到Python！
    echo ========================================
    echo.
    echo 请确认：
    echo 1. 您已安装Python 3.7+
    echo 2. 安装时勾选了 "Add Python to PATH"
    echo.
    echo 如果已安装但没勾选，请：
    echo - 卸载Python
    echo - 重新安装，并勾选 "Add Python to PATH"
    echo.
    echo 下载地址：https://www.python.org/downloads/
    echo.
    pause
    exit /b 1
)

echo.
echo 版本检查：
%PYTHON_CMD% --version

echo.
echo [正在启动程序...]
echo.

cd /d "%~dp0"

REM 先检查依赖
echo 检查依赖中...
%PYTHON_CMD% -c "import PyQt5" >nul 2>&1
if errorlevel 1 (
    echo.
    echo 检测到缺少依赖，正在安装...
    echo.
    %PYTHON_CMD% -m pip install -r requirements.txt
)

echo.
echo ========================================
echo    正在启动AI缓存清理工具...
echo ========================================
echo.
echo 提示：如果没有界面弹出，可能是错误被隐藏了
echo.

%PYTHON_CMD% main.py

if errorlevel 1 (
    echo.
    echo ========================================
    echo    程序运行出错了！
    echo ========================================
    echo.
    echo 错误信息如上，请检查后重试
    echo.
    pause
)
