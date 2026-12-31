# Lets Git write a real Bloom filter and reads it byte by byte. Run: python3 git_filter.py [old]
import os
import subprocess
import sys
import tempfile


def murmur3(data, seed, signed=False):       # 32 bits; signed=True repeats the mistake of version 1
    def scramble(k):
        k = k * 0xcc9e2d51 & 0xffffffff
        return (k << 15 | k >> 17) * 0x1b873593 & 0xffffffff
    b = [x - 256 if signed and x > 127 else x for x in data]
    h, whole = seed, len(b) // 4 * 4
    for i in range(0, whole, 4):
        h ^= scramble((b[i] | b[i + 1] << 8 | b[i + 2] << 16 | b[i + 3] << 24) & 0xffffffff)
        h = ((h << 13 | h >> 19) * 5 + 0xe6546b64) & 0xffffffff
    if len(b) > whole:
        h ^= scramble(sum((x & 255) << 8 * i for i, x in enumerate(b[whole:])))
    h ^= len(b)
    for shift, factor in ((16, 0x85ebca6b), (13, 0xc2b2ae35)):
        h = (h ^ h >> shift) * factor & 0xffffffff
    return h ^ h >> 16


assert murmur3(b"Hello world!", 0) == 0x627b0c2c


def places(path, bits, signed=False):
    a, b = (murmur3(path.encode(), seed, signed) for seed in (0x293ae76f, 0x7e646e2c))
    return [(a + i * b & 0xffffffff) % bits for i in range(7)]


def git(*words):
    who = {f"GIT_{r}_{k}": v for r in ("AUTHOR", "COMMITTER")
           for k, v in (("NAME", "Ayla"), ("EMAIL", "ayla@example.com"), ("DATE", "2026-01-05T09:00:00Z"))}
    env = {"PATH": "/usr/bin:/bin:/usr/local/bin", "HOME": folder, "GIT_CONFIG_GLOBAL": os.devnull,
           "GIT_CONFIG_NOSYSTEM": "1", **who}
    return subprocess.run(["git", "-C", folder, *words], env=env, check=True, capture_output=True, text=True, timeout=30).stdout


def filter_of(files, version):
    os.makedirs(os.path.join(folder, "cellar"), exist_ok=True)
    git("init", "-q", "-b", "main")
    for name in files:
        with open(os.path.join(folder, "cellar", name), "w") as f:
            f.write("1 copy\n")
    git("add", ".")
    git("commit", "-q", "-m", "New records")
    git("-c", f"commitGraph.changedPathsVersion={version}", "commit-graph", "write", "--reachable", "--changed-paths")
    raw = open(os.path.join(folder, ".git/objects/info/commit-graph"), "rb").read()
    table = [(raw[8 + 12 * i:12 + 12 * i], int.from_bytes(raw[12 + 12 * i:20 + 12 * i], "big")) for i in range(raw[6] + 1)]
    start = dict(table)
    assert raw[:4] == b"CGPH" and b"BIDX" in start
    size = int.from_bytes(raw[start[b"BIDX"]:start[b"BIDX"] + 4], "big")     # one commit, one entry
    data = start[b"BDAT"]
    return raw[data:data + 12], raw[data + 12:data + 12 + size]


with tempfile.TemporaryDirectory() as folder:
    old = sys.argv[1:] == ["old"]
    if sys.argv[1:] and not old:
        sys.exit("usage: python3 git_filter.py [old]")
    print(git("--version").strip())
    if old:
        head, data = filter_of(["Zoë.txt", "Night Ferry.txt"], 1)
    else:
        head, data = filter_of(["Winter Moon.txt", "Salt Window.txt", "Golden Radio.txt"], 2)
    print("head  ", head.hex(" ", 4))
    print("filter", data.hex(" "))

    bits = {i for i in range(8 * len(data)) if data[i >> 3] >> (i & 7) & 1}
    entries = ["cellar"] + ["cellar/" + n for n in (("Zoë.txt", "Night Ferry.txt") if old else
                                                    ("Winter Moon.txt", "Salt Window.txt", "Golden Radio.txt"))]
    assert bits == {p for e in entries for p in places(e, 8 * len(data), signed=old)}   # not one bit more or less

    def answer(path, signed=False):
        p = places(path, 8 * len(data), signed)
        yes = all(data[x >> 3] >> (x & 7) & 1 for x in p)
        print(f"{path:23} {str(p):29} {'maybe' if yes else 'certainly not'}")

    if old:
        print("asked with the hash as Git's version 1 computes it here, where char is signed")
        answer("cellar/Zoë.txt", signed=True)
        print("asked with the hash as its authors define it")
        answer("cellar/Zoë.txt")
        answer("cellar/Night Ferry.txt")
    else:
        for path in ("cellar", "cellar/Winter Moon.txt", "cellar/Salt Window.txt", "cellar/Golden Radio.txt",
                     "cellar/Night Ferry.txt", "cellar/Blue Harbor.txt"):
            answer(path)
        print(f"{len(bits)} of {8 * len(data)} bits are set")
