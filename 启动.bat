@echo off
chcp 65001 >nul
title 鼠标左右手切换工具

echo ================================
echo   鼠标左右手快速切换工具
echo ================================
echo.

REM 检查 Python 是否安装
python --version >nul 2>&1
if errorlevel 1 (
    echo [错误] 未检测到 Python，请先安装 Python 3.8 或更高版本
    echo 下载地址: https://www.python.org/downloads/
    pause
    exit /b 1
)

echo [信息] 检查依赖包...
echo.

REM 检查是否需要安装依赖
python -c "import pystray" >nul 2>&1
if errorlevel 1 (
    echo [信息] 首次运行，正在安装依赖包...
    echo.
    python -m pip install --upgrade pip
    pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
    echo.
    echo [完成] 依赖包安装完成
    echo.
)

echo [启动] 正在启动程序...
echo.
echo 提示：
echo   - 快捷键: Ctrl+Shift+M
echo   - 双击托盘图标快速切换
echo   - 右键托盘图标查看菜单
echo.

REM 启动主程序（无窗口模式）
start /B pythonw main.py

echo [成功] 程序已在后台运行，请查看系统托盘图标
timeout /t 3 >nul
exit


