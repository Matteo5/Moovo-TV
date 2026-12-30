#!/usr/bin/env bash
# Prepares a Linux / Claude Code cloud machine for the 2-5d-skill (Blender 5 from PyPI, no GPU).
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

# Drawing engine by paullabs, at the commit the skill is pinned to
if [ ! -f "$home/engine/historia.py" ]; then
  commit="$(sed -n 's/^COMMIT = "\(.*\)"$/\1/p' "$here/skill/2-5d-skill/scripts/short.py")"
  src="$(mktemp -d)"
  git -C "$src" init -q
  git -C "$src" fetch -q --depth 1 https://github.com/paullabs/historias-em-codigo "$commit"
  git -C "$src" checkout -q FETCH_HEAD
  cp -r "$src/skills/historias-em-codigo" "$home/engine"
  cp "$src/LICENSE" "$home/engine/LICENSE"
  rm -rf "$src"
fi
short="$here/skill/2-5d-skill/scripts/short.py"
"$py" "$short" setup
"$py" "$short" check
