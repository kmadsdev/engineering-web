# A Java program that hangs, looked at from outside: health check, processor time, jcmd. Run: python3 dump.py
import atexit, os, re, signal, subprocess, sys, time, urllib.error, urllib.request
from java import find_java

here, (java, version) = os.path.dirname(os.path.abspath(__file__)), find_java()
signal.signal(signal.SIGTERM, lambda *_: sys.exit(1))

def start(*names):
    p = subprocess.Popen([java, os.path.join(here, "Dump.java"), *names], stdout=subprocess.PIPE, universal_newlines=True)
    atexit.register(p.kill)
    return p, int(p.stdout.readline())

def ask(port, path):
    try:
        with urllib.request.urlopen(f"http://127.0.0.1:{port}{path}", timeout=5) as r: return f"{r.status} {r.read().decode()}"
    except urllib.error.HTTPError as e: return e.read().decode()

def report(p):
    """Everything that jcmd prints from 'Found one' on, once all three workers wait."""
    for _ in range(100):
        text = subprocess.run([os.path.join(os.path.dirname(os.path.realpath(java)), "jcmd"), str(p.pid), "Thread.print"], stdout=subprocess.PIPE, universal_newlines=True, timeout=20).stdout
        if all(re.search(rf'^"{name}".*waiting for monitor entry', text, re.M) for name in ("Yusra", "Stellan", "Wren")):
            return text[text.index("\nFound one"):].strip().splitlines()
        time.sleep(0.05)
    sys.exit("the three workers never came to a stop")

p, port = start("Yusra", "Stellan", "Wren")
print("GET /health ", ask(port, "/health"))
print("GET /work   ", ask(port, "/work"))
print("processor time in 2 s:", p.stdout.readline().strip(), "ms")
names, short = iter(("monitor of 42", "account 42", "monitor of 17", "account 17")), {}
for line in report(p):
    if re.search(r"java\.base|Lambda", line): continue
    for address in re.findall(r"0x[0-9a-f]{16}", line):         # new in each run: they get names in the order in which they come
        if address not in short: short[address] = f"0x[{next(names)}]"
        line = line.replace(address, short[address])
    print(line.replace("\t", "    "))
q, _ = start("Wren", "Yusra", "Stellan")
print("Wren started first:", ", ".join(re.findall(r'^"(\w+)":$', "\n".join(report(q)), re.M)))
