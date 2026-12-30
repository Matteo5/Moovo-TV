#!/usr/bin/env python3
"""Minimal `blender` command backed by the bpy wheel (cloud / Linux without the Blender app).

Supports what the 2-5d-skill calls: `--version` and `-b --factory-startup -P script.py -- args`.
"""
import os
import runpy
import sys

import bpy

args = sys.argv[1:]
if "--version" in args:
    print("Blender " + bpy.app.version_string)
    sys.exit(0)

own = args[: args.index("--")] if "--" in args else args
script = next((own[i + 1] for i, a in enumerate(own[:-1]) if a in ("-P", "--python")), None)
if not script:
    sys.exit("usage: blender -b --factory-startup -P script.py -- args")

bpy.ops.wm.read_factory_settings()
sys.argv = ["blender", *args]
sys.path[0] = os.path.dirname(os.path.abspath(script))
runpy.run_path(script, run_name="__main__")
