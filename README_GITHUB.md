# 🚀 GitHub 发布完整指南

## ✅ 准备工作已完成

我已经为你准备好了所有需要的文件：

- ✅ README.md（带徽章的专业版本）
- ✅ LICENSE（MIT 许可证）
- ✅ .gitignore（忽略不必要的文件）
- ✅ 所有项目文件
- ✅ 推送脚本

## 🔐 第一步：获取 Personal Access Token

**重要：不要使用账户密码推送！使用 Token！**

### 1. 访问 GitHub Token 设置
打开浏览器访问：
```
https://github.com/settings/tokens
```

### 2. 生成新 Token
1. 点击 **"Generate new token"** → **"Generate new token (classic)"**
2. 填写信息：
   - **Note**: `Cursor-Data-Mover` （备注名称）
   - **Expiration**: 选择 **90 days**（90天过期）
   - **Select scopes**: 勾选 **`repo`**（完整仓库权限）
3. 滚动到底部，点击 **"Generate token"**
4. **立即复制 Token**（它只显示一次！）

Token 格式类似：`ghp_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx`

### 3. 保存 Token
将 Token 保存到安全的地方（如密码管理器）

---

## 📤 第二步：推送到 GitHub

### 方法 1：使用自动脚本（推荐）

1. 右键点击 **`推送到GitHub.bat`**
2. 选择 **"以管理员身份运行"**（或直接运行）
3. 按照提示操作：
   - Username: `taod518`
   - Password: **粘贴你的 Token**（不是账户密码！）

### 方法 2：手动命令行

打开命令提示符或 PowerShell，在项目目录运行：

```bash
# 初始化 Git
git init

# 设置主分支
git branch -M main

# 添加远程仓库
git remote add origin https://github.com/taod518/Cursor-Data-mover.git

# 添加所有文件
git add .

# 提交
git commit -m "🎉 Initial commit: Cursor Data Migrator v1.0.0"

# 推送
git push -u origin main
```

**输入凭据时：**
- Username: `taod518`
- Password: **粘贴你的 Token**

---

## 🎨 第三步：完善 GitHub 仓库

推送成功后，访问：https://github.com/taod518/Cursor-Data-mover

### 1. 编辑仓库描述（About）

点击右上角的齿轮图标 ⚙️，设置：

**Description:**
```
A GUI tool to migrate Cursor editor's AppData folders to another drive, freeing up C drive space using Windows symbolic links. 一键迁移 Cursor 数据文件释放 C 盘空间
```

**Website:** 留空或填写你的个人网站

**Topics:** 添加以下标签（点击后输入，按回车添加）
```
cursor
cursor-editor
windows
python
gui-application
symlink
data-migration
disk-space
productivity
developer-tools
chinese
```

点击 **"Save changes"**

### 2. 创建第一个 Release

1. 点击右侧的 **"Releases"** → **"Create a new release"**
2. 填写信息：
   - **Choose a tag**: 输入 `v1.0.0` 并点击 "Create new tag"
   - **Release title**: `🎉 v1.0.0 - Initial Release | 首次发布`
   - **Description**: 复制下面的内容

```markdown
## 🎉 首次发布 | Initial Release

### ✨ 主要功能 | Features

- 🎨 **图形界面操作** | GUI interface for easy operation
- 🔍 **自动检测目录** | Auto detect Cursor directories  
- 💾 **自定义目标盘符** | Support custom target drive selection
- 🔗 **符号链接迁移** | Migration using Windows symbolic links
- 🛡️ **安全检查机制** | Multiple safety checks and validations
- 📦 **自动备份恢复** | Auto backup and rollback support
- 📊 **实时进度显示** | Real-time progress display
- 📝 **详细操作日志** | Detailed operation logs

### 💾 释放空间 | Free Up Space

迁移后可释放 **1.5 - 7 GB** 的 C 盘空间，具体取决于 Cursor 使用情况。

After migration, you can free up **1.5 - 7 GB** of C drive space, depending on Cursor usage.

### 📦 下载使用 | Download & Usage

1. 下载项目文件 | Download project files
2. 安装 Python 3.7+ | Install Python 3.7+
3. 运行 `启动迁移工具.bat` | Run `启动迁移工具.bat`
4. 查看 [使用指南](使用指南.md) | See [User Guide](使用指南.md)

### 🔧 系统要求 | Requirements

- Windows 10/11
- Python 3.7+
- 管理员权限 | Administrator privileges

### 📖 文档 | Documentation

- [README.md](README.md) - 完整文档 | Complete documentation
- [使用指南.md](使用指南.md) - 详细教程 | Detailed tutorial
- [快速开始.txt](快速开始.txt) - 快速入门 | Quick start

---

**感谢使用！| Thanks for using!** 🎉

如有问题欢迎提 Issue | Feel free to open an issue if you have any questions.
```

3. 点击 **"Publish release"**

### 3. 设置仓库为公开（如果是私有的话）

1. 进入 **Settings** 标签
2. 滚动到最底部的 **"Danger Zone"**
3. 点击 **"Change repository visibility"**
4. 选择 **"Make public"**
5. 按提示操作

---

## 📸 第四步：添加截图（可选）

为了让项目更专业，建议添加软件截图：

### 1. 运行程序截图
运行 `cursor_migrator.py`，截取主界面图片，保存为 `screenshot.png`

### 2. 创建 images 文件夹
```bash
mkdir images
# 将截图放入 images 文件夹
```

### 3. 更新 README.md
在 README 中添加截图：
```markdown
## 📸 截图 | Screenshots

![主界面](images/screenshot.png)
```

### 4. 推送更新
```bash
git add images/screenshot.png README.md
git commit -m "📸 Add screenshot"
git push
```

---

## 🌟 第五步：推广你的项目

### 分享到社区
- 在 Cursor 相关论坛分享
- 发推文或微博
- 分享给朋友和同事

### 添加到你的 GitHub Profile
创建或编辑个人 README，添加项目链接

### 申请 GitHub Topics
你的项目可能会出现在相关 Topic 页面，获得更多曝光

---

## 📊 监控项目

### 查看统计
GitHub 提供以下统计：
- **Stars** ⭐ - 有多少人收藏
- **Forks** 🍴 - 有多少人复刻
- **Issues** 🐛 - 问题反馈
- **Insights** 📈 - 访问量、克隆量等

### 响应用户
- 及时回复 Issues
- 考虑 Pull Requests
- 保持项目活跃

---

## 🔄 以后更新代码

每次修改代码后：

```bash
# 查看修改
git status

# 添加修改
git add .

# 提交
git commit -m "描述你的修改"

# 推送
git push
```

---

## ⚠️ 安全提醒

### Token 安全
- ✅ Token 就像密码，妥善保管
- ✅ 不要将 Token 提交到代码中
- ✅ Token 过期后重新生成
- ✅ 如果泄露，立即在 GitHub 删除

### 修改密码
如果你刚才提到的 `Dongtao.18` 是真实密码，**请立即修改**！

### 保存凭据
首次输入 Token 后，Windows 会自动保存，以后推送不需要再输入。

---

## 🆘 遇到问题？

### 推送失败
**原因可能是：**
1. Token 错误 → 重新生成并输入
2. 网络问题 → 检查网络连接
3. 仓库不存在 → 确认仓库已在 GitHub 创建

**解决方法：**
```bash
# 查看错误详情
git push -u origin main -v

# 如果提示冲突
git pull origin main --allow-unrelated-histories
git push -u origin main
```

### Token 忘记了
回到 https://github.com/settings/tokens 重新生成

### 其他问题
- 查看 Git 输出的错误信息
- 搜索错误信息
- 或在 Issues 中提问

---

## 🎉 完成！

现在你的项目已经在 GitHub 上了！

**仓库地址：**
```
https://github.com/taod518/Cursor-Data-mover
```

分享给需要的人吧！🚀

---

## 📝 检查清单

推送前：
- [ ] 所有文件都已保存
- [ ] README.md 内容完整
- [ ] LICENSE 文件已创建
- [ ] .gitignore 已配置
- [ ] 获取了 Personal Access Token

推送后：
- [ ] 设置仓库描述（About）
- [ ] 添加 Topics 标签
- [ ] 创建第一个 Release
- [ ] 添加截图（可选）
- [ ] 设置仓库为公开（如果需要）

完成所有步骤，你就有了一个专业的开源项目！🎊

