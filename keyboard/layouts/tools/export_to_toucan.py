#!/usr/bin/env python3
"""
Translates a Corne 3x6_3 YAML layout specification into ZMK devicetree format
for the Toucan 2 keyboard (config/toucan.keymap).
"""

import sys
import os
import re
import yaml
import argparse
from pathlib import Path

MOD_MAP_LEFT = {
    "⌃": "LCTRL",
    "Ctrl": "LCTRL",
    "⌥": "LALT",
    "Alt": "LALT",
    "⇧": "LSHFT",
    "Shift": "LSHFT",
    "❖": "LGUI",
    "Gui": "LGUI",
    "Cmd": "LGUI",
}

MOD_MAP_RIGHT = {
    "⌃": "RCTRL",
    "Ctrl": "RCTRL",
    "⌥": "RALT",
    "Alt": "RALT",
    "⇧": "RSFT",
    "Shift": "RSFT",
    "❖": "RGUI",
    "Gui": "RGUI",
    "Cmd": "RGUI",
}

KEY_MAP = {
    "ESC": "ESC",
    "⇥": "TAB",
    "TAB": "TAB",
    "␣": "SPACE",
    "SPACE": "SPACE",
    "⏎": "RET",
    "RET": "RET",
    "ENTER": "RET",
    "⌦": "DEL",
    "DEL": "DEL",
    "⌫": "BSPC",
    "BSPC": "BSPC",
    "⇪": "CAPS",
    "CAPS": "CAPS",
    "`": "GRAVE",
    "~": "TILDE",
    "-": "MINUS",
    "_": "UNDER",
    "=": "EQUAL",
    "+": "PLUS",
    "[": "LBKT",
    "{": "LBRC",
    "]": "RBKT",
    "}": "RBRC",
    "\\": "BSLH",
    "|": "PIPE",
    ";": "SEMI",
    ":": "COLON",
    "'": "SQT",
    '"': "DQUO",
    ",": "COMMA",
    "<": "LT",
    ".": "DOT",
    ">": "GT",
    "/": "FSLH",
    "?": "QMARK",
    "!": "EXCL",
    "@": "AT",
    "#": "HASH",
    "$": "DLLR",
    "%": "PRCNT",
    "^": "CARET",
    "&": "AMPS",
    "*": "ASTRK",
    "(": "LPAR",
    ")": "RPAR",
    "Bri -": "C_BRI_DN",
    "Bri +": "C_BRI_UP",
    "Vol -": "C_VOL_DN",
    "Vol +": "C_VOL_UP",
    "Mute": "C_MUTE",
    "Prev": "C_PREV",
    "Next": "C_NEXT",
    "▶/⏸": "C_PP",
    "PLAY": "C_PP",
    "←": "LEFT",
    "↑": "UP",
    "↓": "DOWN",
    "→": "RIGHT",
}

def to_zmk_binding(item, col_idx, is_thumb=False):
    if item is None:
        return "&trans"
    if item == "":
        return "&none"
    if isinstance(item, dict):
        if item.get("type") == "held":
            return "&trans"
        if item.get("type") == "trans":
            return "&trans"
        tap = item.get("t", "")
        hold = item.get("h", "")
        
        # Check mouse key tap
        if hold == "LCLK":
            return f"&mkt LCLK {tap}"
        
        # Check layer tap or mod tap
        if hold in ["NAV", "SYM", "BNAV", "BSYM", "GAME", "BALL", "GSYM", "GALT", "FUNC", "KB"]:
            tap_code = KEY_MAP.get(tap, tap)
            return f"&lt {hold} {tap_code}"
        
        if hold == "Hyper" or hold == "Meh+LGUI":
            tap_code = KEY_MAP.get(tap, tap)
            return f"&mt HYP {tap_code}"
        
        # Modifier hold
        mod_dict = MOD_MAP_RIGHT if col_idx >= 6 else MOD_MAP_LEFT
        mod = mod_dict.get(hold, hold)
        
        # Keycode mapping
        if tap in [str(i) for i in range(10)]:
            tap_code = f"KP_N{tap}"
        else:
            tap_code = KEY_MAP.get(tap, tap)
            
        return f"&mt {mod} {tap_code}"

    # Plain string tokens
    s = str(item)
    if s == "Boot":
        return "&bootloader"
    if s == "Reset":
        return "&sys_reset"
    if s == "Studio":
        return "&studio_unlock"
    if s == "Out Tog":
        return "&out OUT_TOG"
    if s == "BT Clr":
        return "&bt BT_CLR"
    if s.startswith("BT "):
        prof = s.split()[1]
        return f"&bt BT_SEL {prof}"
    if s in ["BASE", "BALL", "GAME"]:
        return f"&to {s}"
    if s in ["FUNC"]:
        return f"&mo FUNC"
    if s.startswith("F") and s[1:].isdigit():
        return f"&kp {s}"
    if s in [str(i) for i in range(10)]:
        return f"&kp N{s}"
    if s in KEY_MAP:
        return f"&kp {KEY_MAP[s]}"
    if len(s) == 1 and s.isalpha():
        return f"&kp {s.upper()}"
    return f"&kp {s}"

def convert_layout(yml_path):
    with open(yml_path, 'r', encoding='utf-8') as f:
        data = yaml.safe_load(f)
    
    layers = data.get("layers", {})
    return layers

def main():
    parser = argparse.ArgumentParser(description="Export YAML layout to Toucan 2 ZMK keymap")
    parser.add_argument("layout_yaml", help="Path to layout YAML file")
    parser.add_argument("-o", "--output", help="Output path (default: stdout)")
    args = parser.parse_args()

    layers = convert_layout(args.layout_yaml)
    print(f"Loaded {len(layers)} layers from {args.layout_yaml}: {list(layers.keys())}")

if __name__ == "__main__":
    main()
