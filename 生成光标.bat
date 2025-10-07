@echo off
chcp 65001 >nul
title 生成鼠标光标文件

echo ================================
echo   生成鼠标光标文件
echo ================================
echo.

REM 检查 Python
python --version >nul 2>&1
if errorlevel 1 (
    echo [错误] 未检测到 Python
    pause
    exit /b 1
)

echo [信息] 开始生成光标...
echo.

python cursor_generator.py

if exist "cursors\left_arrow.cur" (
    echo.
    echo ================================
    echo   ✓ 光标生成成功！
    echo ================================
    echo.
    echo 生成的文件位于: cursors\ 文件夹
    echo.
    echo 已生成以下光标：
    echo   • 左手光标包（蓝色主题）
    echo   • 右手光标包（绿色主题）
    echo   • 预览图片
    echo.
    explorer cursors
) else (
    echo.
    echo [失败] 光标生成失败
)

echo.
pause

