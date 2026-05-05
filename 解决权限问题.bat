@echo off
chcp 65001 >nul
title AI缓存清理工具 - 解决权限问题
cls

echo ========================================
echo    解决权限问题
echo ========================================
echo.
echo [方案1] 尝试强制重新安装...
echo.

cd /d "d:\乱七八糟\ai-cache-cleaner"

py -m pip install --upgrade --force-reinstall --no-cache-dir PyQt5 PyYAML

if %errorlevel% equ 0 (
    echo.
    echo ✓ 安装成功！
    echo.
    echo 正在启动程序...
    timeout /t 2 /nobreak >nul
    py main.py
    goto end
)

echo.
echo ========================================
echo    [方案1] 失败，试试[方案2]...
echo ========================================
echo.
echo [方案2] 使用用户目录安装...
echo.

py -m pip install --user PyQt5 PyYAML

if %errorlevel% equ 0 (
    echo.
    echo ✓ 安装成功！
    echo.
    echo 正在启动程序...
    timeout /t 2 /nobreak >nul
    py main.py
    goto end
)

echo.
echo ========================================
echo    [方案3] 如果以上都失败，请：
echo ========================================
echo.
echo 1. 右键点击本文件，选择"以管理员身份运行"
echo 2. 或者暂时关闭杀毒软件，再试一次
echo.
echo 如果还是不行，告诉我具体错误信息！
echo.

:end
echo.
pause
