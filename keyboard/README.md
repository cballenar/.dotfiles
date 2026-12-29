# Split Keyboard Ergonomics & Layout Philosophy

This directory contains my keyboard configurations for split ergonomic keyboards (Piantor and Toucan 2).

While each keyboard runs on different hardware and firmware (QMK/Vial vs. ZMK), they share a unified layout philosophy that preserves known patterns, maximizes intuitive access to symbols/editing keys, and mirrors function/action keys to both hands.

## Directory Separation

- **`layouts/`**: Device-agnostic master layout specs (`.yml`), rendered SVG previews (`svg/`), printable reference PDFs (`pdf/`), and shared visual/export tooling (`tools/`).
- **`zmk-keyboard-toucan2/`**: Git submodule for the Toucan 2 ZMK firmware fork (kept firmware-only so it stays close to upstream).
- **`beekeeb-piantor/`**: Piantor Pro 42 QMK/Vial config and local `keymap-drawer` Python virtualenv (`.venv-kd`).
- **`zmk-build/`**: Gitignored local Docker west build workspace for compiling Toucan 2 firmware.

## Core Ideas

- **Tap-Hold Thumb Keys**:
  - **Outer thumb**: `ESC` / `BSPC` (Hold: `NAV` / `BNAV`)
  - **Middle thumb**: `TAB` / `DEL` (Hold: `Hyper`)
  - **Inner thumb**: `SPACE` / `RET` (Hold: `SYM` / `BSYM`)
- **Home Row Mods**:
  - `Ctrl-Alt-Shift-Super` :: `Super-Shift-Alt-Ctrl` (Outer pinky to index finger).
  - Available on main typing layers (`BASE`, `BALL`, `SYM`, `NAV`, `BSYM`, `BNAV`) but intentionally stripped out of gaming layers.
- **Discourage the use of corner keys**: Top outer column (pinky) keys are left blank or used as reset keys (`TO BASE`). This reduces pinky stretching and prepares muscle memory for true 3x5 setups.
- **Toggable Layer Sets**:
  - Because keyboard features cause ripple effects, different setups can be tested as a whole group (`BASE`, `GAME`, `BALL`).
  - Switch between groups via the `FUNC` layer (accessible from cross-thumb holds on `SYM`/`NAV`/`BSYM`/`BNAV`, and right-side thumbs on `GSYM`/`GALT`).
  - When in toggable layers, the top outer keys act as isolated reset toggles back to `BASE`.
- **Mirroring keys for one-handed operation**: Essential keys like editing, navigation, and media are mirrored or accessible with either hand (critical when one hand is anchored to a mouse/trackpad).
- **Flatten Keys Behind Layers**: Symbols and numbers behind a layer are "flattened" so shifted variants live on their own keys instead of requiring Shift + Layer chords.

## Shared Typo-Prevention Logic (Timing Tuning)

Achieving smooth Home Row Mods and Layer Taps requires exacting firmware configurations. Without them, fast typing leads to "ghost clicks" or accidental modifier holds. Both keyboards are tuned to the following universal logic:

1. **Tap-Preferred Flavor (Permissive Hold = 0)**: Prioritize the keystroke. If you roll over keys rapidly, the firmware resolves the key value, not the modifier.
2. **140ms Tapping Term**: A fast cutoff requiring an intentional 140ms hold to trigger a modifier or layer shift.
3. **Quick-Tap (Tap-then-Hold)**: Tap a dual-function key, release, and immediately hold again to repeat the key natively (e.g., `fffffff`). QMK uses ~150ms measured from release; ZMK uses ~250ms measured from the *initial press*.

## Editing & Visuals Workflow

- **Toucan 2 (ZMK)**: Day-to-day keymap editing is done with **[Nick Coutsos's Keymap Editor](https://nickcoutsos.github.io/keymap-editor/)** in **Local File System** mode pointed at `keyboard/zmk-keyboard-toucan2/` (editing `config/toucan.keymap`). It offers a far superior visual UI compared to ZMK Studio while preserving custom behaviors, timings, and hardware overlays.
- **Piantor (QMK/Vial)**: Edited via the Vial GUI (`.vil` file). Currently unused.
- **Printable PDF Reference**: Regenerate the 3-page Toucan 2 PDF (`layouts/pdf/toucan2-keymap.pdf`) directly from `config/toucan.keymap` with:
  ```bash
  keyboard/beekeeb-piantor/.venv-kd/bin/python keyboard/layouts/tools/render_toucan_pdf.py
  ```
- **Firmware Builds (Toucan 2)**: Built locally via Docker using `keyboard/zmk-build/build.sh`.

## Universal Layer Architecture

```mermaid
graph TD
    subgraph QWERTY_Group ["QWERTY Group"]
        BASE["0: BASE (QWERTY)"] -->|"LT Space / Ret"| SYM["1: SYM (Symbols / Numbers)"]
        BASE -->|"LT Esc / Bspc"| NAV["2: NAV (Navigation / Media)"]
        SYM -->|"MO 9"| FUNC["9: FUNC (F-Keys / BT / Boot / Layer Select)"]
        NAV -->|"MO 9"| FUNC
    end

    subgraph Gaming_Group ["Gaming Group"]
        GAME["3: GAME (Gaming Base)"] -->|"LT Esc / Ret"| GSYM["4: GSYM (Left Numbers / Symbols)"]
        GAME -->|"LT Tab / Bspc"| GALT["5: GALT (Mirrored Alphas)"]
        GSYM -->|"MO 9 (right outer thumb)"| FUNC
        GALT -->|"MO 9 (right inner thumb)"| FUNC
        GAME -->|"TO BASE"| BASE
        GSYM -->|"TO BASE"| BASE
        GALT -->|"TO BASE"| BASE
    end

    subgraph Ballena_Group ["Ballena Group"]
        BALL["6: BALL (Ballena)"] -->|"LT Space / Ret"| BSYM["7: BSYM (Symbols / Numbers)"]
        BALL -->|"LT Esc / Bspc"| BNAV["8: BNAV (Navigation / Media)"]
        BSYM -->|"MO 9"| FUNC
        BNAV -->|"MO 9"| FUNC
        BALL -->|"TO BASE"| BASE
    end

    FUNC -->|"TO GAME"| GAME
    FUNC -->|"TO BALL"| BALL
    FUNC -->|"TO BASE"| BASE

    TP["Trackpad Touch"] -->|"MO 10"| MOUSE["10: MOUSE (Clicks)"]
```
