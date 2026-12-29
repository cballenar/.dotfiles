# Central Keyboard Layout Lab

This directory serves as the **device-agnostic hub** for designing layouts, storing rendered visuals (SVGs and printable PDFs), and keeping shared keyboard tooling separate from physical firmware repositories.

Because both keyboards (**Toucan 2** and **Piantor**) share the same **Corne matrix geometry (3 rows × 6 columns + 3 thumb keys per half = 42 keys)**, layouts here map cleanly across hardware targets while keeping `zmk-keyboard-toucan2/` firmware-only.

---

## Directory Structure

```text
keyboard/layouts/
├── README.md                    # Layout lab guide & workflows
├── standard-qwerty.yml          # Canonical QWERTY draft (BASE, SYM, NAV, FUNC)
├── ballena-va.yml               # Ballena variant A draft
├── ballena-vb.yml               # Ballena variant B (alpha & navigation experiment)
├── ballena-vc.yml               # Ballena variant C (dedicated KB/FUNC layer experiment)
├── ballena-vlazy.yml            # Ballena variant Lazy (media controls on top row)
├── pdf/                         # Printable multi-page keymap reference PDFs
│   └── toucan2-keymap.pdf       # 3-page PDF: BASE, GAME, BALL (+ FUNC)
├── svg/                         # Rendered visual keymap diagrams from YAML drafts
│   ├── standard-qwerty.svg
│   ├── ballena-va.svg
│   ├── ballena-vb.svg
│   ├── ballena-vc.svg
│   └── ballena-vlazy.svg
└── tools/
    ├── keymap-drawer.yaml       # Shared legend/style config for keymap-drawer
    ├── render_toucan_pdf.py     # Parses Toucan 2 config/toucan.keymap -> pdf/toucan2-keymap.pdf
    ├── render_svgs.sh           # Batch renders all *.yml to svg/*.svg
    └── export_to_toucan.py      # Translates master YAML into config/toucan.keymap
```

---

## Layout Philosophy (Corne 3×6+3)

1. **Tap-Hold Thumb Cluster:**
   * Outer thumb: `ESC` / `BSPC` (Hold: `NAV` / `BNAV`)
   * Middle thumb: `TAB` / `DEL` (Hold: `Hyper`)
   * Inner thumb: `SPACE` / `RET` (Hold: `SYM` / `BSYM`)
   * Cross-holding alternate thumbs on lower layers activates `FUNC` (`GAME` uses right-side thumbs only so `SPACE` remains holdable).
2. **Home Row Mods:**
   * Left: `⌃` (Ctrl), `⌥` (Alt), `⇧` (Shift), `❖` (Gui)
   * Right: `❖` (Gui), `⇧` (Shift), `⌥` (Alt), `⌃` (Ctrl)
3. **Corner Key Discipline:**
   * Outer pinky corner keys are left empty (`""` / `none`) or reserved for `TO BASE` toggles on alternate layer groups.
4. **Mouse Actions:**
   * Index finger home-row holds (`G` and `H`) trigger `LCLK` via tap-hold (`&mkt`).

---

## Toucan 2 Visual Editing & Printable PDF Workflow

For active Toucan 2 editing, we use **[Nick Coutsos's Keymap Editor](https://nickcoutsos.github.io/keymap-editor/)** in **Local File System** mode pointed at `keyboard/zmk-keyboard-toucan2/` (editing `config/toucan.keymap`). It provides a **far superior visual UI** to ZMK Studio while preserving custom ZMK behaviors (`&mkt`), timing overrides, and hardware overlays (`toucan.json` supplies the rotated thumb geometry natively).

After saving edits to `config/toucan.keymap`, regenerate the 3-page printable reference PDF directly from the live keymap:

```bash
../beekeeb-piantor/.venv-kd/bin/python tools/render_toucan_pdf.py
```

This outputs [pdf/toucan2-keymap.pdf](pdf/toucan2-keymap.pdf) with one Letter portrait page each for:
1. `BASE · SYM · NAV · FUNC`
2. `GAME · GSYM · GALT · FUNC` (right-side thumbs only highlighted on `FUNC`)
3. `BALL · BSYM · BNAV · FUNC`

*(Legend styling lives in [tools/keymap-drawer.yaml](tools/keymap-drawer.yaml), which also disables `keymap-drawer`'s default white text stroke on layer headers so PDF.js-based viewers render labels cleanly.)*

---

## Drafting & Visualizing YAML Layouts

To explore or compare new layout ideas independently of firmware:

1. Create or copy a `.yml` file in `keyboard/layouts/` (e.g. `my-new-idea.yml`).
2. Run the batch renderer:
   ```bash
   ./tools/render_svgs.sh
   ```
3. Open `svg/my-new-idea.svg` to inspect key spacing, finger balance, and layer flow.

---

## Hardware Targets

* **Toucan 2 (ZMK):**
  * Submodule: `keyboard/zmk-keyboard-toucan2/` (firmware-only)
  * Keymap: `keyboard/zmk-keyboard-toucan2/config/toucan.keymap`
  * Firmware build: `keyboard/zmk-build/build.sh`
* **Piantor (QMK / Vial — currently unused):**
  * Config: `keyboard/beekeeb-piantor/beekeeb-piantor-cballenar.vil`
