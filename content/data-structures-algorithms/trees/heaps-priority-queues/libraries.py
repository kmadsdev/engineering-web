# The same questions to the heaps of Python, Java and C++. Run: python3 libraries.py [python|java|cpp]
# Needs Java 11 or later and a C++ compiler for the last two.
import heapq, os, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))

def python():
    heap = []
    for x in (30, 10, 40, 20):
        heapq.heappush(heap, x)
    print("the list itself:", heap)
    print("comes first:", heapq.heappop(heap))
    try:
        heapq.heappop([])
    except IndexError as error:
        print("pop when empty: IndexError:", error)
    jobs = [(5, {"job": "mail"})]
    try:
        heapq.heappush(jobs, (5, {"job": "print"}))
    except TypeError as error:
        print("same rank, no order: TypeError:", error)
    print("and it is in the list all the same:", len(jobs), "entries")
    nan = float("nan")
    broken = [3.0, 1.0, nan, 2.0, 0.5]
    heapq.heapify(broken)
    print("with a NaN:", [heapq.heappop(broken) for _ in range(5)])

def java():
    java = next((p for p in ("/opt/homebrew/opt/openjdk@26/bin/java", shutil.which("java")) if p and os.path.exists(p)), None)
    if not java:
        sys.exit("no Java found")
    print(subprocess.run([java, os.path.join(HERE, "Libraries.java")], capture_output=True, text=True, timeout=60, check=True).stdout, end="")

def cpp():
    env = dict(os.environ)
    if os.path.exists("/usr/bin/xcrun"):
        env["SDKROOT"] = subprocess.run(["xcrun", "--sdk", "macosx", "--show-sdk-path"], capture_output=True, text=True).stdout.strip()
    with tempfile.TemporaryDirectory() as box:
        program = os.path.join(box, "libraries")
        subprocess.run(["c++", "-std=c++17", "-O2", os.path.join(HERE, "libraries.cpp"), "-o", program], env=env, check=True)
        print(subprocess.run([program], capture_output=True, text=True, timeout=10, check=True).stdout, end="")

if __name__ == "__main__":
    known = {"python": python, "java": java, "cpp": cpp}
    if any(a not in known for a in sys.argv[1:]):
        sys.exit("usage: python3 libraries.py [python|java|cpp]")
    for name in sys.argv[1:] or known:
        known[name]()
