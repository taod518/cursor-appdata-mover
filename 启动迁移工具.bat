@echo off
chcp 65001 >nul
title Cursor 文件迁移工具

echo ========================================
echo    Cursor 文件迁移工具
echo ========================================
echo.
echo 正在检查管理员权限...
echo.

:: 检查管理员权限
net session >nul 2>&1
if %errorLevel% == 0 (
    echo ✓ 已获得管理员权限
    echo.
    echo 正在启动迁移工具...
    echo.
    python cursor_migrator.py
    if %errorLevel% neq 0 (
        echo.
        echo ❌ 启动失败，请确保已安装 Python 3.7+
        echo.
        pause
    )
) else (
    echo ❌ 需要管理员权限！
    echo.
    echo 请右键点击本文件，选择"以管理员身份运行"
    echo.
    pause
)



