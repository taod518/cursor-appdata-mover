# 🚀 Cursor Data Migrator | Cursor 数据迁移工具

<div align="center">

[![Python Version](https://img.shields.io/badge/python-3.7+-blue.svg)](https://www.python.org/downloads/)
[![Platform](https://img.shields.io/badge/platform-Windows-brightgreen.svg)](https://www.microsoft.com/windows)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Language](https://img.shields.io/badge/language-中文-red.svg)](README.md)

**一键迁移 Cursor 数据文件，释放 C 盘空间 💾**

**Migrate Cursor AppData with one click, free up C drive space**

[简体中文](README.md) | English (Coming soon)

</div>

---

## 📖 简介 | Introduction

一个用于将 Cursor 编辑器的 AppData 文件夹迁移到其他盘符的图形界面工具，帮助释放 C 盘空间。使用 Windows 符号链接技术，确保迁移后软件正常运行。

A GUI tool to migrate Cursor editor's AppData folders to another drive, freeing up C drive space using Windows symbolic links.

## 功能特点

- 🎯 **图形界面操作** - 简单易用，无需命令行知识
- 🔗 **符号链接技术** - 使用 Windows 符号链接，迁移后软件正常运行
- 🛡️ **安全可靠** - 多重安全检查，自动备份，支持一键回滚
- 📊 **实时进度** - 显示迁移进度和详细日志
- 💾 **空间管理** - 自动检测文件大小和目标盘可用空间

## 系统要求

- Windows 10/11
- Python 3.7 或更高版本
- 管理员权限（创建符号链接需要）

## 安装

1. 克隆或下载本项目
2. 安装依赖（可选）：
```bash
pip install -r requirements.txt
```

> **注意**: `psutil` 是可选依赖。如果不安装，程序会使用 Windows 内置的 `tasklist` 命令检测进程。

## 使用方法

### 重要提示

⚠️ **使用前请务必**：
1. 关闭所有 Cursor 窗口
2. 以管理员身份运行本工具
3. 确保目标盘符有足够的可用空间

### 启动程序

**方法一：以管理员身份运行**
- 右键点击 `cursor_migrator.py`
- 选择"以管理员身份运行"

**方法二：从管理员命令行启动**
```bash
python cursor_migrator.py
```

### 操作步骤

1. **查看当前状态**
   - 程序会自动检测 Cursor 文件夹位置和大小
   - 显示是否已经是符号链接

2. **选择目标位置**
   - 从下拉框选择目标盘符（如 D:, E: 等）
   - 或手动输入完整路径

3. **开始迁移**
   - 点击"开始迁移"按钮
   - 程序会进行安全检查
   - 确认后开始迁移过程

4. **等待完成**
   - 观察进度条和日志输出
   - 迁移完成后会提示成功

## 迁移原理

本工具使用 Windows 符号链接（Symbolic Link）技术：

1. 将原文件夹从 `C:\Users\用户名\AppData\Roaming\Cursor` 移动到目标位置（如 `D:\CursorData\Roaming\Cursor`）
2. 在原位置创建符号链接指向新位置
3. Cursor 软件访问原路径时，会自动重定向到新位置
4. 对软件完全透明，无需修改任何配置

## 迁移的文件夹

程序会迁移以下文件夹（如果存在）：

- `C:\Users\用户名\AppData\Roaming\Cursor` - 配置文件、扩展、设置等
- `C:\Users\用户名\AppData\Local\Cursor` - 缓存、日志等本地数据

## 回滚功能

如果迁移后遇到问题，可以使用回滚功能恢复：

1. 再次运行程序
2. 程序会检测到符号链接
3. 点击"回滚迁移"按钮
4. 文件会被移回原位置

## 安全保障

- ✅ 管理员权限检查
- ✅ Cursor 进程检测（防止文件占用）
- ✅ 目标空间充足性验证
- ✅ 文件完整性校验
- ✅ 自动备份机制
- ✅ 异常自动回滚
- ✅ 详细操作日志

## 常见问题

### 1. 提示"需要管理员权限"
- 右键程序选择"以管理员身份运行"

### 2. 提示"Cursor 正在运行"
- 关闭所有 Cursor 窗口后重试

### 3. 迁移后 Cursor 无法启动
- 使用回滚功能恢复
- 或手动删除符号链接，将备份文件夹改回原名

### 4. 如何验证迁移成功
- 打开 Cursor，检查所有设置和扩展是否正常
- 在文件资源管理器中，原路径会显示为快捷方式图标

## 技术细节

- **GUI 框架**: tkinter（Python 内置）
- **符号链接**: `os.symlink()` 或 `mklink /D`
- **进程检测**: `psutil` 或 `tasklist`
- **文件操作**: `shutil` 标准库

## 注意事项

1. 迁移过程中请勿操作 Cursor 或关闭迁移工具
2. 建议在迁移前手动备份重要数据
3. 目标盘符不应是可移动设备（如 U 盘）
4. 迁移后不要删除目标文件夹，否则 Cursor 无法运行

## 许可证

MIT License

## 作者

Created for Cursor users who need to free up C drive space.



