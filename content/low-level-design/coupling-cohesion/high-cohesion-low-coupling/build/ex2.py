# Exercise 2: every commit also touches the list of changes. Is CHANGES.md coupled to everything?
import history
from step2 import report

commits = [set(files) | {"CHANGES.md"} for _, files in history.plan()]
strong, single, pair = report(commits, max_files=30)
print("degree  lift  files")
for d, n, a, b in strong:
    lift = n * len(commits) / (single[a] * single[b])        # together, against what chance alone would give
    print(f"{d:4.0f} %  {lift:4.1f}  {a} + {b}")
