# 做法与尺寸来源

## 双色是怎么做出来的

上游 `MarkdownToHandwrite` 只有一个全局 `handwriting.ink_color`。要同页双色：

1. 把每条 note 拆成单独段落，段首写 `⟦NOTE⟧ `。
2. 解析后去掉标记，给对应 `ParagraphBlock` 设 `_is_note`。
3. 对每个 block 单独 `renderer.render([block])`；渲染前把 `renderer.engine.ink` 设为
   `black`（`#141414`）或 `blue`（`#1d3f96`）。`ReportRenderer` 会按顺序累计到同一页。
4. 三栏分别保存为 PDF/PNG，再用 PyMuPDF 的 `show_pdf_page` 拼成一页。

因为 note 另起一段，会多占行，9.4pt 的旧稿塞不进一页；8.6pt 正文 + 10.32pt 数学是这次验证过的值。
调字号时同时看 `body_font_pt` 与 `math_font_pt`，不要只改一个。

## 三栏几何

- 单栏 PDF：`94.33 × 210 mm`，300 dpi；页边距 4mm 上下、3mm 左右。
- 拼到 `297 × 210 mm` A4 横向时：外边距 4mm、栏间距 3mm，所以三栏左下角是
  `x = 4 / 101.33 / 198.66 mm`，栏宽 `94.33 mm`。刚好占满：`2×4 + 3×94.33 + 2×3 = 296.99mm`。
- 每栏高度按 210mm，`show_pdf_page` 不缩放。
- 页码不是每栏自带的：三栏统一 `show_page_numbers=false`，拼完后在底部正中加一个
  Helvetica 9pt、近黑 `0.08 0.08 0.08` 的 `1`（基线 y=8.28pt，x=418pt）。

## 复现参数

- seed 42；字号 8.6pt；数学 10.32pt；行距 1.22；`word_spacing_px=-0.3`；
  `paragraph_gap_mm=0.8`；标题间距 1.2/0.8/0.8mm；`justify_paragraphs=false`。
- 三份输入的块数只用于参考：本次验证为 33/32/33 blocks，30 条 blue note（每栏 11/8/11）。
- 预览固定 1305×923；300dpi 图 3507×2480 都由最终 PDF 渲染生成。

## 故障排查

| 现象 | 处理 |
|---|---|
| `colN: ... 2 page(s)` | 该栏塞不下。先把 note 拆成独立段、缩小字号/行距/段间距，或重分三栏，直到每栏 1 页 |
| note 没有变蓝 | 看它是否真的是段首、是 `⟦NOTE⟧ `（含后面的空格），且是普通 text block |
| 黑/蓝次数不对 | 用 `cat` 反查输入标记数；脚本会打印每栏 blue notes 数（上次为 11/8/11） |
| 背景不是纯白 | 配置必须是 `background.style="plain"`、`paper_color="#ffffff"`、`draw_margin_line=false` |
| 页码重复 | 单栏配置 `layout.show_page_numbers` 必须为 false；页码只由拼页脚本加 |
| 三栏拼偏 | 检查 `page.width_mm=94.33`、外边距 4mm、栏间距 3mm 是否被改 |
| `ModuleNotFoundError` | 用装过上游依赖的 Python（例如 `/tmp/venv_mtwh/bin/python`），不要用系统 python |

## 已验证的依赖

- Python 3.11 的 `/tmp/venv_mtwh`，`pip install -e /tmp/MarkdownToHandwrite`；上游需要 Python 3.10+。
- 上游依赖见其 `pyproject.toml`：markdown-it-py、mdit-py-plugins、numpy、Pillow、PyMuPDF、reportlab、
  handright。上游自带 `font/` 与 SDT 轨迹包，本 skill 不复制它们。
