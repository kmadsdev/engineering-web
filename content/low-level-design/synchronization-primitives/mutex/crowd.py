"""Starts crowd.c (with locks.h and build/porter.h). Run: python3 crowd.py threads, or length, or handover"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent / "build"))
from run import run

if sys.argv[1:] not in (["threads"], ["length"], ["handover"]): sys.exit("Choose one: threads, length or handover")
sys.exit(run(pathlib.Path(__file__).with_name("crowd.c"), sys.argv[1]))
