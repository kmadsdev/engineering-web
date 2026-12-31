# Builds idle.c or memory.c in a folder of its own and runs it.
# Run: python3 measure.py idle, or python3 measure.py memory
import os, re, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
SDK = "/Library/Developer/CommandLineTools/SDKs/MacOSX26.5.sdk"      # on one Mac the newest one doesn't link
ENV = dict(os.environ, **({"SDKROOT": SDK} if os.path.isdir(SDK) else {}))

def main(what):
    with tempfile.TemporaryDirectory() as tmp:
        program = os.path.join(tmp, what)
        subprocess.run(["cc", "-O2", "-o", program, os.path.join(HERE, what + ".c")], check=True, timeout=60, env=ENV)
        run = lambda *a: subprocess.run([program, *a], capture_output=True, text=True, timeout=50, check=True).stdout
        if what == "idle":
            rows = [(10, 1), (500, 1), (1000, 1), (2000, 1), (4000, 1), (4000, 80)]; seen = {r: [] for r in rows}
            for _ in range(10):                          # the rows take turns, so a disturbance hits all of them
                for r in rows: seen[r].append([float(x) for x in run(*map(str, r)).split()])
            print(f"microseconds for one call, fastest of 50 rounds\n{'open':>5} {'ready':>6} {'select':>9} {'poll':>9} {'kqueue':>9}")
            for r in rows: print(f"{r[0]:5} {r[1]:6}", " ".join(f"{min(c):9.2f}" for c in zip(*seen[r])))
            return
        print("middle of 5 runs (lowest to highest)")
        print(f"{'design':8} {'open':>5} {'KiB in all':>11} {'bytes per connection':>27} {'one echo, us':>20}")
        for way in "threads", "loop":
            for n in 500, 1000, 2000, 4000:
                runs = [[float(x) for x in re.findall(r"([\d.]+) (?:KiB|bytes|us)", run(way, str(n)))] for _ in range(5)]
                kib, each, echo = (sorted(c) for c in zip(*runs))
                print(f"{way:8} {n:5} {kib[2]:11,.0f} {each[2]:9,.0f} ({each[0]:,.0f} to {each[4]:,.0f})"
                      f" {echo[2]:9.1f} ({echo[0]} to {echo[4]})")

if __name__ == "__main__":
    if sys.argv[1:] in (["idle"], ["memory"]): main(sys.argv[1])
    else: sys.exit("say what: idle or memory")
