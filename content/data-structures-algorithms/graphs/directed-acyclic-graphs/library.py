"""The same breakfast with Python's own graphlib. Run: python3 library.py"""
import sys
from graphlib import CycleError, TopologicalSorter      # Python 3.9 or later
sys.path.insert(0, "build")
from step1 import ARROWS, MINUTES, before

needs = before(MINUTES, ARROWS)                          # {"pancakes": ["batter"], ...}: each step with what comes FIRST
sorter = TopologicalSorter(needs)
sorter.prepare()                                         # looks for a cycle
while sorter.is_active():
    ready = sorter.get_ready()                           # everything that may start now
    print("may start now:", ", ".join(ready))
    sorter.done(*ready)                                  # a real program calls it when a step has ended

needs["pancakes"].append("table")
needs["dishes"].append("pancakes")
try:
    TopologicalSorter(needs).prepare()
except CycleError as error:
    print("CycleError:", error.args[0], error.args[1])
