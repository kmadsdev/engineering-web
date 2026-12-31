# The steps of `card -= 1`, and what two threads lose with it. Run: python3 switches.py
import dis, os, subprocess, sys, threading

def plain(n):
    global card
    for _ in range(n): card -= 1

def note(): pass

def with_a_call(n):
    global card
    for _ in range(n):
        seen = card
        note()
        card = seen - 1

def lost(work, n=1_000_000):
    global card
    card = 0
    crew = [threading.Thread(target=work, args=(n,)) for _ in "ab"]
    for t in crew: t.start()
    for t in crew: t.join()
    return 2 * n + card

if __name__ == "__main__":
    if sys.argv[1:] == ["here"]:
        print("Python", sys.version.split()[0])
        steps = [i.opname for i in dis.get_instructions(plain)]
        first = steps.index("STORE_FAST") + 1
        print("  card -= 1 is", ", ".join(steps[first:first + 4]))
        for work in (plain, with_a_call):
            print(f"  {work.__name__:12}", "loses some" if max(lost(work) for _ in range(5)) else "loses none in 5 x 2,000,000")
    else:
        found = [p for p in ("/usr/bin/python3", "/opt/homebrew/bin/python3") if os.path.exists(p)] or [sys.executable]
        for p in found: subprocess.run([p, os.path.abspath(__file__), "here"], check=True)
