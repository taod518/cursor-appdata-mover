@echo off
chcp 65001 >nul
title 推送到 GitHub

echo ========================================
echo    推送 Cursor Data Migrator 到 GitHub
echo ========================================
echo.

:: 检查是否已经初始化 git
if not exist ".git" (
    echo [1/6] 初始化 Git 仓库...
    git init
    echo.
) else (
    echo [√] Git 仓库已存在
    echo.
)

:: 设置主分支
echo [2/6] 设置主分支为 main...
git branch -M main
echo.

:: 添加远程仓库
echo [3/6] 检查远程仓库...
git remote remove origin 2>nul
git remote add origin https://github.com/taod518/Cursor-Data-mover.git
echo [√] 远程仓库已设置
echo.

:: 添加所有文件
echo [4/6] 添加文件到 Git...
git add .
echo [√] 文件已添加
echo.

:: 提交
echo [5/6] 提交更改...
git commit -m "🎉 Initial commit: Cursor Data Migrator v1.0.0

✨ Features:
- GUI interface for easy operation
- Auto detect Cursor directories
- Support custom target drive selection
- One-click migration with symlink
- Safety checks and auto backup
- One-click rollback support
- Real-time progress display
- Detailed operation logs

📦 Files:
- cursor_migrator.py - Main program
- README.md - Documentation
- requirements.txt - Dependencies
- 使用指南.md - User guide (Chinese)
- 快速开始.txt - Quick start guide
- LICENSE - MIT License"
echo.

:: 推送
echo [6/6] 推送到 GitHub...
echo.
echo ⚠️  接下来需要输入 GitHub 凭据：
echo    Username: taod518
echo    Password: 你的 Personal Access Token （不是账户密码！）
echo.
echo 📌 如何获取 Token？
echo    1. 访问：https://github.com/settings/tokens
echo    2. 点击 "Generate new token (classic)"
echo    3. 勾选 "repo" 权限
echo    4. 生成并复制 Token
echo.
pause
echo.

git push -u origin main

if %errorLevel% == 0 (
    echo.
    echo ========================================
    echo    ✅ 推送成功！
    echo ========================================
    echo.
    echo 🎉 你的仓库已发布到：
    echo    https://github.com/taod518/Cursor-Data-mover
    echo.
    echo 📝 接下来的操作：
    echo    1. 访问仓库页面
    echo    2. 添加 Topics 标签（cursor, windows, python 等）
    echo    3. 创建 Release v1.0.0
    echo    4. 编辑仓库描述
    echo.
) else (
    echo.
    echo ========================================
    echo    ❌ 推送失败
    echo ========================================
    echo.
    echo 💡 可能的原因：
    echo    1. Token 输入错误
    echo    2. 网络连接问题
    echo    3. 仓库权限问题
    echo.
    echo 📖 查看详细帮助：GitHub推送指南.md
    echo.
)

pause

