# Step 2: read the commits of a real git history, and report the strong pairs.
# Run: python3 step2.py            a history made for the test
#      python3 step2.py FOLDER     your own repository (it's only read)
import re, subprocess, sys
import history
from step1 import count, degree

def read(folder):                                # one set of file names per commit
    out = subprocess.run(["git", "-C", folder, "-c", "log.showSignature=false", "log", "--no-merges", "--no-renames",
                          "--name-only", "-z", "--format=%x01%H"], check=True, capture_output=True).stdout
    commits = []
    for part in out.decode("utf-8", "surrogateescape").split("\0"):
        head = re.match(r"\n?\x01[0-9a-f]{40,64}(\n|$)", part)      # a commit's name begins a new set
        if head:
            commits.append(set())
            part = part[head.end():]
        if part.strip("\n"):
            commits[-1].add(part.lstrip("\n"))
    return [c for c in commits if c]

def report(commits, min_shared=5, min_degree=30, max_files=None):
    commits = [c for c in commits if max_files is None or len(c) <= max_files]
    single, pair = count(commits)
    strong = [(degree(single, pair, a, b), n, a, b) for (a, b), n in pair.items() if n >= min_shared]
    return sorted((s for s in strong if s[0] >= min_degree), key=lambda s: (-s[0], s[2:])), single, pair

def show(strong, single, top=10):
    print("degree  together  alone     files")
    for d, n, a, b in strong[:top]:
        print(f"{d:4.0f} %  {n:8}  {single[a] - n:3} {single[b] - n:3}   {ascii(a)[1:-1]} + {ascii(b)[1:-1]}")

if __name__ == "__main__":
    folder = sys.argv[1] if len(sys.argv) > 1 else history.make()
    try:
        commits = read(folder)
    except subprocess.CalledProcessError as problem:
        sys.exit("git says: " + problem.stderr.decode(errors="replace").strip())
    strong, single, pair = report(commits, max_files=30)
    print(f"{len(commits)} commits, {len(single)} files, {len(pair)} pairs seen at least once")
    show(strong, single)
    if len(sys.argv) == 1:
        assert {(a, b): (n, single[a] - n, single[b] - n) for _, n, a, b in strong} == history.PLANTED
        print("exactly the three planted pairs, with the planted counts")
