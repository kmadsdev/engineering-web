"""Lets clang check guarded.cpp and prints its warnings. Run: python3 guarded.py"""
import pathlib, re, subprocess
source = pathlib.Path(__file__).with_name("guarded.cpp")
out = subprocess.run(["clang++", "-std=c++17", "-Wthread-safety", "-fsyntax-only", source.name], cwd=source.parent, capture_output=True, text=True).stderr
for line in out.splitlines():
    if re.search(r"warning:|note:|error:", line): print(line)
