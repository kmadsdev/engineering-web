# The strongest pairs in the history of a real library, from the list in requests-history.txt.
# Run: python3 tenpairs.py          all files
#      python3 tenpairs.py own      only the library's own modules, old and new folder taken as one
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "build"))
from step2 import report, show

with open(os.path.join(HERE, "requests-history.txt"), encoding="utf-8") as f:
    lines = [line.rstrip("\n") for line in f if not line.startswith("# ")]
names = lines[1:1 + int(lines[0])]
commits = [{names[int(i)] for i in line.split()} for line in lines[1 + len(names):]]
own = sys.argv[1:] == ["own"]
large = sum(len(c) > 30 for c in commits)
commits = [c for c in commits if len(c) <= 30]           # first the whole commits, then the choice of files
if own:
    commits = [{f.replace("src/", "") for f in c} for c in commits]
    commits = [{f for f in c if f.startswith("requests/") and f.endswith(".py") and f.count("/") == 1} for c in commits]
strong, single, pair = report(commits, min_degree=0 if own else 30)
print(f"{len(commits) + large:,} commits, {large} of them with more than 30 files left out")
show(strong, single, 5 if own else 10)
if not own:
    copied = sum(a.startswith("requests/packages/") and b.startswith("requests/packages/") for _, _, a, b in strong[:10])
    print(f"{copied} of these ten pairs lie in requests/packages")
