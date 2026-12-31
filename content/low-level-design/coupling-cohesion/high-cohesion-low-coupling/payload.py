# What git really prints for two commits, and the same in the form that a program should read.
# Run: python3 payload.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "build"))
import history

folder = history.make()
both = ["checkout/mails.py", "checkout/pages.py"]
plan = [files for _, files in history.plan()]
last = max(i for i, files in enumerate(plan) if set(both) <= set(files))
name = f"HEAD~{len(plan) - 1 - last}"
print(history.git(folder, "log", "-1", "--name-only", name).decode())
raw = history.git(folder, "log", "-2", "--name-only", "-z", "--format=%x01%h", name)
for i in range(0, min(len(raw), 96), 16):
    part = raw[i:i + 16]
    print(f"{i:04x}  {part.hex(' '):47}  {''.join(chr(b) if 32 <= b < 127 else '.' for b in part)}")
