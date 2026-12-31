"""Old value, new value, name: what `git push` says to the server. Run: python3 refs.py"""
import os, re, subprocess, tempfile

folder = tempfile.TemporaryDirectory()
env = {"PATH": os.environ["PATH"], "HOME": folder.name, "GIT_CONFIG_GLOBAL": "/dev/null", "GIT_CONFIG_NOSYSTEM": "1", "LC_ALL": "C",
       "GIT_AUTHOR_NAME": "Ada", "GIT_AUTHOR_EMAIL": "ada@example.com", "GIT_COMMITTER_NAME": "Ada", "GIT_COMMITTER_EMAIL": "ada@example.com",
       "GIT_AUTHOR_DATE": "2026-01-02T12:00:00Z", "GIT_COMMITTER_DATE": "2026-01-02T12:00:00Z"}

def git(where, *words, trace=False):
    r = subprocess.run(["git", "-C", os.path.join(folder.name, where), *words], capture_output=True, text=True,
                       env={**env, **({"GIT_TRACE_PACKET": "1"} if trace else {})})
    return r.returncode, r.stdout.strip(), r.stderr
def commit(where, text):
    assert git(where, "commit", "-q", "--allow-empty", "-m", text)[0] == 0
    return git(where, "rev-parse", "HEAD")[1]
def show(title, answer):
    code, out, err = answer
    print(f"{title}: exit code {code}")
    for line in err.splitlines():
        if "packet:" in line and re.search(r"push> [0-9a-f]{40} ", line): print("   sent:", re.sub(r".*push> (\S+ \S+ \S+?)(\\0.*)?$", r"\1", line))
        elif re.search(r"rejected|but expected|^fatal: update_ref", line): print("  ", line.replace(folder.name, "").strip())

assert git(".", "init", "-q", "--bare", "-b", "main", "server")[0] == 0
for who in "baran", "jovan": assert git(".", "clone", "-q", "server", who)[0] == 0
git("baran", "checkout", "-q", "-b", "main"); seventy = commit("baran", "70"); git("baran", "push", "-q", "origin", "main")
git("jovan", "pull", "-q", "origin", "main"); git("jovan", "checkout", "-q", "-B", "main", "origin/main")
ninety, seventy_five = commit("jovan", "90"), commit("baran", "75")
print("70 is", seventy[:7], " 90 is", ninety[:7], " 75 is", seventy_five[:7])

show("1. Jovan pushes 90", git("jovan", "push", "origin", "main", trace=True))
show("2. Baran pushes 75", git("baran", "push", "origin", "main", trace=True))
show("3. on the server: update-ref with an old value", git("server", "update-ref", "refs/heads/main", seventy_five, seventy))
show("4. Baran pushes 75 with --force-with-lease", git("baran", "push", "--force-with-lease", "origin", "main", trace=True))
assert git("server", "rev-parse", "main")[1] == ninety
show("5. Baran pushes 75 with --force", git("baran", "push", "--force", "origin", "main", trace=True))
assert git("server", "rev-parse", "main")[1] == seventy_five
print("the branch on the server is now", git("server", "rev-parse", "main")[1][:7])
