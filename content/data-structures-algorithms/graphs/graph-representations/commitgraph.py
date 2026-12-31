"""Git's own graph file, written by Git and read here. Run: python3 commitgraph.py"""
import os, shutil, struct, subprocess, tempfile
GIT = shutil.which("git") or "/usr/bin/git"
with tempfile.TemporaryDirectory() as folder:
    env = {"PATH": os.environ.get("PATH", "/usr/bin:/bin"), "HOME": folder, "GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_NOSYSTEM": "1"}
    for who in ("AUTHOR", "COMMITTER"):
        env.update({f"GIT_{who}_NAME": "Ada", f"GIT_{who}_EMAIL": "ada@example.com", f"GIT_{who}_DATE": "1700000000 +0000"})
    def git(*words):
        return subprocess.run([GIT, "-C", folder, *words], env=env, input="", capture_output=True, text=True, check=True).stdout.strip()
    git("init", "-q", "-b", "main")
    tree, made = git("mktree"), {}
    def commit(name, *parents):                          # an empty commit with these parents
        made[name] = git("commit-tree", tree, "-m", name, *(w for p in parents for w in ("-p", made[p])))
    commit("A"); commit("B", "A"); commit("C", "A"); commit("D", "A")
    commit("E", "B", "C"); commit("F", "E", "C", "D")    # E has two parents, F has three
    git("update-ref", "refs/heads/main", made["F"])
    git("commit-graph", "write", "--reachable")
    with open(os.path.join(folder, ".git/objects/info/commit-graph"), "rb") as file:
        data = file.read()

chunks = {data[at:at + 4].decode("latin1"): struct.unpack(">Q", data[at + 4:at + 12])[0] for at in range(8, 8 + 12 * data[6], 12)}
n = struct.unpack_from(">256I", data, chunks["OIDF"])[255]
names = {bytes.fromhex(h): name for name, h in made.items()}
order = [names[data[chunks["OIDL"] + 20 * i:][:20]] for i in range(n)]
print(f"{len(data)} bytes, starts with {data[:8].hex(' ')} = {data[:4].decode()}, chunks {' '.join(chunks)}")
for i, name in enumerate(order):
    raw = data[chunks["CDAT"] + 36 * i + 20:][:8]        # behind the 20 bytes of the tree: two parents, 4 bytes each
    one, two = struct.unpack(">II", raw)
    parents = [p for p in (one, two) if p != 0x70000000 and not p >> 31]
    at = two & 0x7FFFFFFF
    while two >> 31:                                     # more than two: the rest is a row in the list EDGE
        edge, = struct.unpack_from(">I", data, chunks["EDGE"] + 4 * at)
        parents.append(edge & 0x7FFFFFFF)
        at += 1
        if edge >> 31:                                   # the last one has its top bit set
            break
    print(f"  {i}  {name}  {raw[:4].hex(' ')}  {raw[4:].hex(' ')}   parents: {', '.join(f'{p} ({order[p]})' for p in parents) or 'none'}")
print("EDGE", data[chunks["EDGE"]:][:8].hex(" "))
