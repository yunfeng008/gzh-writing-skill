# gzh-writing-skill · 亲子公众号写作流水线

一套 [Agent Skills 标准](https://agentskills.io) 的技能包：把「口述素材 → 去AI化成稿 → 纸感排版 → 封面/贴图 → 搜索优化」整条公众号写作流水线固化下来，交给 Claude Code / Codex / ZCode 这类编码智能体执行。

它不是"帮你写得像 AI"的提示词合集，而是一套带边界的生产流程——每条规矩都来自真实发布中的翻车与返工：平台点名"低创作度"之后的同质化三查、贴图展示窗实测 0.6:1 竖向裁切、封面消息列表 2.35:1 横带裁切、AI味清单逐条校准出"不许标的个人手法"……

## 快速安装（推荐）

把下面这句话发给你的 Agent（Claude Code / Codex / ZCode 等支持 Agent Skills 的工具）：

```
帮我安装这个 skill：https://github.com/yunfeng008/gzh-writing-skill
```

Agent 会读这个仓库，把 `gzh-write`、`gzh-seo` 两个文件夹装进技能目录，装完即可用"写一篇……"触发。手动安装见下。

## 两个技能

| 技能 | 干什么 |
|---|---|
| `gzh-write` | 一键全流程：口述素材 → 四件套（初稿 / 纸感排版 HTML / 封面两用图 900×900 / 贴图竖版图 900×1200），含同质化三查、写作红线、渲染目检 |
| `gzh-seo` | 微信搜一搜 SEO + AI 搜索 GEO：定词、自然植入、合集命名、红线 |

## 安装

把 `gzh-write/`、`gzh-seo/` 两个文件夹整个复制进你的技能目录（**文件夹名别改**）：

```
Claude Code   ~/.claude/skills/
Codex / 其他   ~/.agents/skills/
```

然后在对话里说"写一篇……"或点名技能即可。

## 中文机械检查器

`gzh-write/scripts/`（即 `references/scripts/`）里的 `check_prose.py` 来自 [KKKKhazix/human-writing](https://github.com/KKKKhazix/human-writing)（MIT），规则原样未改，在此致谢。配套的 `check_draft.py` 是薄包装：自动截取初稿正文、按你的语感边界豁免特定类别（默认豁免中文冒号/破折号）。零依赖，`python3` 直接跑。

## 用之前，先建一份语感清单

这套流程的灵魂不是模板，是**语感清单**：把你发布过的最佳文章提炼成"目标文风"特征，把每一次改稿纠错升级成规则。没有它，流程只会产出"合格的通稿"；有了它，AI 写出来才像你。`gzh-write/SKILL.md` 末尾附了自建指南，十几条就能起步。

## 脱敏说明

本包由作者自用的私有技能脱敏而来：孩子与家人的信息、真实文件路径、账号数据、私有工具引用已全部移除，清单中的例句已泛化。原版未公开。

## License

MIT
