# Git远程仓库设置指南

> **用途**: 设置GitHub/Gitee远程仓库，实现多人协作和云端备份
> **难度**: 中等（10分钟完成）
> **状态**: 待设置

---

## 📋 准备工作

### 已完成 ✅
- [x] Git本地仓库初始化
- [x] 首次提交已完成

### 待完成 ⏳
- [ ] 注册GitHub/Gitee账号
- [ ] 创建远程仓库
- [ ] 关联本地仓库
- [ ] 推送到远程

---

## 方案A: GitHub（推荐国际用户）

### Step 1: 注册GitHub账号

1. **访问**: https://github.com
2. **注册**:
   - 用户名：建议用英文（如：zhangsan-home-decoration）
   - 邮箱：常用邮箱
   - 密码：强密码
3. **验证邮箱**: 激活邮件

### Step 2: 创建新仓库

1. **登录GitHub**
2. **点击右上角"+" → "New repository"**
3. **填写信息**:
   ```
   Repository name: home-decoration-ai
   Description: 115平米三室一厅装修记录
   选择: Private（私有）⭐ 保护隐私
   不要勾选: Add a README file
   ```
4. **点击 "Create repository"**

### Step 3: 关联本地仓库

**在命令行执行**（Git Bash或CMD）:

```bash
cd D:/your-mcp-proxy/home-decoration-ai

# 关联远程仓库（替换YOUR_USERNAME）
git remote add origin https://github.com/YOUR_USERNAME/home-decoration-ai.git

# 推送到远程
git push -u origin master
```

**输入账号密码**:
- 用户名：GitHub用户名
- 密码：**不能使用GitHub密码**，需要使用Personal Access Token

### Step 4: 创建Personal Access Token（重要！）

1. **GitHub设置**:
   - 右上角头像 → Settings
   - 左侧菜单最下方：Developer settings
   - Personal access tokens → Tokens (classic)
   - Generate new token → Generate new token (classic)

2. **配置Token**:
   ```
   Note: 装修项目推送
   Expiration: 90 days 或 No expiration
   勾选权限:
   ✅ repo（全部勾选）
   ✅ workflow
   ```
   - 点击底部：Generate token

3. **复制Token**（⚠️ 只显示一次，务必保存）
   - 复制生成的token
   - 保存在安全的地方

4. **使用Token推送**:
   ```bash
   # 推送时会提示输入密码
   Username: YOUR_USERNAME
   Password: ghp_xxxxxxxxxxxxxxxxxxx（粘贴token）
   ```

---

## 方案B: Gitee（推荐国内用户）

### Step 1: 注册Gitee账号

1. **访问**: https://gitee.com
2. **注册**: 用手机号或邮箱
3. **实名认证**: 推送代码需要（可选）

### Step 2: 创建新仓库

1. **登录Gitee**
2. **点击右上角"+" → "新建仓库"**
3. **填写信息**:
   ```
   仓库名称: home-decoration-ai
   仓库介绍: 115平米三室一厅装修记录
   是否公开: 私有（选私有）⭐
   初始化仓库: 不要勾选任何选项
   ```
4. **点击 "创建"**

### Step 3: 关联本地仓库

```bash
cd D:/your-mcp-proxy/home-decoration-ai

# 关联远程仓库
git remote add origin https://gitee.com/YOUR_USERNAME/home-decoration-ai.git

# 推送到远程
git push -u origin master
```

**输入账号密码**:
- 用户名：Gitee邮箱/手机号
- 密码：Gitee密码

---

## 📝 验证设置成功

```bash
# 查看远程仓库
git remote -v
# 应该显示:
# origin  https://github.com/YOUR_USERNAME/home-decoration-ai.git (fetch)
# origin  https://github.com/YOUR_USERNAME/home-decoration-ai.git (push)

# 查看分支
git branch -a
# 应该显示:
# * master
# remotes/origin/master
```

访问你的GitHub/Gitee仓库页面，应该能看到所有文件了！

---

## 👥 添加家人协作者

### GitHub添加协作者

1. **进入仓库页面**
2. **Settings → Collaborators**
3. **点击 "Add people"**
4. **输入家人的**:
   - GitHub用户名
   - 或邮箱（会发送邀请邮件）
5. **权限选择**: Read（只读）或 Admin（可编辑）
6. **发送邀请**

家人接受邀请后就能访问仓库了！

### Gitee添加协作者

1. **进入仓库页面**
2. **设置 → 仓库成员管理**
3. **添加仓库成员**
4. **输入家人账号**
5. **设置权限**: 读取 或 写入

---

## 🔄 日常使用流程

### 你（记录者）

**每天记录后**:
```bash
cd D:/your-mcp-proxy/home-decoration-ai

# 1. 查看改动
git status

# 2. 添加修改
git add .

# 3. 提交（写清楚改了什么）
git commit -m "3月27日：购买监控设备，优化次卧窗方案"

# 4. 推送到远程
git push
```

### 家人（查看者）

**查看最新记录**:
```bash
# 方式1: 命令行
cd home-decoration-ai
git pull

# 方式2: 直接访问网页
# 打开GitHub/Gitee仓库页面
# 在线查看Markdown文件
```

---

## 📱 手机访问

### GitHub APP
1. 下载 GitHub APP（iOS/Android）
2. 登录账号
3. 访问仓库
4. 查看文件（代码模式）

### Gitee APP
1. 下载 Gitee APP
2. 登录账号
3. 浏览仓库
4. 查看文件

---

## ⚠️ 常见问题

### 问题1: 推送失败（权限错误）
**解决**: 使用Personal Access Token（GitHub）或检查密码（Gitee）

### 问题2: 推送失败（远程仓库不存在）
**解决**:
```bash
# 移除错误的远程仓库
git remote remove origin

# 重新添加
git remote add origin 正确的仓库地址
```

### 问题3: 冲突（两人同时修改）
**解决**:
```bash
# 先拉取远程修改
git pull --rebase

# 解决冲突（如果有）
# 编辑冲突文件，删除冲突标记

# 重新提交
git add .
git rebase --continue
git push
```

---

## 🔐 隐私保护

### 已设置的安全措施
- ✅ 仓库设为私有（Private）
- ✅ .gitignore忽略敏感文件
- ✅ 不记录银行卡号、密码等

### 注意事项
- ❌ 不要在文件中写：
  - 银行卡号
  - 密码
  - 身份证号
  - 手机号（可选，建议脱敏）

- ✅ 可以记录：
  - 费用金额
  - 材料品牌
  - 进度记录
  - 设计方案

---

## 📊 下一步

设置完成后：
1. ✅ 推送成功
2. ✅ 邀请家人协作
3. ✅ 设置Notion（见Notion设置指南）
4. ✅ 建立双系统同步流程

---

**文档版本**: v1.0
**创建日期**: 2025-03-27
**更新人**: AI Assistant
