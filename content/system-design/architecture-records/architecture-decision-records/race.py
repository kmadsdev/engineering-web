# Two branches take the same number, and Git sees no conflict. Run: python3 race.py      (needs git)
import os, pathlib, subprocess, sys, tempfile
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "build"))
from step1 import TITLES, new
from step3 import check

ENV = dict(os.environ, GIT_CONFIG_GLOBAL="/dev/null", GIT_CONFIG_NOSYSTEM="1", GIT_AUTHOR_NAME="Ada", GIT_COMMITTER_NAME="Ada",
           GIT_AUTHOR_EMAIL="ada@example.com", GIT_COMMITTER_EMAIL="ada@example.com")

with tempfile.TemporaryDirectory() as repo:
    adr = pathlib.Path(repo, "doc/adr"); adr.mkdir(parents=True)
    def git(*args):
        return subprocess.run(["git", *args], cwd=repo, env=ENV, capture_output=True, text=True, check=True).stdout.strip()
    def commit(title):
        page = new(adr, title, "2026-03-04"); git("add", "."); git("commit", "-qm", title); return page.name
    def state():
        return "; ".join(check(adr)) or "check is green"
    git("init", "-qb", "main")
    for title in TITLES: commit(title)
    git("branch", "signe"); git("branch", "rosa")
    for name, title in (("signe", "Mails wait in a queue"), ("rosa", "Refunds need two people")):
        git("switch", "-q", name)
        print(f"{name:6} writes {commit(title)}: {state()}")
    git("switch", "-q", "main")
    for name in ("signe", "rosa"):
        git("merge", "-q", "--no-edit", name)
        print(f"main after merging {name}: no conflict, {state()}")
    print(*git("ls-files", "doc/adr/0008*").splitlines(), sep="\n")
