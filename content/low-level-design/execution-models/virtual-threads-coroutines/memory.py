# What does one waiting task cost? The memory of a whole process before and after n tasks more.
# Run: python3 memory.py, python3 memory.py depth, memory.py interpreted, or python3 memory.py million
import ctypes
import gc
import os
import shutil
import subprocess
import sys
import tempfile
import threading

HERE = os.path.dirname(os.path.abspath(__file__))


def footprint(pid):
    """What macOS counts as the memory of a process (ri_phys_footprint)."""
    info = (ctypes.c_uint64 * 64)()
    if ctypes.CDLL(None).proc_pid_rusage(pid, 4, ctypes.byref(info)):
        sys.exit("no answer about process %d" % pid)
    return info[9]


def python_child(kind, n):
    import asyncio
    kept = []

    def report():
        gc.collect()
        print("ready 0", flush=True)
        sys.stdin.read(1)

    if kind == "generator":
        def handler(page):
            yield
            kept.append(page)
        for count in (500, n):
            for i in range(count):
                g = handler(i)
                next(g)
                kept.append(g)
            report()
    elif kind == "thread":
        signal = threading.Event()
        for count in (500, n):
            for i in range(count):
                threading.Thread(target=signal.wait, daemon=True).start()
            report()
    else:
        async def main():
            signal = asyncio.Event()

            async def handler(page):
                await signal.wait()
                return page
            for count in (500, n):
                for i in range(count):
                    kept.append(asyncio.create_task(handler(i)))
                await asyncio.sleep(0)
                await asyncio.sleep(0)
                report()
            os._exit(0)
        asyncio.run(main())
    os._exit(0)


def measure(command, n):
    """Bytes per task: the whole process, and what the program itself says about its heap."""
    p = subprocess.Popen(command, stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
    seen = []
    try:
        for _ in range(2):
            line = p.stdout.readline().split()
            if len(line) != 2 or line[0] != "ready":
                sys.exit("%s ended early" % command[0])
            seen.append((footprint(p.pid), int(line[1])))
            p.stdin.write("x")
            p.stdin.flush()
        p.wait(20)
    finally:
        if p.poll() is None:
            p.kill()
    return (seen[1][0] - seen[0][0]) / n, (seen[1][1] - seen[0][1]) / n


def main():
    import java
    classes = java.compile_("Memory")
    python = shutil.which("python3.15") or sys.executable
    folder = tempfile.TemporaryDirectory()
    cpp = os.path.join(folder.name, "memory")
    cc = ["xcrun", "--sdk", "macosx", "c++"] if sys.platform == "darwin" else ["c++"]
    subprocess.run(cc + ["-std=c++20", "-O2", "-o", cpp, os.path.join(HERE, "memory.cpp")], check=True)
    jvm = [java.find(), "-Xms64m", "-Xmx12g", "--add-opens", "java.base/java.util.concurrent=ALL-UNNAMED", "-cp", classes, "Memory"]
    kinds = {
        "Java platform thread": lambda n: jvm + ["platform", str(n), "1"],
        "Python thread": lambda n: [python, __file__, "child", "thread", str(n)],
        "Java virtual thread": lambda n: jvm + ["virtual", str(n), "1"],
        "Python asyncio task": lambda n: [python, __file__, "child", "task", str(n)],
        "Python generator": lambda n: [python, __file__, "child", "generator", str(n)],
        "Node async function": lambda n: ["node", "--expose-gc", os.path.join(HERE, "memory.js"), str(n)],
        "C++ coroutine": lambda n: [cpp, str(n)],
    }
    if "interpreted" in sys.argv:                       # the control run: does the compiler make the boxes small?
        for name, more in (("as usual", []), ("never compiled (-Xint)", ["-Xint"])):
            heap = [measure(jvm[:1] + more + jvm[1:] + ["virtual", str(n), "1"], n)[1] for n in (10000, 100000)]
            print("%-24s heap per virtual thread: %6s bytes with 10,000, %6s with 100,000" % (name, *(format(round(h), ",") for h in heap)))
        return
    if "depth" in sys.argv:
        print("%10s %22s %22s" % ("depth", "virtual thread, bytes", "platform thread, bytes"))
        for depth in (1, 10, 50, 100, 200, 400):
            v = measure(jvm + ["virtual", "10000", str(depth)], 10000)
            p = measure(jvm + ["platform", "2000", str(depth)], 2000)
            print("%10d %22s %22s" % (depth, format(round(v[1]), ","), format(round(p[0]), ",")))
        return
    sizes = (1000000,) if "million" in sys.argv else (10000, 100000)
    print("%-22s" % "bytes per waiting task" + "".join("%26s" % format(n, ",") for n in sizes))
    for name, command in kinds.items():
        row = "%-22s" % name
        for n in sizes:
            if "thread" in name and "virtual" not in name:
                if n > 10000:
                    row += "%26s" % "not possible"
                    continue
                n = 4000
            process, heap = measure(command(n), n)
            row += "%26s" % (format(round(process), ",") + (" (heap %s)" % format(round(heap), ",") if heap else ""))
        print(row)


if __name__ == "__main__":
    if sys.argv[1:2] == ["child"]:
        python_child(sys.argv[2], int(sys.argv[3]))
    main()
