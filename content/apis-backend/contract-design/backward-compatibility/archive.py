# The same files, packed with two settings of gzip. Run: python3 archive.py     (needs git and gzip)
import gzip, hashlib, os, subprocess, tempfile
env = dict(os.environ, GIT_CONFIG_GLOBAL="/dev/null", GIT_CONFIG_NOSYSTEM="1", GIT_AUTHOR_NAME="Ada", GIT_AUTHOR_EMAIL="ada@example.com",
           GIT_COMMITTER_NAME="Ada", GIT_COMMITTER_EMAIL="ada@example.com",
           GIT_AUTHOR_DATE="2023-01-30T12:00:00Z", GIT_COMMITTER_DATE="2023-01-30T12:00:00Z")
with tempfile.TemporaryDirectory() as d:
    git = lambda *a: subprocess.run(["git", "-C", d, *a], env=env, capture_output=True, check=True).stdout
    git("init", "-q", "-b", "main")
    for n in range(40):
        with open(os.path.join(d, f"part{n:02}.txt"), "w") as f: f.writelines(f"line {i} of part {n}, total {i * n}\n" for i in range(400))
    git("add", "."); git("commit", "-qm", "first")
    packed = {"gzip, level 6 (its default)": git("-c", "tar.tar.gz.command=gzip -cn", "archive", "--format=tar.gz", "HEAD"),
              "gzip, level 9": git("-c", "tar.tar.gz.command=gzip -cn9", "archive", "--format=tar.gz", "HEAD")}
sha = lambda b: hashlib.sha256(b).hexdigest()[:16]
for name, b in packed.items():
    print(f"{name:30}{len(b):7,} bytes   file {sha(b)}   unpacked {sha(gzip.decompress(b))}")
a, b = packed.values()
assert gzip.decompress(a) == gzip.decompress(b) and a != b
