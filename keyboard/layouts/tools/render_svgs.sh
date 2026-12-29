#!/usr/bin/env bash
# Batch render all layout YAML files in keyboard/layouts/ to keyboard/layouts/svg/
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
LAYOUTS_DIR="$(cd "${SCRIPT_DIR}/.." && pwd)"
SVG_DIR="${LAYOUTS_DIR}/svg"
KEYMAP_BIN="${LAYOUTS_DIR}/../beekeeb-piantor/.venv-kd/bin/keymap"

if [[ ! -x "${KEYMAP_BIN}" ]]; then
  # Fallback to PATH keymap if venv not present
  KEYMAP_BIN="$(command -v keymap || true)"
fi

if [[ -z "${KEYMAP_BIN}" || ! -x "${KEYMAP_BIN}" ]]; then
  echo "Error: 'keymap' binary not found. Please activate the virtualenv in keyboard/beekeeb-piantor/.venv-kd." >&2
  exit 1
fi

mkdir -p "${SVG_DIR}"

count=0
for yml in "${LAYOUTS_DIR}"/*.yml; do
  [[ -e "${yml}" ]] || continue
  filename="$(basename "${yml}")"
  name="${filename%.yml}"
  target_svg="${SVG_DIR}/${name}.svg"

  echo "Rendering ${filename} -> svg/${name}.svg..."
  "${KEYMAP_BIN}" draw "${yml}" > "${target_svg}"
  count=$((count + 1))
done

echo "Successfully rendered ${count} layout SVG(s) in ${SVG_DIR}."
