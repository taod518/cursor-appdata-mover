# GitHub 安全推送指南

## ⚠️ 安全提醒

**永远不要向任何人（包括 AI）提供密码！**

## 🔐 推荐方法：使用 Personal Access Token

### 步骤 1：创建 Personal Access Token

1. 访问 GitHub：https://github.com/settings/tokens
2. 点击 "Generate new token" → "Generate new token (classic)"
3. 设置：
   - **Note**: `Cursor-Data-Mover`
   - **Expiration**: 选择过期时间（建议 90 天）
   - **Scopes**: 勾选 `repo`（完整仓库访问权限）
4. 点击 "Generate token"
5. **立即复制并保存** token（只显示一次！）

### 步骤 2：初始化 Git 仓库

在项目目录 `D:\AUG\move-tools` 运行：

```bash
# 初始化 Git
git init

# 添加所有文件
git add .

# 提交
git commit -m "🎉 Initial commit: Cursor Data Migrator v1.0.0"

# 设置主分支
git branch -M main

# 添加远程仓库
git remote add origin https://github.com/taod518/Cursor-Data-mover.git
```

### 步骤 3：推送到 GitHub

```bash
# 使用 Token 推送（会提示输入用户名和密码）
git push -u origin main
```

**输入信息：**
- Username: `taod518`
- Password: `粘贴你的 Personal Access Token`（不是账户密码！）

---

## 🚀 更简单的方法：使用 GitHub Desktop

如果不想用命令行，可以使用 GitHub Desktop：

1. 下载安装：https://desktop.github.com/
2. 登录 GitHub 账号
3. File → Add local repository → 选择 `D:\AUG\move-tools`
4. 点击 "Publish repository"
5. 选择是否公开仓库
6. 点击 "Publish"

完成！

---

## 📝 推送前检查清单

- [ ] 确保 `.gitignore` 已添加
- [ ] 确保没有敏感信息（密码、API key 等）
- [ ] README.md 内容完整
- [ ] 所有文件都已保存
- [ ] 测试过程序能正常运行

---

## 🎯 推送后的操作

### 1. 添加 README 徽章
在 README.md 顶部添加：
```markdown
[![Python Version](https://img.shields.io/badge/python-3.7+-blue.svg)](https://www.python.org/downloads/)
[![Platform](https://img.shields.io/badge/platform-Windows-brightgreen.svg)](https://www.microsoft.com/windows)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
```

### 2. 添加 Topics（标签）
在仓库页面点击设置图标，添加：
- cursor
- windows
- python
- symlink
- data-migration
- gui-application

### 3. 创建 Release
1. 进入仓库的 "Releases" 页面
2. 点击 "Create a new release"
3. Tag: `v1.0.0`
4. Title: `🎉 v1.0.0 - Initial Release`
5. 描述你的发布内容
6. 点击 "Publish release"

### 4. 添加 LICENSE
创建 `LICENSE` 文件，使用 MIT License

---

## 💡 提示

如果以后每次推送都要输入 Token 很麻烦，可以：

### 使用 Git Credential Manager
```bash
# Windows 会自动保存凭据
git config --global credential.helper wincred
```

首次输入 Token 后，以后就不需要再输入了。

---

## ⚠️ 安全注意事项

1. **Token 像密码一样保密**
2. **定期更换 Token**
3. **不要将 Token 提交到代码中**
4. **如果 Token 泄露，立即在 GitHub 撤销**

---

## 🆘 遇到问题？

### 推送被拒绝
```bash
# 先拉取远程代码
git pull origin main --allow-unrelated-histories

# 再推送
git push -u origin main
```

### 忘记 Token
回到 GitHub Settings → Tokens 重新创建

### 其他问题
查看 Git 错误信息，通常会有详细说明

