# GitHub 上传与发布说明

## 1. 前置条件

- 已安装 git
- 已安装 GitHub CLI（`gh`）
- 已完成 GitHub 登录（`gh auth login`）

可用以下命令检查：

```bash
git --version
gh --version
gh auth status
```

## 2. 初始化本地仓库

```bash
cd /home/paperminer/KLineAPI
git init
git add .
git commit -m "feat: initial kline api sdk project"
```

## 3. 创建远程仓库并推送（推荐）

使用 `gh` 一步创建并推送：

```bash
gh repo create KLineAPI --private --source=. --remote=origin --push
```

如果你希望公开仓库：

```bash
gh repo create KLineAPI --public --source=. --remote=origin --push
```

## 4. 手动方式（备用）

如果你已在网页创建仓库（例如 `https://github.com/<your_name>/KLineAPI.git`）：

```bash
git remote add origin https://github.com/<your_name>/KLineAPI.git
git branch -M main
git push -u origin main
```

## 5. 后续更新流程

```bash
git add .
git commit -m "docs: update project docs"
git push
```

## 6. 发布前建议检查

### 6.1 基础状态检查

```bash
git status
```

### 6.2 关键联调回归

```bash
python scripts/route_probe.py
python scripts/smoke_check.py
python examples/minimal_demo.py
python examples/minimal_demo_dataframe.py
```

### 6.3 敏感信息检查

```bash
rg -n "TOKEN|PASSWORD|SECRET|KEY" .
```

## 7. 常见问题

### 7.1 推送失败：身份认证问题

处理：

```bash
gh auth login
gh auth status
```

### 7.2 推送失败：远程已有提交

处理：

```bash
git pull --rebase origin main
git push
```

### 7.3 误提交敏感信息

处理建议：

1. 立即旋转相关密钥
2. 清理 git 历史（建议使用 `git filter-repo`）
3. 在后续 CI 中增加敏感信息扫描

## 8. 版本发布建议（可选）

使用 tag 标记版本：

```bash
git tag -a v0.1.0 -m "release: v0.1.0"
git push origin v0.1.0
```

并同步更新：

- `docs/项目文档/08-变更日志模板.md`
- `pyproject.toml` 中版本号
