"""Runs the sketch with the sequence word, right and with one step exchanged. Run: python3 seq.py (macOS 14.4 or newer)"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent / "build"))
from run import run
source = pathlib.Path(__file__).with_name("seq.c")
sys.exit(run(source) or run(source, "late"))
