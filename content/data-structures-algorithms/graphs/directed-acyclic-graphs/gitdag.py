"""A recipe book in Git, with two parents and two merge bases. Run: python3 gitdag.py [commit|bases|levels]"""
import hashlib
import os
import pathlib
import struct
import subprocess
import sys
import tempfile

minute = 0

def git(*words, who="Apolline", raw=False, fine=(0,)):
    env = {"PATH": os.environ["PATH"], "HOME": folder, "GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_NOSYSTEM": "1", "LC_ALL": "C"}
    for role in ("AUTHOR", "COMMITTER"):
        env.update({f"GIT_{role}_NAME": who, f"GIT_{role}_EMAIL": who.lower() + "@example.com",
                    f"GIT_{role}_DATE": f"{1798700400 + 60 * minute} +0100"})
    p = subprocess.run(("git", "-C", folder) + words, env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=20)
    if p.returncode not in fine:
        sys.exit(f"git {' '.join(words)}: {p.stderr.decode()}")
    return p.stdout if raw else p.stdout.decode().rstrip()

def commit(text, name, who, *parents):
    """Writes a commit straight into the store: a folder with one file, and the parents given."""
    global minute
    minute += 1
    pathlib.Path(folder, name).write_text(text + "\n")
    git("add", name)
    parts = [x for p in parents for x in ("-p", p)]
    return git("commit-tree", git("write-tree"), *parts, "-m", text, who=who)

with tempfile.TemporaryDirectory() as folder:
    git("init", "-q", "--object-format=sha1", "-b", "main")
    base = commit("Pancakes for eight", "pancakes.txt", "Apolline")
    left = commit("More milk", "milk.txt", "Apolline", base)
    right = commit("Cocoa with cinnamon", "cocoa.txt", "Dragan", base)
    merge = commit("Merge Dragan's cocoa", "both.txt", "Apolline", left, right)
    other = commit("Merge Apolline's milk", "both.txt", "Dragan", right, left)
    names = {base: "base", left: "left", right: "right", merge: "merge", other: "other"}
    what = sys.argv[1] if len(sys.argv) > 1 else "commit"
    if what == "commit":
        print("$ git cat-file -p merge")
        print(git("cat-file", "-p", merge))
        body = git("cat-file", "commit", merge, raw=True)
        whole = b"commit %d\0" % len(body) + body
        assert hashlib.sha1(whole).hexdigest() == merge
        print(f"\nstored: 'commit {len(body)}', a zero byte, and these {len(body)} bytes")
        print("SHA-1 of all that:", merge)
    elif what == "bases":
        print("merge-base left right: ", names[git("merge-base", "--all", left, right)])
        print("merge-base merge other:", " and ".join(sorted(names[h] for h in git("merge-base", "--all", merge, other).split())))
    elif what == "levels":
        git("update-ref", "refs/heads/main", merge)
        git("update-ref", "refs/heads/dragan", other)
        git("commit-graph", "write", "--reachable")
        data = pathlib.Path(folder, ".git/objects/info/commit-graph").read_bytes()
        chunks = {data[8 + 12 * i:12 + 12 * i]: struct.unpack(">Q", data[12 + 12 * i:20 + 12 * i])[0] for i in range(data[6])}
        for i in range(len(names)):
            at = chunks[b"OIDL"] + 20 * i
            row = data[chunks[b"CDAT"] + 36 * i:][:36]
            word = row[28:32].hex(" ")
            print(f"{names[data[at:at + 20].hex()]:6} bytes 28 to 31: {word}   level {int(word.replace(' ', ''), 16) >> 2}")
    else:
        sys.exit("python3 gitdag.py commit, bases or levels")
