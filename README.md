# handwritten-notes-markdown-to-handwrite

把 Markdown 笔记和 LaTeX 公式转换成手写风格 PDF 和 PNG。基于 [MarkdownToHandwrite](https://github.com/lyc07/MarkdownToHandwrite)，将三份 Markdown 分别排入 A4 横向页面的三栏，并以蓝色显示注释。

[![MarkdownToHandwrite 字体模式的三栏笔记输出，含中英文和公式特写](examples/rendered-preview.png)](examples/rendered-preview.png)

上图是字体模式的实际输出，使用 [Kalam](https://github.com/google/fonts/tree/main/ofl/kalam) 与 [霞鹜文楷](https://github.com/lxgw/LxgwWenKai)。样例 Markdown 分为[第一栏](examples/column-1.md)、[第二栏](examples/column-2.md)和[第三栏](examples/column-3.md)。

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
  --out /abs/notes.pdf --page-number '' \
  examples/column-1.md examples/column-2.md examples/column-3.md
```

复现样图时，复制模板配置并将 `handwriting.sdt_trajectory_enabled` 设为 `false`。将 `font_path` 指向 Kalam Regular，把 `math_font_path` 和 `fallback_font_path` 指向支持中文的霞鹜文楷字体文件。

## 许可

本仓库自写的适配脚本与文档采用 MIT License（见 `LICENSE`）。
上游代码与数据资产不在此仓库中，其许可单独适用——尤其是
`THIRD_PARTY_NOTICES.md` 里写明的 SDT 轨迹/字体/依赖限制。
