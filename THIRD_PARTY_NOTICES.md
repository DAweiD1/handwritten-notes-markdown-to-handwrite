# Third-party notices and publishing notes

This skill's own scripts and documentation are an independent adapter. They do **not** bundle
upstream code, fonts, SDT trajectories, or the FINA 5290 sample outputs.

## MarkdownToHandwrite

- Repository: <https://github.com/lyc07/MarkdownToHandwrite>
- Validated commit: `634cf07987a9c84c59f808e03f879c9d93485374`
- Code licence: [MIT](https://github.com/lyc07/MarkdownToHandwrite/blob/main/LICENSE),
  Copyright (c) 2026 cygni. `README.md` says the project's original source code is MIT.
- **Assets are NOT covered by that blanket statement.** Read
  [`ASSET_LICENSES.md`](https://github.com/lyc07/MarkdownToHandwrite/blob/main/ASSET_LICENSES.md):
  - `src/handwritten_report/assets/sdt_trajectories.zip` — generated using SDT —
    **“Pending verification — Do not redistribute until cleared”**.
  - `font/*.ttf` — “See individual font metadata / Respective font licenses / Only fonts with
    redistribution permission may be included”.
  - background and testfont assets have their own verification status.
  - SDT source is MIT, Copyright (c) 2023 Gang Dai (not redistributed here).
- The local sample was rendered with the upstream's default fonts/SDT trajectory assets.
  Because some asset terms are still marked pending, do **not** assume the rendered PDFs,
  fonts, or the upstream directory can be relicensed as MIT or published as-is.

## Dependencies

- PyMuPDF is AGPL-3.0 (or a commercial licence from Artifex). This skill uses it to assemble
  the A4 page. If you redistribute it together with your skill or run a network service,
  the AGPL obligations may apply to the combined work. Do not vendor the dependency; list
  it as a prerequisite and review before publishing.
- reportlab, Pillow, numpy, markdown-it-py, mdit-py-plugins and Handright have their own
  licences; check `pip show`/the upstream `pyproject.toml` for the versions you install.
- SDT and its checkpoints are external; the SDT code is MIT (Copyright (c) 2023 Gang Dai).

## What is safe to put in a public skill repository

- This skill's own adapter scripts, config, and docs: yes, with your chosen licence (MIT is
  a natural choice for the adapter code), plus a link to the upstream MIT notice.
- Do **not** upload the upstream `font/` files, `sdt_trajectories.zip`, or other unresolved
  assets. Ask users to clone upstream themselves and install it locally.
- Do not use the FINA 5290 course content, or these PDF sample outputs, as public sample
  fixtures. Replace them with your own original example.

This note is a practical reading of the upstream notices (checked 2026-12-17), not legal advice.
