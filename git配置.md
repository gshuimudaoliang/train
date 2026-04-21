# Git 配置与推送过程记录

本文档记录 `Train` 仓库从本地初始化、基础配置、远程配置到首次推送 GitHub 的完整过程，便于后续复用和排查。

## 一、仓库基础信息

- 本地路径：`E:\workspace\javawork\train`
- 默认分支：`main`
- 远程仓库：`git@github.com:gshuimudaoliang/train.git`
- 首次提交：`7473844 chore: initial commit`

## 二、本地仓库初始化

在项目目录下初始化 Git 仓库，并直接指定默认分支为 `main`：

```bash
git init -b main
```

初始化完成后，仓库进入未提交状态，主要包含以下内容：

- `.codex/`
- `AGENTS.md`
- `CLAUDE.md`
- `docs/`
- `specs/`

## 三、本地基础配置

### 1. 检查本地 Git 用户配置

确认当前机器已经配置 Git 用户信息：

```bash
git config --get user.name
git config --get user.email
```

本次实际读取到的配置为：

- `user.name=shuimudaoliang`
- `user.email=shuimudaoliang@gmail.com`

### 2. 创建 `.gitignore`

为了避免把本地缓存、日志、构建产物和编辑器垃圾文件提交到仓库，新增了 [`.gitignore`](/E:/workspace/javawork/train/.gitignore)。

当前忽略规则主要覆盖：

- IDE 配置目录，如 `.idea/`、`.vscode/`
- 日志文件，如 `*.log`
- 环境变量文件，如 `.env`
- Python 缓存和虚拟环境
- Node 依赖目录，如 `node_modules/`
- Java / 通用构建产物，如 `target/`、`build/`、`dist/`
- 临时文件，如 `*.tmp`

### 3. 创建 `.gitattributes`

为了统一文本文件行尾，并避免二进制文件在 Git 中被错误处理，新增了 [`.gitattributes`](/E:/workspace/javawork/train/.gitattributes)。

当前配置包含：

- 常见文本文件统一按 `LF` 保存到仓库
- Windows 脚本如 `*.ps1`、`*.bat`、`*.cmd` 保持 `CRLF`
- `png/docx/rar/jar` 等明确标记为二进制
- `*.drawio` 保持文本格式，便于 diff

### 4. 创建 `README.md`

为了让仓库有基础说明，新增了 [`README.md`](/E:/workspace/javawork/train/README.md)，内容包括：

- 项目当前状态
- 目录结构说明
- 协作前必读文件
- TeamWorkFlow 约束
- 常用 Git 命令

## 四、首次提交

先把当前仓库内容全部加入暂存区：

```bash
git add .
```

然后创建第一次提交：

```bash
git commit -m "chore: initial commit"
```

提交成功后生成首个提交：

```text
7473844a8e7d2c593af2b4491d22620586a6cae8
```

## 五、远程仓库配置

### 1. 先配置 HTTPS 远程

最初先把 GitHub 仓库地址配置为 `origin`：

```bash
git remote add origin https://github.com/gshuimudaoliang/train.git
```

### 2. HTTPS 推送失败

首次尝试推送时，出现了认证相关错误：

```text
fatal: could not read Username for 'https://github.com': No such file or directory
```

这说明当前环境没有可用的交互式凭证输入方式，无法通过 HTTPS 直接完成登录。

### 3. 改为 SSH 方式

随后将远程地址切换为 SSH：

```bash
git remote set-url origin git@github.com:gshuimudaoliang/train.git
```

同时确认本机已有 SSH 密钥文件：

- `C:\Users\Administrator\.ssh\id_rsa`
- `C:\Users\Administrator\.ssh\id_rsa.pub`

### 4. GitHub 添加公钥

将本机公钥添加到 GitHub 账户的 `SSH and GPG keys` 中，完成仓库访问授权。

### 5. 处理 22 端口受限问题

测试 SSH 连接时发现：

```text
ssh: connect to host github.com port 22: Connection refused
```

这说明当前环境无法直接访问 GitHub 默认的 `22` 端口。

为绕过该限制，仓库级别配置了 `core.sshCommand`，改为走 GitHub SSH 的 `443` 通道：

```bash
git config core.sshCommand "C:/Windows/System32/OpenSSH/ssh.exe -i C:/Users/Administrator/.ssh/id_rsa -o UserKnownHostsFile=C:/Users/Administrator/.ssh/known_hosts -o StrictHostKeyChecking=accept-new -o Hostname=ssh.github.com -o Port=443"
```

这样当前仓库在执行 Git SSH 操作时，会：

- 强制使用系统自带 `OpenSSH`
- 指定现有私钥文件
- 使用 `C:\Users\Administrator\.ssh\known_hosts`
- 通过 `ssh.github.com:443` 建立连接

## 六、首次推送过程

### 1. 普通推送失败

在解决 SSH 权限问题后，首次推送又遇到远程分支已有内容：

```text
! [rejected] main -> main (fetch first)
```

这说明远程 `main` 分支已经存在提交，本地不能直接快进推送。

### 2. 选择强制覆盖远程

根据实际需要，最终采用本地覆盖远程的方式：

```bash
git push -u origin main --force
```

推送成功后，建立了本地 `main` 到远程 `origin/main` 的跟踪关系。

## 七、最终状态

当前仓库状态如下：

- 本地分支：`main`
- 跟踪分支：`origin/main`
- 远程地址：`git@github.com:gshuimudaoliang/train.git`
- 推送方式：SSH
- SSH 通道：`ssh.github.com:443`

可通过以下命令确认：

```bash
git status --short --branch
git remote -v
git branch -vv
```

## 八、后续常用命令

### 1. 查看状态

```bash
git status
```

### 2. 拉取远程更新

```bash
git pull
```

### 3. 提交本地修改

```bash
git add .
git commit -m "docs: update project docs"
```

### 4. 推送到远程

```bash
git push
```

## 九、补充说明

本次过程中出现过以下典型问题：

- HTTPS 推送无法交互认证
- 默认 SSH `22` 端口不可达
- 运行环境默认家目录与真实 SSH 密钥目录不一致
- 远程 `main` 分支已有初始化提交

最终采用的稳定方案是：

1. 本地保留 `main` 作为默认分支
2. 远程使用 GitHub SSH 地址
3. 仓库级配置 `core.sshCommand`
4. 通过 `ssh.github.com:443` 推送
5. 使用强制推送让远程与本地初始化状态保持一致

后续如果不变更 SSH 配置，正常开发时直接使用 `git push` / `git pull` 即可。
