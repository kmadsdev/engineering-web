# Counts forbidden results on the cores of this computer. Run: python3 litmus.py box | ladder | pause
import os, shutil, statistics, subprocess, sys, tempfile
here = os.path.dirname(os.path.abspath(__file__))
if sys.argv[1:] not in (["box"], ["ladder"], ["pause"]): sys.exit("say box, ladder or pause")
cc = ["xcrun", "--sdk", "macosx", "cc"] if sys.platform == "darwin" else [shutil.which("cc") or sys.exit("this needs a C compiler"), "-pthread"]
with tempfile.TemporaryDirectory() as home:
    subprocess.run(cc + ["-O2", "-o", home + "/litmus", here + "/litmus.c"], check=True)
    def share(*words, rounds):
        runs = []
        for _ in range(5):
            out = subprocess.run([home + "/litmus", *map(str, words[:2]), str(rounds), str(words[2])],
                                 capture_output=True, text=True, timeout=30, check=True).stdout
            runs.append(int(out))
        return sorted(runs)
    if sys.argv[1] == "pause":
        print("cycles between writing and looking, both miss each other (median of 5 x 200,000 rounds)")
        for chain in (0, 10, 20, 30, 40, 50, 60, 80, 100, 150, 200):
            print(f"{chain:4}  {statistics.median(share('s', 0, chain, rounds=200_000)) / 2000:8.3f} %")
    else:
        names = (("no words", "release only", "acquire only", "both"), ("no words", "release and acquire", "seq_cst", "seq_cst fence", "seq_cst write only"))
        which = sys.argv[1] == "ladder"
        rounds = 1_000_000 if which else 2_000_000
        print(f"{['flag up, box older', 'both boxes empty'][which]}: median (lowest to highest) of 5 runs of {rounds:,}")
        for mode, name in enumerate(names[which]):
            runs = share("ms"[which], mode, 0, rounds=rounds)
            print(f"{name:20}{runs[2]:9,} = {100 * runs[2] / rounds:7.4f} %   ({runs[0]:,} to {runs[-1]:,})")
