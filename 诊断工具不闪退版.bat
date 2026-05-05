@echo off
chcp 65001 >nul
title AI缓存清理工具 - 诊断模式
color 0A
cls

echo ========================================
echo    AI缓存清理工具 - 诊断模式
echo ========================================
echo.
echo [提示] 这个窗口会保持打开，不会闪退
echo.

REM 暂停一下，让用户能看到信息
timeout /t 2 /nobreak >nul

echo.
echo 正在检测环境...
echo.

set "PYTHON_CMD="
set "FOUND=0"

echo [步骤1] 尝试找到Python...
echo.

REM 尝试 py 启动器
py --version 2>&1
if %errorlevel% equ 0 (
    echo   ✓ 找到 py 启动器
    set "PYTHON_CMD=py"
    set "FOUND=1"
    goto check_deps
)
echo   ✗ py 启动器 未找到

REM 尝试 python
python --version 2>&1
if %errorlevel% equ 0 (
    echo   ✓ 找到 python
    set "PYTHON_CMD=python"
    set "FOUND=1"
    goto check_deps
)
echo   ✗ python 命令 未找到

REM 尝试 python3
python3 --version 2>&1
if %errorlevel% equ 0 (
    echo   ✓ 找到 python3
    set "PYTHON_CMD=python3"
    set "FOUND=1"
    goto check_deps
)
echo   ✗ python3 命令 未找到

REM 尝试常见安装路径
if exist "%LOCALAPPDATA%\Programs\Python\Python311\python.exe" (
    echo   ✓ 找到 Python311
    set "PYTHON_CMD=%LOCALAPPDATA%\Programs\Python\Python311\python.exe"
    set "FOUND=1"
    goto check_deps
)

if exist "%LOCALAPPDATA%\Programs\Python\Python310\python.exe" (
    echo   ✓ 找到 Python310
    set "PYTHON_CMD=%LOCALAPPDATA%\Programs\Python\Python310\python.exe"
    set "FOUND=1"
    goto check_deps
)

if exist "%LOCALAPPDATA%\Programs\Python\Python39\python.exe" (
    echo   ✓ 找到 Python39
    set "PYTHON_CMD=%LOCALAPPDATA%\Programs\Python\Python39\python.exe"
    set "FOUND=1"
    goto check_deps
)

if exist "%LOCALAPPDATA%\Programs\Python\Python38\python.exe" (
    echo   ✓ 找到 Python38
    set "PYTHON_CMD=%LOCALAPPDATA%\Programs\Python\Python38\python.exe"
    set "FOUND=1"
    goto check_deps
)

if exist "%PROGRAMFILES%\Python311\python.exe" (
    echo   ✓ 找到 Python311 (Program Files)
    set "PYTHON_CMD=%PROGRAMFILES%\Python311\python.exe"
    set "FOUND=1"
    goto check_deps
)

if exist "%PROGRAMFILES%\Python310\python.exe" (
    echo   ✓ 找到 Python310 (Program Files)
    set "PYTHON_CMD=%PROGRAMFILES%\Python310\python.exe"
    set "FOUND=1"
    goto check_deps
)

echo.
echo [结果] 找不到Python！
echo.
echo 请确认：
echo 1. 已安装Python 3.7或更高版本
echo 2. 安装时勾选了 "Add Python to PATH"
echo.
echo 下载地址：https://www.python.org/downloads/
echo.
echo ========================================
echo    请按任意键退出，然后重新打开本程序
echo ========================================
pause >nul
exit

:check_deps
echo.
echo [步骤2] 检查依赖库...
echo.

cd /d "%~dp0"

%PYTHON_CMD% -c "import PyQt5" 2>&1
if %errorlevel% neq 0 (
    echo   ✗ PyQt5 未安装
    echo   需要安装依赖...
    echo.
    echo 正在安装PyQt5...
    %PYTHON_CMD% -m pip install PyQt5 -i https://pypi.tuna.tsinghua.edu.cn/simple
    if %errorlevel% neq 0 (
        echo   ✗ PyQt5 安装失败
    ) else (
        echo   ✓ PyQt5 安装成功
    )
) else (
    echo   ✓ PyQt5 已安装
)

%PYTHON_CMD% -c "import yaml" 2>&1
if %errorlevel% neq 0 (
    echo   ✗ PyYAML 未安装
    echo.
    echo 正在安装PyYAML...
    %PYTHON_CMD% -m pip install PyYAML -i https://pypi.tuna.tsinghua.edu.cn/simple
    if %errorlevel% neq 0 (
        echo   ✗ PyYAML 安装失败
    ) else (
        echo   ✓ PyYAML 安装成功
    )
) else (
    echo   ✓ PyYAML 已安装
)

echo.
echo [步骤3] 测试主程序...
echo.

%PYTHON_CMD% test.py

if %errorlevel% neq 0 (
    echo.
    echo ========================================
    echo    ✗ 测试失败！
    echo ========================================
    echo.
    echo 请把上面的错误信息发给我
    echo 我帮您解决！
    echo.
) else (
    echo.
    echo ========================================
    echo    ✓ 测试通过！
    echo ========================================
    echo.
    echo 程序应该已经启动了
    echo 如果没看到界面，请检查任务栏
)

echo.
echo ========================================
echo    诊断完成！
echo ========================================
echo.
pause
