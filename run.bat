@echo off
chcp 65001 >nul
echo.
echo ========================================
echo    AI缓存清理工具 - 启动器
echo ========================================
echo.
echo 正在启动，请稍候...
echo.

cd /d "%~dp0"

REM 尝试各种方式运行
py test.py 2>nul
if %errorlevel% equ 0 goto ok

python test.py 2>nul
if %errorlevel% equ 0 goto ok

python3 test.py 2>nul
if %errorlevel% equ 0 goto ok

REM 如果都不行，显示错误
echo.
echo ========================================
echo    找不到Python或运行失败
echo ========================================
echo.
echo 请按任意键退出，然后：
echo 1. 确认已安装Python
echo 2. 或者联系我帮您解决
echo.
pause >nul
exit

:ok
echo.
echo 程序已退出。