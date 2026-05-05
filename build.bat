@echo off
chcp 65001 >nul
echo ========================================
echo   AI缓存清理工具 - 一键打包
echo ========================================
echo.

echo [1/4] 检查Python环境...
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: 请先安装Python 3.7+
    pause
    exit /b 1
)

echo [2/4] 安装依赖...
pip install -r requirements.txt >nul 2>&1
pip install pyinstaller >nul 2>&1

echo [3/4] 开始打包（这可能需要几分钟）...
pyinstaller --onefile --windowed --name "AI缓存清理工具" --add-data "config;config" main.py

echo.
echo [4/4] 打包完成！
echo.
echo ========================================
echo   打包完成！
echo ========================================
echo.
echo EXE文件位于: dist\AI缓存清理工具.exe
echo.
echo 下次直接双击这个EXE文件就能用啦！
echo.
pause