# Break it: halfway through the history all files move into a folder named src. Run: python3 breakit.py
import history
from step2 import report, show

plan = [files for _, files in history.plan()]
moved = [{("src/" if number >= 75 else "") + f for f in files} for number, files in enumerate(plan)]
print("the names as they stand in the history")
strong, single, _ = report(moved, max_files=30)
show(strong, single)
print("the names without src/")
strong, single, _ = report([{f[4:] if f.startswith("src/") else f for f in files} for files in moved], max_files=30)
show(strong, single)
