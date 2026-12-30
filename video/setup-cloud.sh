#!/usr/bin/env bash
# Prepares a Linux / Claude Code cloud machine for the 2-5d-skill (Blender 5 from PyPI, no GPU).
# The drawing engine is a separate step: see README.md.
set -euo pipefail
here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
home="${SHORTS_HOME:-$HOME/.2-5d-skill}"
py="$home/venv/bin/python"

if ! ldconfig -p | grep -q libEGL.so.1; then
  apt-get install -y -q libegl1 libgl1 || { apt-get update -q; apt-get install -y -q libegl1 libgl1; }
fi
command -v ffmpeg >/dev/null || apt-get install -y -q ffmpeg

mkdir -p "$home"
[ -x "$py" ] || python3.13 -m venv "$home/venv"
"$py" -m pip --version >/dev/null 2>&1 || "$py" -m ensurepip
"$py" -m pip install -q --disable-pip-version-check \
  "bpy==5.3.1" numpy scipy opencv-python-headless soundfile pillow skia-python faster-whisper

printf '#!/bin/sh\nexec "%s" "%s/blender-headless.py" "$@"\n' "$py" "$here" > /usr/local/bin/blender
chmod +x /usr/local/bin/blender

mkdir -p "$HOME/.claude/skills"
cp -r "$here/skill/2-5d-skill" "$HOME/.claude/skills/"

blender --version
"$py" "$here/skill/2-5d-skill/scripts/short.py" check || true
