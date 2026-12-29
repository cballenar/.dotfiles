#!/usr/bin/env python3
"""Render a 3-page printable Letter portrait PDF for the Toucan 2 ZMK keymap."""

import copy
import html
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import yaml

TOOLS_DIR = Path(__file__).resolve().parent
LAYOUTS_DIR = TOOLS_DIR.parent
KEYBOARD_DIR = LAYOUTS_DIR.parent
TOUCAN_DIR = KEYBOARD_DIR / "zmk-keyboard-toucan2"

VENV_KEYMAP = KEYBOARD_DIR / "beekeeb-piantor" / ".venv-kd" / "bin" / "keymap"
CONFIG = TOOLS_DIR / "keymap-drawer.yaml"
ZMK_KEYMAP = TOUCAN_DIR / "config" / "toucan.keymap"
DTS_LAYOUT = TOUCAN_DIR / "boards" / "shields" / "toucan" / "toucan.dtsi"
OUT_PDF = LAYOUTS_DIR / "pdf" / "toucan2-keymap.pdf"
CHROME_BIN = Path("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")

PAGES = [
    {
        "id": "base",
        "title": "Toucan 2 — Standard QWERTY",
        "subtitle": "BASE · SYM · NAV · FUNC",
        "layers": ["BASE", "SYM", "NAV", "FUNC"],
        "held": {
            "SYM": {2, 3},
            "NAV": {0, 5},
            "FUNC": {0, 2, 3, 5},
        },
    },
    {
        "id": "game",
        "title": "Toucan 2 — Gaming",
        "subtitle": "GAME · GSYM · GALT · FUNC (right-side thumbs only)",
        "layers": ["GAME", "GSYM", "GALT", "FUNC"],
        "held": {
            "GSYM": {0, 3},
            "GALT": {1, 5},
            "FUNC": {3, 5},
        },
    },
    {
        "id": "ball",
        "title": "Toucan 2 — Ballena",
        "subtitle": "BALL · BSYM · BNAV · FUNC",
        "layers": ["BALL", "BSYM", "BNAV", "FUNC"],
        "held": {
            "BSYM": {2, 3},
            "BNAV": {0, 5},
            "FUNC": {0, 2, 3, 5},
        },
    },
]


def find_keymap_bin() -> str:
    if VENV_KEYMAP.is_file():
        return str(VENV_KEYMAP)
    found = shutil.which("keymap")
    if found:
        return found
    sys.exit("Error: 'keymap' binary not found (expected keyboard/beekeeb-piantor/.venv-kd/bin/keymap or on PATH).")


def set_held_thumbs(layer_rows: list, held_indices: set[int]) -> None:
    thumbs = layer_rows[3]
    for i in range(len(thumbs)):
        if i in held_indices:
            thumbs[i] = {"type": "held"}
        elif isinstance(thumbs[i], dict) and str(thumbs[i].get("type", "")).startswith("held"):
            thumbs[i] = {"t": "▽", "type": "trans"}


def build_html(sections: list[str]) -> str:
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <title>Toucan 2 Keymap</title>
  <style>
    @page {{
      size: letter portrait;
      margin: 0.35in;
    }}
    * {{
      box-sizing: border-box;
    }}
    body {{
      margin: 0;
      padding: 0;
      font-family: -apple-system, BlinkMacSystemFont, "SF Pro Text", "Helvetica Neue", Arial, sans-serif;
      color: #24292e;
      background: #ffffff;
    }}
    .page {{
      width: 100%;
      height: 10.3in;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      break-after: page;
      page-break-after: always;
    }}
    .page.last-page {{
      break-after: auto;
      page-break-after: auto;
    }}
    .page-header {{
      display: flex;
      justify-content: space-between;
      align-items: baseline;
      border-bottom: 1.5px solid #d0d7de;
      padding-bottom: 6px;
      margin-bottom: 8px;
    }}
    .title {{
      font-size: 16px;
      font-weight: 700;
      letter-spacing: -0.01em;
    }}
    .subtitle {{
      font-size: 11px;
      color: #57606a;
      font-weight: 500;
    }}
    .diagram {{
      flex: 1;
      display: flex;
      align-items: center;
      justify-content: center;
      min-height: 0;
    }}
    .diagram svg {{
      width: auto;
      height: auto;
      max-width: 100%;
      max-height: 9.6in;
      display: block;
      margin: 0 auto;
    }}
    .page-footer {{
      text-align: right;
      font-size: 9px;
      color: #8c959f;
      margin-top: 4px;
    }}
  </style>
</head>
<body>
{''.join(sections)}
</body>
</html>
"""


def main() -> None:
    keymap_bin = find_keymap_bin()
    if not CHROME_BIN.is_file():
        sys.exit(f"Error: Google Chrome not found at {CHROME_BIN}")

    OUT_PDF.parent.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory(prefix="toucan2-pdf-") as tmp:
        tmp_dir = Path(tmp)
        parse_cmd = [keymap_bin, "-c", str(CONFIG), "parse", "-z", str(ZMK_KEYMAP), "-c", "12"]
        parsed_yaml_str = subprocess.check_output(parse_cmd, text=True)
        base_data = yaml.safe_load(parsed_yaml_str)

        sections = []
        for idx, page in enumerate(PAGES):
            data = copy.deepcopy(base_data)
            for layer_name, held_idxs in page["held"].items():
                set_held_thumbs(data["layers"][layer_name], held_idxs)
            yml_path = tmp_dir / f"{page['id']}.yaml"
            yml_path.write_text(yaml.safe_dump(data, width=160, sort_keys=False, allow_unicode=True))

            draw_cmd = [
                keymap_bin,
                "-c",
                str(CONFIG),
                "draw",
                "-d",
                str(DTS_LAYOUT),
                "-s",
                *page["layers"],
                "--",
                str(yml_path),
            ]
            svg_str = subprocess.check_output(draw_cmd, text=True)
            if svg_str.startswith("<?xml"):
                svg_str = svg_str.split("?>", 1)[1].lstrip()

            page_cls = "page" if idx < len(PAGES) - 1 else "page last-page"
            sections.append(
                f"""
  <section class="{page_cls}">
    <header class="page-header">
      <div class="title">{html.escape(page['title'])}</div>
      <div class="subtitle">{html.escape(page['subtitle'])}</div>
    </header>
    <div class="diagram">
      {svg_str}
    </div>
    <footer class="page-footer">Page {idx + 1} of {len(PAGES)}</footer>
  </section>"""
            )

        out_html = tmp_dir / "toucan2-keymap.html"
        out_html.write_text(build_html(sections))

        subprocess.check_call(
            [
                str(CHROME_BIN),
                "--headless",
                "--disable-gpu",
                "--no-pdf-header-footer",
                f"--print-to-pdf={OUT_PDF}",
                f"file://{out_html}",
            ]
        )

    print(f"Wrote {OUT_PDF} ({OUT_PDF.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
