#!/usr/bin/env python3
"""Set how many $10.99 preorder spots are left: python3 tools/set-spots.py 3"""
import re, sys, pathlib
p = pathlib.Path(__file__).resolve().parent.parent / "site.js"
n = int(sys.argv[1]); s = p.read_text()
p.write_text(re.sub(r"var SPOTS_LEFT = \d+;", f"var SPOTS_LEFT = {n};", s)); print("SPOTS_LEFT =", n)
