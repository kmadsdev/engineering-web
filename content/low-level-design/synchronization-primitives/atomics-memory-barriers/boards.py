# Counts what the wrong words do on the cores of this computer.   python3 boards.py last | board | alone
# (starts build/step3.c, build/step4.c and build/ex2.c)
import os, platform, shutil, subprocess, sys, tempfile
here = os.path.dirname(os.path.abspath(__file__))
if sys.argv[1:] not in (["last"], ["board"], ["alone"]): sys.exit("say last, board or alone")
mac, arm = sys.platform == "darwin", platform.machine() in ("arm64", "aarch64")
cc = ["xcrun", "--sdk", "macosx", "cc"] if mac else [shutil.which("cc") or sys.exit("this needs a C compiler"), "-pthread"]
OLD = ["-Xclang", "-target-feature", "-Xclang", "-lse"] if mac else ["-march=armv8-a", "-mno-outline-atomics"]
RUNS = 5
with tempfile.TemporaryDirectory() as home:
    def build(name, source, *flags):
        subprocess.run(cc + ["-O2", "-DCOUNT", *flags, "-o", f"{home}/{name}", f"{here}/build/{source}"], check=True)
        return name
    def run(name):
        return [int(n) for n in subprocess.run([f"{home}/{name}"], capture_output=True, text=True, check=True, timeout=30).stdout.split()]
    if sys.argv[1] == "last":
        words = {"release, then a fence": [], "acq_rel": ["-DWORD=acq_rel"], "release alone": ["-DWORD=release"], "acquire alone": ["-DWORD=acquire"], "relaxed": ["-DWORD=relaxed"]}
        rows = [(name, old) for old in ([False, True] if arm else [False]) for name in words]
        names = [build(f"p{i}", "step3.c", "-DROUNDS=300000", *words[name], *(OLD if old else [])) for i, (name, old) in enumerate(rows)]
        got = [[] for _ in rows]
        for _ in range(RUNS):
            for i, name in enumerate(names): got[i].append(run(name))
        print(f"{RUNS} runs of 300,000 rounds      old looks, sum (one run)      late writes, sum (one run)")
        for (name, old), runs in zip(rows, got):
            assert all(r[0] == 300000 for r in runs)                    # given away exactly once in every round
            cells = [f"{sum(r[k] for r in runs):6,}  {f'({min(r[k] for r in runs):,} to {max(r[k] for r in runs):,})':16}" for k in (1, 2)]
            print(f"{'two instructions' if old else 'one instruction':17} {name:22}  " + "     ".join(cells).rstrip())
    elif sys.argv[1] == "alone":
        print(f"old looks at the table in {RUNS} runs of 1,000,000 rounds (lowest to highest run)")
        for word in ("relaxed", "acquire"): build(word, "ex2.c", "-DLOOK=" + word)
        got = {"relaxed": [], "acquire": []}
        for _ in range(RUNS):
            for word in got: got[word].append(run(word)[0])
        for word, runs in got.items(): print(f"asked with {word:10}{min(runs):9,} to {max(runs):,}")
    else:
        rows = ("as in step4.c", "1 no second look", "2 no fence before it", "3 no fence behind odd", "4 even number relaxed")
        names = [build(f"m{i}", "step4.c", f"-DMISTAKE={i}") for i in range(5)]
        got = [[] for _ in rows]
        for _ in range(RUNS):
            for i, name in enumerate(names): got[i].append(run(name)[0])
        print(f"mixed copies in {RUNS} runs of 10 million: sum (lowest to highest run)")
        for row, runs in zip(rows, got): print(f"{row:24}{sum(runs):9,}     ({min(runs):,} to {max(runs):,})")
