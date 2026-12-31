# A binder of forty pages in Git: what does a change of one page add? Run: python3 git40.py
import os, subprocess, tempfile

with tempfile.TemporaryDirectory() as home:
    env = {"PATH": os.environ["PATH"], "HOME": home, "GIT_CONFIG_NOSYSTEM": "1", "GIT_CONFIG_GLOBAL": os.devnull,
           "GIT_AUTHOR_NAME": "Freya", "GIT_AUTHOR_EMAIL": "freya@example.com", "GIT_AUTHOR_DATE": "2026-01-01T15:00:00Z",
           "GIT_COMMITTER_NAME": "Freya", "GIT_COMMITTER_EMAIL": "freya@example.com", "GIT_COMMITTER_DATE": "2026-01-01T15:00:00Z"}
    git = lambda *a: subprocess.run(["git", *a], cwd=home, env=env, check=True, capture_output=True, text=True).stdout
    objects = lambda: {line.split()[0]: line for line in git("cat-file", "--batch-all-objects", "--batch-check").splitlines()}

    def write(page, text):
        with open(os.path.join(home, f"page-{page:02}.txt"), "w") as f: f.write(text)

    git("init", "-q", "--object-format=sha1", ".")
    for page in range(1, 41): write(page, f"recipe {page}\n")
    git("add", "."); git("commit", "-q", "-m", "number 3")
    first, tree3 = objects(), git("cat-file", "-p", "HEAD^{tree}").splitlines()
    write(17, "birthday cake: 400 g flour, 200 g sugar, 6 eggs\n")
    git("add", "."); git("commit", "-q", "-m", "number 4")
    second, tree4 = objects(), git("cat-file", "-p", "HEAD^{tree}").splitlines()

    print(f"objects after number 3: {len(first)}, after number 4: {len(second)}")
    for name in sorted(set(second) - set(first), key=lambda n: second[n].split()[1]):
        kind, size = second[name].split()[1:]
        print(f"  new: {kind:6} {name[:10]}  {size} bytes")
    print(f"lines of the list of contents that stayed: {len(set(tree3) & set(tree4))} of {len(tree4)}")
    for line in tree3[15:17] + tree4[15:17]: print("  " + line.replace("\t", "  "))
