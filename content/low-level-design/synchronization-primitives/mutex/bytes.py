"""Starts bytes.c. Run: python3 bytes.py"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent / "build"))
from run import run
sys.exit(run(pathlib.Path(__file__).with_name("bytes.c")))
