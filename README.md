# shit-paper-writer

> 用真正的学术方法，严肃研究一件根本没必要这么认真研究的事情。

`shit-paper-writer` 是一个面向 Agent Skills 生态的写作 Skill，用于规划、撰写、修改和审查 **S.H.I.T / 学术整活风格**论文。

它的目标不是把网络段子套进论文模板，而是保持方法、实验、统计和论文结构尽可能真实，让幽默来自 **“研究对象的荒谬性 × 学术处理的严肃性”**。

## 能做什么

- 生成 S.H.I.T 风格 Research Proposal
- 把普通研究题目改造成“构石级”选题
- 设计有实际含义的整活指标、消融与失败分析
- 根据真实实验结果写 Abstract / Methods / Results / Discussion / Conclusion
- 审查论文是否“太普通”或“太像低质量段子”
- 保持 deadpan（一本正经）写法，控制笑点密度
- 防止伪造实验结果、p 值、样本量与真实参考文献

## 核心原则

> **A reproducible paper about a gloriously unnecessary question.**

强 S.H.I.T 风格通常满足：

1. 研究对象日常、荒诞、过分具体或文化特异；
2. 方法必须真的适配研究问题；
3. Methods / Results 大部分像正常论文；
4. 日常概念被严肃地 operationalize 成指标；
5. 笑点主要出现在标题、指标名、少量图注、Discussion 和结尾；
6. 有真实实验时绝不编造数据。

## 安装

本仓库采用标准 `SKILL.md` 根目录布局，可被 `skills` CLI 直接发现。`skills` CLI 支持 Codex、Claude Code、Cursor、OpenCode 等大量 Agent。

### 直接安装

```bash
npx skills add <github-user>/shit-paper-writer
```

例如仓库发布后，如果 GitHub 用户名是 `alice`：

```bash
npx skills add alice/shit-paper-writer
```

### 安装到 Codex

```bash
npx skills add <github-user>/shit-paper-writer -g -a codex
```

### 安装到 Claude Code

```bash
npx skills add <github-user>/shit-paper-writer -g -a claude-code
```

### 先确认仓库能被识别

```bash
npx skills add <github-user>/shit-paper-writer --list
```

应看到：

```text
shit-paper-writer
```

### 不安装，临时使用

```bash
npx skills use <github-user>/shit-paper-writer@shit-paper-writer
```

## 使用示例

```text
Use the shit-paper-writer skill.
We have real experiment results for DongShiLM.
Draft the Results and Discussion sections without inventing any values.
Target strong / 构石-level S.H.I.T flavor.
```

或者：

```text
使用 shit-paper-writer skill，以 audit 模式检查这篇论文。
重点检查：是否太像普通论文、是否笑点过密、方法与研究对象是否真的匹配、是否有伪造实验数据。
```

更多示例见 [`examples/USAGE.md`](examples/USAGE.md)。

## 仓库结构

```text
shit-paper-writer/
├── SKILL.md                       # Skill 主指令；Agent 入口
├── README.md
├── LICENSE
├── VERSION
├── CHANGELOG.md
├── CONTRIBUTING.md
├── PUBLISH.md                     # GitHub 发布与安装验证步骤
├── references/
│   └── STYLE_ANALYSIS.md          # S.H.I.T 论文风格拆解
├── templates/
│   └── PAPER_SKELETON.md          # 论文骨架模板
├── examples/
│   └── USAGE.md                   # 调用示例
├── scripts/
│   └── validate_skill.py          # 零第三方依赖的本地校验器
└── .github/workflows/
    └── validate-skill.yml         # Push / PR 自动校验
```

## 本地校验

```bash
python scripts/validate_skill.py
```

正常输出：

```text
OK: shit-paper-writer
```

## 更新 / 删除

```bash
npx skills update shit-paper-writer
npx skills remove shit-paper-writer
```

## 发布到 skills.sh

`skills.sh` 的排行榜/目录数据来自 `skills` CLI 的匿名安装遥测。仓库公开后，用户通过 CLI 安装即可进入其生态统计。你也可以在 README 中加入安装量 Badge：

```markdown
[![skills.sh](https://skills.sh/b/OWNER/shit-paper-writer)](https://skills.sh/OWNER/shit-paper-writer)
```

把 `OWNER` 替换为 GitHub 用户名或组织名。

## Integrity

这个 Skill 可以把题目写得荒谬，但不应该把实验写假。

- 不伪造实验结果、样本量、p 值、置信区间、模型输出；
- 不把虚构引用伪装成真实文献；
- 真实方法对应真实参考文献；
- 假设数字必须明确标为 illustrative / hypothetical；
- 对真实人物、真实机构、真实资助信息不做虚假声明。

## License

MIT. See [`LICENSE`](LICENSE).
