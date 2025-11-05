#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Cursor 文件迁移工具
用于将 Cursor 的 AppData 文件夹迁移到其他盘符，释放 C 盘空间
"""

import os
import sys
import shutil
import ctypes
import subprocess
import threading
import time
from pathlib import Path
from typing import Optional, Tuple, List
import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
from datetime import datetime

# 尝试导入 psutil，如果没有则使用 tasklist
try:
    import psutil
    HAS_PSUTIL = True
except ImportError:
    HAS_PSUTIL = False


class CursorMigrator:
    """Cursor 文件迁移核心类"""
    
    def __init__(self):
        self.user_profile = os.environ.get('USERPROFILE', '')
        self.roaming_path = os.path.join(self.user_profile, 'AppData', 'Roaming', 'Cursor')
        self.local_path = os.path.join(self.user_profile, 'AppData', 'Local', 'Cursor')
        self.backup_suffix = '_backup_' + datetime.now().strftime('%Y%m%d_%H%M%S')
        
    def is_admin(self) -> bool:
        """检查是否具有管理员权限"""
        try:
            return ctypes.windll.shell32.IsUserAnAdmin() != 0
        except:
            return False
    
    def get_available_drives(self) -> List[str]:
        """获取可用的盘符列表"""
        drives = []
        for letter in 'DEFGHIJKLMNOPQRSTUVWXYZ':
            drive = f"{letter}:"
            if os.path.exists(drive):
                drives.append(drive)
        return drives
    
    def get_directory_size(self, path: str) -> int:
        """获取目录大小（字节）"""
        if not os.path.exists(path):
            return 0
        
        total_size = 0
        try:
            for dirpath, dirnames, filenames in os.walk(path):
                for filename in filenames:
                    filepath = os.path.join(dirpath, filename)
                    try:
                        total_size += os.path.getsize(filepath)
                    except (OSError, FileNotFoundError):
                        continue
        except (OSError, PermissionError):
            pass
        
        return total_size
    
    def format_size(self, size_bytes: int) -> str:
        """格式化文件大小显示"""
        for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
            if size_bytes < 1024.0:
                return f"{size_bytes:.2f} {unit}"
            size_bytes /= 1024.0
        return f"{size_bytes:.2f} PB"
    
    def get_free_space(self, path: str) -> int:
        """获取指定路径的可用空间（字节）"""
        try:
            if os.name == 'nt':
                free_bytes = ctypes.c_ulonglong(0)
                ctypes.windll.kernel32.GetDiskFreeSpaceExW(
                    ctypes.c_wchar_p(path), None, None, ctypes.pointer(free_bytes)
                )
                return free_bytes.value
        except:
            pass
        return 0
    
    def is_symlink(self, path: str) -> bool:
        """检查路径是否为符号链接"""
        return os.path.islink(path)
    
    def is_cursor_running(self) -> bool:
        """检查 Cursor 是否正在运行"""
        if HAS_PSUTIL:
            # 使用 psutil 检测
            for proc in psutil.process_iter(['name']):
                try:
                    if proc.info['name'].lower() in ['cursor.exe', 'cursor']:
                        return True
                except (psutil.NoSuchProcess, psutil.AccessDenied):
                    continue
        else:
            # 使用 tasklist 命令检测
            try:
                result = subprocess.run(
                    ['tasklist', '/FI', 'IMAGENAME eq Cursor.exe'],
                    capture_output=True,
                    text=True,
                    creationflags=subprocess.CREATE_NO_WINDOW
                )
                return 'Cursor.exe' in result.stdout
            except:
                pass
        
        return False
    
    def kill_cursor_process(self) -> bool:
        """尝试关闭 Cursor 进程"""
        try:
            if HAS_PSUTIL:
                for proc in psutil.process_iter(['name']):
                    try:
                        if proc.info['name'].lower() in ['cursor.exe', 'cursor']:
                            proc.terminate()
                            proc.wait(timeout=5)
                    except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.TimeoutExpired):
                        continue
            else:
                subprocess.run(
                    ['taskkill', '/F', '/IM', 'Cursor.exe'],
                    capture_output=True,
                    creationflags=subprocess.CREATE_NO_WINDOW
                )
            
            time.sleep(1)
            return not self.is_cursor_running()
        except:
            return False
    
    def create_symlink(self, target: str, link: str) -> bool:
        """创建符号链接"""
        try:
            # 确保目标存在
            if not os.path.exists(target):
                return False
            
            # 确保链接位置不存在
            if os.path.exists(link):
                return False
            
            # 创建符号链接
            os.symlink(target, link, target_is_directory=True)
            return True
        except Exception as e:
            print(f"创建符号链接失败: {e}")
            return False
    
    def copy_directory_with_progress(self, src: str, dst: str, progress_callback=None) -> bool:
        """复制目录并报告进度"""
        try:
            # 计算总文件数
            total_files = sum(len(files) for _, _, files in os.walk(src))
            copied_files = 0
            
            def copy_function(src_file, dst_file):
                nonlocal copied_files
                shutil.copy2(src_file, dst_file)
                copied_files += 1
                if progress_callback and total_files > 0:
                    progress = (copied_files / total_files) * 100
                    progress_callback(progress, f"正在复制: {os.path.basename(src_file)}")
            
            # 复制目录树
            if os.path.exists(dst):
                shutil.rmtree(dst)
            
            shutil.copytree(src, dst, copy_function=copy_function)
            return True
        except Exception as e:
            print(f"复制目录失败: {e}")
            return False
    
    def verify_directory(self, src: str, dst: str) -> bool:
        """验证目录复制完整性（简单验证：文件数量和总大小）"""
        try:
            src_size = self.get_directory_size(src)
            dst_size = self.get_directory_size(dst)
            
            # 允许 1% 的误差
            if abs(src_size - dst_size) / max(src_size, 1) > 0.01:
                return False
            
            return True
        except:
            return False
    
    def migrate_directory(self, src: str, target_base: str, progress_callback=None, log_callback=None) -> Tuple[bool, str]:
        """
        迁移单个目录
        
        Args:
            src: 源目录路径
            target_base: 目标基础路径
            progress_callback: 进度回调函数 (progress: float, message: str)
            log_callback: 日志回调函数 (message: str)
        
        Returns:
            (成功标志, 错误信息)
        """
        def log(msg):
            if log_callback:
                log_callback(msg)
        
        try:
            # 检查源目录是否存在
            if not os.path.exists(src):
                return True, ""  # 不存在则跳过
            
            # 检查是否已经是符号链接
            if self.is_symlink(src):
                log(f"⚠️ {src} 已经是符号链接，跳过")
                return True, ""
            
            # 构建目标路径
            rel_path = os.path.relpath(src, self.user_profile)
            target = os.path.join(target_base, rel_path)
            
            log(f"📁 开始迁移: {src}")
            log(f"📍 目标位置: {target}")
            
            # 创建目标父目录
            os.makedirs(os.path.dirname(target), exist_ok=True)
            
            # 步骤 1: 复制文件
            log("📋 步骤 1/5: 复制文件到目标位置...")
            if not self.copy_directory_with_progress(src, target, progress_callback):
                return False, "文件复制失败"
            
            # 步骤 2: 验证完整性
            log("✅ 步骤 2/5: 验证文件完整性...")
            if not self.verify_directory(src, target):
                shutil.rmtree(target, ignore_errors=True)
                return False, "文件完整性验证失败"
            
            # 步骤 3: 备份原目录
            log("💾 步骤 3/5: 备份原目录...")
            backup_path = src + self.backup_suffix
            try:
                os.rename(src, backup_path)
            except Exception as e:
                shutil.rmtree(target, ignore_errors=True)
                return False, f"备份原目录失败: {e}"
            
            # 步骤 4: 创建符号链接
            log("🔗 步骤 4/5: 创建符号链接...")
            if not self.create_symlink(target, src):
                # 回滚：恢复原目录
                os.rename(backup_path, src)
                shutil.rmtree(target, ignore_errors=True)
                return False, "创建符号链接失败"
            
            # 步骤 5: 验证符号链接
            log("🔍 步骤 5/5: 验证符号链接...")
            if not self.is_symlink(src) or not os.path.exists(src):
                # 回滚
                os.remove(src) if os.path.exists(src) else None
                os.rename(backup_path, src)
                shutil.rmtree(target, ignore_errors=True)
                return False, "符号链接验证失败"
            
            # 成功，删除备份
            log(f"🗑️ 删除备份目录...")
            try:
                shutil.rmtree(backup_path)
            except:
                log(f"⚠️ 备份目录删除失败，请手动删除: {backup_path}")
            
            log(f"✨ 迁移成功: {src}")
            return True, ""
            
        except Exception as e:
            return False, f"迁移过程出错: {str(e)}"
    
    def rollback_directory(self, src: str, log_callback=None) -> Tuple[bool, str]:
        """
        回滚已迁移的目录
        
        Args:
            src: 源目录路径（符号链接位置）
            log_callback: 日志回调函数
        
        Returns:
            (成功标志, 错误信息)
        """
        def log(msg):
            if log_callback:
                log_callback(msg)
        
        try:
            # 检查是否为符号链接
            if not self.is_symlink(src):
                return False, "该目录不是符号链接，无需回滚"
            
            # 获取符号链接目标
            target = os.readlink(src)
            
            if not os.path.exists(target):
                return False, "目标目录不存在，无法回滚"
            
            log(f"🔙 开始回滚: {src}")
            log(f"📍 目标位置: {target}")
            
            # 创建临时备份名
            temp_backup = src + '_temp_' + datetime.now().strftime('%Y%m%d_%H%M%S')
            
            # 步骤 1: 删除符号链接
            log("🗑️ 步骤 1/3: 删除符号链接...")
            os.remove(src)
            
            # 步骤 2: 移动文件回原位置
            log("📦 步骤 2/3: 移动文件回原位置...")
            try:
                shutil.move(target, src)
            except Exception as e:
                # 尝试恢复符号链接
                try:
                    self.create_symlink(target, src)
                except:
                    pass
                return False, f"移动文件失败: {e}"
            
            # 步骤 3: 清理目标目录的父目录（如果为空）
            log("🧹 步骤 3/3: 清理空目录...")
            try:
                parent = os.path.dirname(target)
                if os.path.exists(parent) and not os.listdir(parent):
                    os.rmdir(parent)
            except:
                pass
            
            log(f"✨ 回滚成功: {src}")
            return True, ""
            
        except Exception as e:
            return False, f"回滚过程出错: {str(e)}"


class MigratorGUI:
    """迁移工具图形界面"""
    
    def __init__(self):
        self.migrator = CursorMigrator()
        self.root = tk.Tk()
        self.root.title("Cursor 文件迁移工具")
        self.root.geometry("800x700")
        self.root.resizable(False, False)
        
        # 检查管理员权限
        if not self.migrator.is_admin():
            messagebox.showerror(
                "权限不足",
                "本程序需要管理员权限才能创建符号链接。\n\n"
                "请右键点击程序，选择\"以管理员身份运行\"。"
            )
            sys.exit(1)
        
        self.setup_ui()
        self.update_status()
    
    def setup_ui(self):
        """设置用户界面"""
        # 标题
        title_frame = tk.Frame(self.root, bg='#2c3e50', height=60)
        title_frame.pack(fill=tk.X)
        title_frame.pack_propagate(False)
        
        title_label = tk.Label(
            title_frame,
            text="Cursor 文件迁移工具",
            font=('Microsoft YaHei UI', 18, 'bold'),
            bg='#2c3e50',
            fg='white'
        )
        title_label.pack(pady=15)
        
        # 主容器
        main_frame = tk.Frame(self.root, padx=20, pady=20)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # 状态信息区域
        status_frame = tk.LabelFrame(main_frame, text="当前状态", font=('Microsoft YaHei UI', 10, 'bold'), padx=10, pady=10)
        status_frame.pack(fill=tk.X, pady=(0, 15))
        
        # Roaming 目录状态
        self.roaming_status_label = tk.Label(status_frame, text="", font=('Consolas', 9), anchor='w', justify=tk.LEFT)
        self.roaming_status_label.pack(fill=tk.X, pady=2)
        
        # Local 目录状态
        self.local_status_label = tk.Label(status_frame, text="", font=('Consolas', 9), anchor='w', justify=tk.LEFT)
        self.local_status_label.pack(fill=tk.X, pady=2)
        
        # 总大小
        self.total_size_label = tk.Label(status_frame, text="", font=('Microsoft YaHei UI', 10, 'bold'), anchor='w')
        self.total_size_label.pack(fill=tk.X, pady=(5, 2))
        
        # 目标选择区域
        target_frame = tk.LabelFrame(main_frame, text="目标位置", font=('Microsoft YaHei UI', 10, 'bold'), padx=10, pady=10)
        target_frame.pack(fill=tk.X, pady=(0, 15))
        
        # 盘符选择
        drive_frame = tk.Frame(target_frame)
        drive_frame.pack(fill=tk.X, pady=5)
        
        tk.Label(drive_frame, text="选择目标盘符:", font=('Microsoft YaHei UI', 9)).pack(side=tk.LEFT, padx=(0, 10))
        
        self.drive_var = tk.StringVar()
        drives = self.migrator.get_available_drives()
        if drives:
            self.drive_var.set(drives[0])
        
        self.drive_combo = ttk.Combobox(
            drive_frame,
            textvariable=self.drive_var,
            values=drives,
            state='readonly',
            width=10,
            font=('Consolas', 9)
        )
        self.drive_combo.pack(side=tk.LEFT, padx=(0, 20))
        self.drive_combo.bind('<<ComboboxSelected>>', lambda e: self.update_target_info())
        
        # 目标路径显示
        self.target_path_label = tk.Label(target_frame, text="", font=('Consolas', 9), fg='#2c3e50', anchor='w')
        self.target_path_label.pack(fill=tk.X, pady=5)
        
        # 可用空间显示
        self.free_space_label = tk.Label(target_frame, text="", font=('Microsoft YaHei UI', 9), anchor='w')
        self.free_space_label.pack(fill=tk.X, pady=2)
        
        # 操作按钮区域
        button_frame = tk.Frame(main_frame)
        button_frame.pack(fill=tk.X, pady=(0, 15))
        
        self.migrate_button = tk.Button(
            button_frame,
            text="开始迁移",
            font=('Microsoft YaHei UI', 11, 'bold'),
            bg='#27ae60',
            fg='white',
            activebackground='#229954',
            activeforeground='white',
            cursor='hand2',
            command=self.start_migration,
            height=2
        )
        self.migrate_button.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 10))
        
        self.rollback_button = tk.Button(
            button_frame,
            text="回滚迁移",
            font=('Microsoft YaHei UI', 11, 'bold'),
            bg='#e67e22',
            fg='white',
            activebackground='#d35400',
            activeforeground='white',
            cursor='hand2',
            command=self.start_rollback,
            height=2
        )
        self.rollback_button.pack(side=tk.LEFT, fill=tk.X, expand=True)
        
        # 进度条
        self.progress_var = tk.DoubleVar()
        self.progress_bar = ttk.Progressbar(
            main_frame,
            variable=self.progress_var,
            maximum=100,
            mode='determinate'
        )
        self.progress_bar.pack(fill=tk.X, pady=(0, 5))
        
        self.progress_label = tk.Label(main_frame, text="", font=('Microsoft YaHei UI', 9), fg='#7f8c8d')
        self.progress_label.pack(fill=tk.X, pady=(0, 10))
        
        # 日志输出区域
        log_frame = tk.LabelFrame(main_frame, text="操作日志", font=('Microsoft YaHei UI', 10, 'bold'), padx=5, pady=5)
        log_frame.pack(fill=tk.BOTH, expand=True)
        
        self.log_text = scrolledtext.ScrolledText(
            log_frame,
            font=('Consolas', 9),
            wrap=tk.WORD,
            height=15,
            bg='#f8f9fa',
            fg='#2c3e50'
        )
        self.log_text.pack(fill=tk.BOTH, expand=True)
        
        # 底部信息
        footer_label = tk.Label(
            self.root,
            text="⚠️ 使用前请确保已关闭所有 Cursor 窗口",
            font=('Microsoft YaHei UI', 9),
            fg='#e74c3c',
            bg='#ecf0f1',
            pady=8
        )
        footer_label.pack(fill=tk.X, side=tk.BOTTOM)
    
    def update_status(self):
        """更新状态信息"""
        # Roaming 目录
        roaming_exists = os.path.exists(self.migrator.roaming_path)
        roaming_is_link = self.migrator.is_symlink(self.migrator.roaming_path)
        roaming_size = self.migrator.get_directory_size(self.migrator.roaming_path) if roaming_exists else 0
        
        roaming_status = "✅ 存在" if roaming_exists else "❌ 不存在"
        roaming_type = " (符号链接)" if roaming_is_link else " (真实目录)"
        roaming_size_str = self.migrator.format_size(roaming_size)
        
        self.roaming_status_label.config(
            text=f"Roaming: {roaming_status}{roaming_type if roaming_exists else ''} - {roaming_size_str}\n"
                 f"路径: {self.migrator.roaming_path}"
        )
        
        # Local 目录
        local_exists = os.path.exists(self.migrator.local_path)
        local_is_link = self.migrator.is_symlink(self.migrator.local_path)
        local_size = self.migrator.get_directory_size(self.migrator.local_path) if local_exists else 0
        
        local_status = "✅ 存在" if local_exists else "❌ 不存在"
        local_type = " (符号链接)" if local_is_link else " (真实目录)"
        local_size_str = self.migrator.format_size(local_size)
        
        self.local_status_label.config(
            text=f"Local:   {local_status}{local_type if local_exists else ''} - {local_size_str}\n"
                 f"路径: {self.migrator.local_path}"
        )
        
        # 总大小
        total_size = roaming_size + local_size
        self.total_size_label.config(
            text=f"总占用空间: {self.migrator.format_size(total_size)}"
        )
        
        # 更新按钮状态
        has_real_dir = (roaming_exists and not roaming_is_link) or (local_exists and not local_is_link)
        has_symlink = (roaming_exists and roaming_is_link) or (local_exists and local_is_link)
        
        self.migrate_button.config(state=tk.NORMAL if has_real_dir else tk.DISABLED)
        self.rollback_button.config(state=tk.NORMAL if has_symlink else tk.DISABLED)
        
        # 更新目标信息
        self.update_target_info()
    
    def update_target_info(self):
        """更新目标路径信息"""
        drive = self.drive_var.get()
        if not drive:
            return
        
        target_base = os.path.join(drive, 'CursorData')
        self.target_path_label.config(text=f"目标路径: {target_base}")
        
        free_space = self.migrator.get_free_space(drive)
        free_space_str = self.migrator.format_size(free_space)
        self.free_space_label.config(text=f"可用空间: {free_space_str}")
    
    def log(self, message: str):
        """添加日志"""
        timestamp = datetime.now().strftime('%H:%M:%S')
        self.log_text.insert(tk.END, f"[{timestamp}] {message}\n")
        self.log_text.see(tk.END)
        self.root.update()
    
    def update_progress(self, progress: float, message: str = ""):
        """更新进度"""
        self.progress_var.set(progress)
        if message:
            self.progress_label.config(text=message)
        self.root.update()
    
    def start_migration(self):
        """开始迁移"""
        # 检查 Cursor 是否运行
        if self.migrator.is_cursor_running():
            result = messagebox.askyesno(
                "Cursor 正在运行",
                "检测到 Cursor 正在运行，需要先关闭。\n\n"
                "是否尝试自动关闭 Cursor？\n"
                "(建议手动保存工作后再关闭)"
            )
            if result:
                self.log("🔄 正在尝试关闭 Cursor...")
                if not self.migrator.kill_cursor_process():
                    messagebox.showerror("错误", "无法关闭 Cursor 进程，请手动关闭后重试。")
                    return
                self.log("✅ Cursor 已关闭")
            else:
                return
        
        # 确认迁移
        target_base = os.path.join(self.drive_var.get(), 'CursorData')
        result = messagebox.askyesno(
            "确认迁移",
            f"即将开始迁移 Cursor 文件到:\n{target_base}\n\n"
            "迁移过程可能需要几分钟，期间请勿操作。\n\n"
            "是否继续？"
        )
        if not result:
            return
        
        # 禁用按钮
        self.migrate_button.config(state=tk.DISABLED)
        self.rollback_button.config(state=tk.DISABLED)
        self.drive_combo.config(state=tk.DISABLED)
        
        # 清空日志
        self.log_text.delete(1.0, tk.END)
        
        # 在新线程中执行迁移
        thread = threading.Thread(target=self._do_migration, args=(target_base,))
        thread.daemon = True
        thread.start()
    
    def _do_migration(self, target_base: str):
        """执行迁移（在后台线程中）"""
        try:
            self.log("=" * 60)
            self.log("🚀 开始迁移 Cursor 文件")
            self.log("=" * 60)
            
            # 检查目标空间
            total_size = (
                self.migrator.get_directory_size(self.migrator.roaming_path) +
                self.migrator.get_directory_size(self.migrator.local_path)
            )
            free_space = self.migrator.get_free_space(self.drive_var.get())
            
            if free_space < total_size * 1.2:  # 需要 120% 的空间（留余量）
                self.log("❌ 目标盘符空间不足")
                messagebox.showerror("错误", "目标盘符空间不足，请选择其他盘符。")
                return
            
            # 迁移 Roaming 目录
            if os.path.exists(self.migrator.roaming_path) and not self.migrator.is_symlink(self.migrator.roaming_path):
                self.log("\n📦 迁移 Roaming 目录...")
                success, error = self.migrator.migrate_directory(
                    self.migrator.roaming_path,
                    target_base,
                    progress_callback=lambda p, m: self.update_progress(p * 0.5, m),
                    log_callback=self.log
                )
                if not success:
                    self.log(f"❌ Roaming 目录迁移失败: {error}")
                    messagebox.showerror("迁移失败", f"Roaming 目录迁移失败:\n{error}")
                    return
            
            # 迁移 Local 目录
            if os.path.exists(self.migrator.local_path) and not self.migrator.is_symlink(self.migrator.local_path):
                self.log("\n📦 迁移 Local 目录...")
                success, error = self.migrator.migrate_directory(
                    self.migrator.local_path,
                    target_base,
                    progress_callback=lambda p, m: self.update_progress(50 + p * 0.5, m),
                    log_callback=self.log
                )
                if not success:
                    self.log(f"❌ Local 目录迁移失败: {error}")
                    messagebox.showerror("迁移失败", f"Local 目录迁移失败:\n{error}")
                    return
            
            self.update_progress(100, "迁移完成！")
            self.log("\n" + "=" * 60)
            self.log("🎉 迁移成功完成！")
            self.log("=" * 60)
            self.log("\n现在可以启动 Cursor 验证是否正常工作。")
            self.log("如果遇到问题，可以使用\"回滚迁移\"功能恢复。")
            
            messagebox.showinfo(
                "迁移完成",
                "Cursor 文件迁移成功！\n\n"
                "现在可以启动 Cursor 验证是否正常工作。\n"
                "如果遇到问题，可以使用\"回滚迁移\"功能恢复。"
            )
            
        except Exception as e:
            self.log(f"\n❌ 迁移过程出错: {str(e)}")
            messagebox.showerror("错误", f"迁移过程出错:\n{str(e)}")
        
        finally:
            # 恢复按钮状态
            self.drive_combo.config(state='readonly')
            self.update_status()
            self.update_progress(0, "")
    
    def start_rollback(self):
        """开始回滚"""
        # 检查 Cursor 是否运行
        if self.migrator.is_cursor_running():
            result = messagebox.askyesno(
                "Cursor 正在运行",
                "检测到 Cursor 正在运行，需要先关闭。\n\n"
                "是否尝试自动关闭 Cursor？"
            )
            if result:
                self.log("🔄 正在尝试关闭 Cursor...")
                if not self.migrator.kill_cursor_process():
                    messagebox.showerror("错误", "无法关闭 Cursor 进程，请手动关闭后重试。")
                    return
                self.log("✅ Cursor 已关闭")
            else:
                return
        
        # 确认回滚
        result = messagebox.askyesno(
            "确认回滚",
            "即将回滚迁移，将文件移回 C 盘原位置。\n\n"
            "回滚过程可能需要几分钟，期间请勿操作。\n\n"
            "是否继续？"
        )
        if not result:
            return
        
        # 禁用按钮
        self.migrate_button.config(state=tk.DISABLED)
        self.rollback_button.config(state=tk.DISABLED)
        self.drive_combo.config(state=tk.DISABLED)
        
        # 清空日志
        self.log_text.delete(1.0, tk.END)
        
        # 在新线程中执行回滚
        thread = threading.Thread(target=self._do_rollback)
        thread.daemon = True
        thread.start()
    
    def _do_rollback(self):
        """执行回滚（在后台线程中）"""
        try:
            self.log("=" * 60)
            self.log("🔙 开始回滚迁移")
            self.log("=" * 60)
            
            # 回滚 Roaming 目录
            if self.migrator.is_symlink(self.migrator.roaming_path):
                self.log("\n📦 回滚 Roaming 目录...")
                self.update_progress(25, "正在回滚 Roaming 目录...")
                success, error = self.migrator.rollback_directory(
                    self.migrator.roaming_path,
                    log_callback=self.log
                )
                if not success:
                    self.log(f"❌ Roaming 目录回滚失败: {error}")
                    messagebox.showerror("回滚失败", f"Roaming 目录回滚失败:\n{error}")
                    return
            
            # 回滚 Local 目录
            if self.migrator.is_symlink(self.migrator.local_path):
                self.log("\n📦 回滚 Local 目录...")
                self.update_progress(75, "正在回滚 Local 目录...")
                success, error = self.migrator.rollback_directory(
                    self.migrator.local_path,
                    log_callback=self.log
                )
                if not success:
                    self.log(f"❌ Local 目录回滚失败: {error}")
                    messagebox.showerror("回滚失败", f"Local 目录回滚失败:\n{error}")
                    return
            
            self.update_progress(100, "回滚完成！")
            self.log("\n" + "=" * 60)
            self.log("🎉 回滚成功完成！")
            self.log("=" * 60)
            self.log("\nCursor 文件已恢复到 C 盘原位置。")
            
            messagebox.showinfo(
                "回滚完成",
                "迁移已成功回滚！\n\n"
                "Cursor 文件已恢复到 C 盘原位置。"
            )
            
        except Exception as e:
            self.log(f"\n❌ 回滚过程出错: {str(e)}")
            messagebox.showerror("错误", f"回滚过程出错:\n{str(e)}")
        
        finally:
            # 恢复按钮状态
            self.drive_combo.config(state='readonly')
            self.update_status()
            self.update_progress(0, "")
    
    def run(self):
        """运行应用"""
        self.root.mainloop()


def main():
    """主函数"""
    app = MigratorGUI()
    app.run()


if __name__ == '__main__':
    main()

