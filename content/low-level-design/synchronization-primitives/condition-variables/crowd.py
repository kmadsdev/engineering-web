"""Starts crowd.c. Run: python3 crowd.py"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent / "build"))
from run import run
sys.exit(run(pathlib.Path(__file__).with_name("crowd.c")))
