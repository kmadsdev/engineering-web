# Builds libs.cpp in a temporary folder and starts it. python3 libs.py
import pathlib
import subprocess
import tempfile

here = pathlib.Path(__file__).resolve().parent
with tempfile.TemporaryDirectory() as d:
    subprocess.run(["xcrun", "--sdk", "macosx", "c++", "-std=c++17", "-O2", "-o", f"{d}/libs", str(here / "libs.cpp")], check=True)
    subprocess.run([f"{d}/libs"], check=True)
