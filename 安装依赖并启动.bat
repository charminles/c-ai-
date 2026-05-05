@echo off
chcp 65001 >nul
title AI缓存清理工具 - 安装依赖
cls

echo ========================================
echo    AI缓存清理工具 - 安装依赖
echo ========================================
echo.
echo 正在安装 PyQt5 和 PyYAML...
echo 这可能需要几分钟，请耐心等待...
echo.

cd /d "d:\乱七八糟\ai-cache-cleaner"

py -m pip install PyQt5 PyYAML

echo.
echo ========================================
echo    安装完成！
echo ========================================
echo.
echo 正在启动程序...
echo.

timeout /t 2 /nobreak >nul
py test.py

echo.
echo.
echo 如果程序启动成功，恭喜您！
echo 如果还有问题，请把上面的错误发给我。
echo.
pause