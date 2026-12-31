# Makes a git history in a throwaway folder. Which files change together in it is known beforehand.
import atexit, os, random, shutil, subprocess, tempfile

PLANTED = {("giftcards/services.py", "payment/services.py"): (24, 6, 6),     # together, first alone, second alone
           ("checkout/mails.py", "checkout/pages.py"): (16, 12, 12),
           ("accounts/mails.py", "shared/dates.py"): (9, 5, 11)}
OTHERS = [f"other/file{i:02}.py" for i in range(1, 35)]
FILES = sorted(OTHERS + [f for pair in PLANTED for f in pair])             # 40 files

def plan(huge=0, seed=32):                       # a list of (message, files), always the same for one seed
    rng, commits = random.Random(seed), []
    pick = lambda n: sorted(OTHERS, key=lambda f: rng.random())[:n]
    for (a, b), (both, only_a, only_b) in PLANTED.items():
        for files, times in (([a, b], both), ([a], only_a), ([b], only_b)):
            commits += [("work", files + pick(1 if rng.random() < 0.3 else 0)) for _ in range(times)]
    commits += [("noise", pick(2 + int(rng.random() * 3))) for _ in range(49)]
    commits += [("new formatter for all files", FILES)] * huge
    return sorted(commits, key=lambda c: rng.random())

def git(folder, *args, **more):                  # no settings of this computer, and no GIT_... from outside
    env = {"PATH": os.environ["PATH"], "HOME": folder, "GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_NOSYSTEM": "1"}
    return subprocess.run(["git", "-C", folder, *args], env=env, check=True, capture_output=True, **more).stdout

def make(huge=0):                                # git reads all commits from one text, which is faster than 150 programs
    folder, text = tempfile.mkdtemp(), []
    atexit.register(shutil.rmtree, folder, ignore_errors=True)
    git(folder, "-c", "init.defaultBranch=main", "init", "-q", "--template=", "--object-format=sha1")
    for number, (message, files) in enumerate(plan(huge)):
        who = f"Dev <dev@example.com> {1767268800 + number * 86400} +0000"          # one a day, from 1 January 2026, 12:00
        text += ["commit refs/heads/main", f"author {who}", f"committer {who}", f"data {len(message)}", message]
        for name in files:
            line = f"changed by commit {number}\n"
            text += [f"M 100644 inline {name}", f"data {len(line)}", line]
    git(folder, "fast-import", "--quiet", input="\n".join(text + [""]).encode())
    return folder
