# Publish to GitHub

这个仓库已经按单 Skill GitHub 仓库结构整理好，根目录直接包含 `SKILL.md`。

## 1. 本地检查

```bash
python scripts/validate_skill.py
```

## 2. 初始化 Git

```bash
git init
git add -A
git commit -m "feat: initial release of shit-paper-writer"
git branch -M main
```

## 3. 在 GitHub 创建空仓库

推荐仓库名：

```text
shit-paper-writer
```

不要勾选自动生成 README / LICENSE，因为本地已经有。

## 4. Push

```bash
git remote add origin https://github.com/<OWNER>/shit-paper-writer.git
git push -u origin main
```

## 5. 验证 skills CLI 发现

```bash
npx skills add <OWNER>/shit-paper-writer --list
```

应输出 `shit-paper-writer`。

## 6. 测试安装

Codex：

```bash
npx skills add <OWNER>/shit-paper-writer -g -a codex -y
```

Claude Code：

```bash
npx skills add <OWNER>/shit-paper-writer -g -a claude-code -y
```

## 7. 测试临时调用

```bash
npx skills use <OWNER>/shit-paper-writer@shit-paper-writer
```

## 8. 可选：README Badge

把以下内容放到 README 顶部，并把 `OWNER` 换成真实 GitHub owner：

```markdown
[![skills.sh](https://skills.sh/b/OWNER/shit-paper-writer)](https://skills.sh/OWNER/shit-paper-writer)
```

## Release 建议

第一个 GitHub Release：

- Tag: `v1.0.0`
- Title: `shit-paper-writer v1.0.0`
- Attach: `dist/shit-paper-writer.skill`

`.skill` 文件本质上是 ZIP，可用于支持上传 Skill 包的客户端；CLI 用户直接从 GitHub 安装即可。
