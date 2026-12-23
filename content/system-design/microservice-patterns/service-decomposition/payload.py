# What a commit holds: no list of files, only a tree. git log finds the names by comparing two trees.  Run: python3 payload.py
import os, subprocess, tempfile
from pathlib import Path

env = {**os.environ, "GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_SYSTEM": os.devnull}
for who in ("AUTHOR", "COMMITTER"):
    env |= {f"GIT_{who}_NAME": "Ada", f"GIT_{who}_EMAIL": "ada@example.com", f"GIT_{who}_DATE": "2022-05-03T10:00:00Z"}

with tempfile.TemporaryDirectory() as folder:
    def git(*args, show=False):
        out = subprocess.run(["git", "-C", folder, *args], env=env, capture_output=True, text=True, check=True).stdout
        if show:
            print("$ git " + " ".join(args) + "\n" + out.strip() + "\n")

    def write(**files):
        for name, text in files.items():
            path = Path(folder, name, "main.py")
            path.parent.mkdir(exist_ok=True)
            path.write_text(text)

    git("init", "-q", "-b", "main")
    write(checkout="total = 49\n", shipping="days = 2\n", search="words = 1\n")
    git("add", "."); git("commit", "-qm", "Shop opens")
    write(checkout="total = 49\ngift = True\n", shipping="days = 2\npaper = 'red'\n")
    git("add", "."); git("commit", "-qm", "Gift wrap")
    git("cat-file", "-p", "HEAD", show=True)
    git("ls-tree", "HEAD~1", show=True)
    git("ls-tree", "HEAD", show=True)
    git("log", "--no-merges", "--name-only", "--format=@%h %cs", show=True)
