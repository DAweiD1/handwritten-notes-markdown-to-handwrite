---
name: handwritten-notes-markdown-to-handwrite
description: >
  用开源项目 MarkdownToHandwrite 把 Markdown + LaTeX 排成 A4 横向三栏的手写 cheat sheet。
  固化三栏窄版、同页双色（公式/标题/正文黑，note 蓝）、纯白底、拼回整页、页码、预览和检查。
  当用户说「用 MarkdownToHandwrite」「三栏手写速查表」「公式黑注释蓝」「手写 cheat sheet」
  或要复用这次的三栏双色排版时使用。与 handwritten-notes-codex 的区别：本 skill 调上游项目的 SDT 手写引擎，
  不做另一套 HTML 渲染；与 handwritten-notes-holograph 的区别：这个不需要 XeLaTeX。
metadata:
  version: "0.1.0"
  upstream: https://github.com/lyc07/MarkdownToHandwrite
  validated_commit: 634cf07987a9c84c59f808e03f879c9d93485374
  revision: "2026-12-17"
---

# MarkdownToHandwrite · 三栏双色手写速查表

把一份已经按三栏分好的 Markdown（三份 `col*.md`）用 MarkdownToHandwrite 渲染，再拼成
**A4 横向 1 页、三栏、纯白底、公式黑 `#141414` / note 蓝 `#1d3f96`** 的 PDF。

## 先读边界

- 本 skill 是上游项目的**外层适配**，不是重写的渲染器；必须另装
  [MarkdownToHandwrite](https://github.com/lyc07/MarkdownToHandwrite)（验证于 commit
  `634cf07987a9c84c59f808e03f879c9d93485374`）。
- 本 skill **不打包上游的代码、字体、SDT 轨迹包或受版权保护的样张**。
  上游 `ASSET_LICENSES.md` 明确写着：内置 `sdt_trajectories.zip` 是
  **“Pending verification — Do not redistribute until cleared”**，`font/*.ttf` 也各不相同；
  MIT 只覆盖项目的原创源代码。公开/开源本 skill 前先看 `THIRD_PARTY_NOTICES.md`。
- 上游原生只支持一次渲染一种墨色。**同页双色**是本 skill 的逐 block 切换
  `renderer.engine.ink` 实现的，不是上游的开关。
- 本脚本只接受 **三栏各恰好 1 页**。页数不对会直接报错；不要截掉内容，应该调小字号/行距或重新分栏。

## 输入怎么写

准备三份 Markdown，按最终阅读顺序放进 `col1 / col2 / col3`。每份使用上游支持的
Markdown + `$LaTeX$`；**每条要变蓝的 note 必须单独成段，并以 `⟦NOTE⟧ ` 开头**：

```md
# L1 Introduction to Derivatives（衍生品导论）

**Stock payoff（股票到期支付）**：$\pi_L=S_T,\quad\pi_S=-S_T$

⟦NOTE⟧ $S_T$ 到期股价，L 多头，S 空头
```

- 标记只在段首生效，脚本解析后会剥掉它；不要给普通正文或公式加这个标记。
- 标题/普通正文/公式都与 note 一样由上游渲染，只是颜色不同。
- 三份文件是**人工/Agent 分栏**的结果：脚本不会根据内容自动决定栏界。

## 运行

用已经装好上游依赖的 Python（例如 `/tmp/venv_mtwh/bin/python`），不要用裸系统 Python。
在本 skill 目录下：

```bash
python scripts/build_sheet.py \
  --repo /path/to/MarkdownToHandwrite \
  --config templates/config_a4_3col_8.6pt.json \
  --out /abs/out/sheet.pdf \
  --title "FINA5290 三栏第1面 · MarkdownToHandwrite · 公式黑/注释蓝 · 纯白底" \
  --page-number 1 \
  /abs/col1.md /abs/col2.md /abs/col3.md
```

- `--repo` 也可用环境变量 `MTWH_REPO` 提醒自己；`--workdir DIR` 可保留三栏中间 PDF/PNG，否则用临时目录。
- 会产生 `sheet.pdf`、`sheet.png`（1305×923，预览）、`sheet_300dpi.png`（3507×2480）。
- 默认就是已验证的 `config_a4_3col_8.6pt.json`：94.33×210mm 窄栏、8.6pt 正文、10.32pt 数学、
  行距 1.22、纯白底、页边 4mm 上下 / 3mm 左右。三栏按 x=4 / 101.33 / 198.66mm 拼到 A4 横向，
  栏间 3mm。配置里的 `show_page_numbers=false`：总页码是拼完后统一加的。

## 验证清单（每次都要看）

1. 三个 `colN:` 行都应显示 `1 page(s)`。如果报错，说明分栏/字号塞不下——先调整再生成。
2. 打开 `sheet.png`：一页三栏，公式有上下标/分式，黑蓝只落在 note 上，底部只有一个页码，
   没有裁切、重叠、缺字。
3. `sheet.pdf` 应为 1 页、841.89×595.28pt（A4 横向）。默认种子 42、8.6pt；需要复现时不要改种子。
4. 背景是真正的 `(255,255,255)`；旧奶油色 `#fffdf8` 的像素数应为 0。

## 文件

| 文件 | 用途 |
|---|---|
| `scripts/build_sheet.py` | 渲染三栏、逐 block 切黑/蓝、拼 A4、页码、两种 PNG；每栏必须 1 页 |
| `templates/config_a4_3col_8.6pt.json` | 已验证的三栏窄版配置 |
| `references/recipe.md` | 做法细节、位置/尺寸来源、故障排查 |
| `THIRD_PARTY_NOTICES.md` | 上游许可、资产限制、依赖提醒 |

需要另一种布局（例如 4 页、每页 3 栏）时，按同样的三文件一组重复调用后合并；现有脚本只固化了
这一次验证过的「一页三栏」。
