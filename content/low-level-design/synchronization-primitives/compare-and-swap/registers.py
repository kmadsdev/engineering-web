"""Starts registers.c. Run: python3 registers.py"""
import pathlib, sys
here = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(here / "build"))
from run import run
sys.exit(run(here / "registers.c"))
