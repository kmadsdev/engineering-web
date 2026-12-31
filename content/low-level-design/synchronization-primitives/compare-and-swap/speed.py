"""Starts speed.c. Run: python3 speed.py ways, or between, or pause"""
import pathlib, sys
here = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(here / "build"))
from run import run

if sys.argv[1:] not in (["ways"], ["between"], ["pause"]): sys.exit("Choose one: ways, between or pause")
sys.exit(run(here / "speed.c", sys.argv[1]))
