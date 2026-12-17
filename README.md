# handwritten-notes-markdown-to-handwrite

一个给 Agent 用的 skill：用 [MarkdownToHandwrite](https://github.com/lyc07/MarkdownToHandwrite)
把 Markdown + LaTeX 排成 **A4 横向三栏、纯白底、公式黑 / note 蓝** 的手写 cheat sheet PDF。

- 正式说明与触发条件：[`SKILL.md`](SKILL.md)
- 一次踩过的坑与尺寸来源：[`references/recipe.md`](references/recipe.md)
- **发布前必读**的许可与资产限制：[`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md)
- 已验证的上游 commit：`634cf07987a9c84c59f808e03f879c9d93485374`

## 用法

把目录放到 `~/.agents/skills/handwritten-notes-markdown-to-handwrite`（或软链过去），让 Agent 读 `SKILL.md`。
先自行安装上游 MarkdownToHandwrite 并准备一个装有它依赖的 Python 环境。脚本不会下载或分发
上游的字体和 SDT 轨迹包。

```bash
python scripts/build_sheet.py \
  --repo /path/to/MarkdownToHandwrite \
  --config templates/config_a4_3col_8.6pt.json \
  --out /abs/sheet.pdf \
  col1.md col2.md col3.md
```

## 许可

本仓库自写的适配脚本与文档采用 MIT License（见 `LICENSE`）。
上游代码与数据资产不在此仓库中，其许可单独适用——尤其是
`THIRD_PARTY_NOTICES.md` 里写明的 SDT 轨迹/字体/依赖限制。
