#!/usr/bin/env python3
"""Build a one-page, three-column, same-page two-colour handwritten sheet.

Requires the upstream MarkdownToHandwrite checkout (``--repo``) and a Python
environment with its dependencies installed.  The three input files are the
three columns, in reading order.  A paragraph starting with ``⟦NOTE⟧`` is
rendered in blue; everything else is rendered in black.  The marker is removed
before rendering.
"""
from __future__ import annotations

import argparse
import sys
import tempfile
from pathlib import Path

BLACK = "#141414"
BLUE = "#1d3f96"
NOTE_MARK = "⟦NOTE⟧"
A4_W_PT = 841.89
A4_H_PT = 595.28


def _load_renderer(repo: Path):
    src = repo / "src"
    if not src.is_dir():
        raise SystemExit(f"找不到 MarkdownToHandwrite 的 src 目录：{src}")
    sys.path.insert(0, str(src))
    from markdown_to_handwrite.config import load_config, color
    from markdown_to_handwrite.markdown_parser import ParagraphBlock, parse_markdown
    from markdown_to_handwrite.renderer import ReportRenderer
    return load_config, color, ParagraphBlock, parse_markdown, ReportRenderer


def _strip_note_marker(block, ParagraphBlock) -> bool:
    if (
        isinstance(block, ParagraphBlock)
        and block.parts
        and block.parts[0].kind == "text"
        and block.parts[0].text.startswith(NOTE_MARK + " ")
    ):
        block.parts[0].text = block.parts[0].text[len(NOTE_MARK + " "):]
        block._is_note = True
        return True
    return False


def _render_column(src: Path, cfg_path: Path, work: Path, idx: int,
                   load_config, color, ParagraphBlock, parse_markdown, ReportRenderer,
                   do_math_error_check: bool = False):
    cfg = load_config(cfg_path)
    cfg.handwriting.ink_color = BLACK
    blocks = parse_markdown(src.read_text(encoding="utf-8"))
    notes = sum(_strip_note_marker(b, ParagraphBlock) for b in blocks)

    renderer = ReportRenderer(cfg, base_dir=src.parent)
    black = color(BLACK, 255)
    blue = color(BLUE, 255)
    for block in blocks:
        renderer.engine.ink = blue if getattr(block, "_is_note", False) else black
        renderer.render([block])

    print(f"col{idx}: {len(blocks)} blocks, {notes} blue notes, {len(renderer.pages)} page(s)")
    if len(renderer.pages) != 1:
        raise SystemExit(
            f"第 {idx} 栏生成了 {len(renderer.pages)} 页；本流程要求每栏恰好 1 页。"
            " 请调小字号/行距或重新分配三栏内容，不能直接截断。"
        )

    png = work / f"col{idx}.png"
    pdf = work / f"col{idx}.pdf"
    renderer.pages[0].save(png)
    renderer.save_pdf(pdf)
    return pdf


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--repo", required=True, type=Path,
                   help="MarkdownToHandwrite 仓库根目录（或设置环境变量 MTWH_REPO）")
    p.add_argument("--config", required=True, type=Path)
    p.add_argument("--out", required=True, type=Path, help="最终 PDF 路径")
    p.add_argument("cols", nargs=3, type=Path, help="按阅读顺序的三栏 Markdown 文件")
    p.add_argument("--title", default="", help="PDF 元数据标题")
    p.add_argument("--page-number", default="1",
                   help="底部居中的页码；传空字符串则不画（默认 1）")
    p.add_argument("--margin-mm", type=float, default=4.0,
                   help="三栏拼到 A4 横向时的左右外边距（默认 4mm）")
    p.add_argument("--gap-mm", type=float, default=3.0, help="栏间距（默认 3mm）")
    p.add_argument("--workdir", type=Path, help="保留三栏的中间 PDF/PNG（默认用临时目录）")
    args = p.parse_args()

    repo = args.repo.expanduser().resolve()
    config = args.config.expanduser().resolve()
    out = args.out.expanduser().resolve()
    if not config.is_file():
        raise SystemExit(f"找不到配置：{config}")

    load_config, color, ParagraphBlock, parse_markdown, ReportRenderer = _load_renderer(repo)
    import fitz

    out.parent.mkdir(parents=True, exist_ok=True)
    tmp_ctx = None
    if args.workdir:
        work = args.workdir.expanduser().resolve()
        work.mkdir(parents=True, exist_ok=True)
    else:
        tmp_ctx = tempfile.TemporaryDirectory(prefix="mtwh_sheet_")
        work = Path(tmp_ctx.name)

    try:
        col_pdfs = [
            _render_column(c, config, work, i, load_config, color,
                           ParagraphBlock, parse_markdown, ReportRenderer)
            for i, c in enumerate(args.cols, 1)
        ]
        cfg_for_layout = load_config(config)
        col_w = cfg_for_layout.page.width_mm / 25.4 * 72.0
        gap = args.gap_mm / 25.4 * 72.0
        margin = args.margin_mm / 25.4 * 72.0
        total = 3 * col_w + 2 * gap + 2 * margin
        if abs(total - A4_W_PT) > 2.0:
            print(f"warning: 3 columns + gaps + margins = {total:.2f}pt, A4 width = {A4_W_PT}pt")
            raise SystemExit("栏宽/栏距/边距没有铺满 A4 横向；请调整配置后再生成。")

        doc = fitz.open()
        page = doc.new_page(width=A4_W_PT, height=A4_H_PT)
        for i, col_pdf in enumerate(col_pdfs):
            x = margin + i * (col_w + gap)
            src = fitz.open(col_pdf)
            page.show_pdf_page(fitz.Rect(x, 0, x + col_w, A4_H_PT), src, 0)
            src.close()

        if args.page_number:
            # Same low-key footer as the validated sample: Helvetica 9pt, near-black.
            page.insert_text((418, 8.280029296875), str(args.page_number), fontsize=9,
                             fontname="helv", color=(0.08, 0.08, 0.08))
        if args.title:
            doc.set_metadata({"title": args.title})
        doc.save(out, garbage=4, deflate=True)
        doc.close()

        # The two raster previews are rendered from the finished PDF, not from a column.
        d = fitz.open(out)
        page = d[0]
        for target, sx, sy in [
            (out.with_suffix(".png"), 1.55, 1.55),
            (out.with_name(out.stem + "_300dpi.png"), 3507 / A4_W_PT, 2480 / A4_H_PT),
        ]:
            pix = page.get_pixmap(matrix=fitz.Matrix(sx, sy), alpha=False)
            pix.save(str(target))
            print("preview", target.name, pix.width, "x", pix.height)
        d.close()
        print("saved", out)
    finally:
        if tmp_ctx is not None:
            tmp_ctx.cleanup()


if __name__ == "__main__":
    main()
