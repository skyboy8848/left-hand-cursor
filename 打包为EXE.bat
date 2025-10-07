@echo off
chcp 65001 >nul
title 打包为独立EXE文件

echo ================================
echo   打包为独立EXE文件
echo ================================
echo.

REM 检查 Python
python --version >nul 2>&1
if errorlevel 1 (
    echo [错误] 未检测到 Python
    pause
    exit /b 1
)

echo [信息] 正在安装 PyInstaller...
pip install pyinstaller -i https://pypi.tuna.tsinghua.edu.cn/simple

echo.
echo [信息] 开始打包...
echo.

REM 打包为单个EXE文件
pyinstaller --onefile ^
    --windowed ^
    --name "鼠标左右手切换" ^
    --icon=NONE ^
    --add-data "requirements.txt;." ^
    --clean ^
    main.py

echo.
if exist "dist\鼠标左右手切换.exe" (
    echo [成功] 打包完成！
    echo.
    echo 生成的文件位置: dist\鼠标左右手切换.exe
    echo.
    echo 您可以将该EXE文件复制到任意位置使用
    explorer dist
) else (
    echo [失败] 打包失败，请检查错误信息
)

echo.
pause


