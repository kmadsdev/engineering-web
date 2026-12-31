"""What one more layer costs. Run in the lab: speed.py python | java"""
import os
import platform
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
os.environ["PATH"] = "/opt/homebrew/opt/openjdk/bin" + os.pathsep + os.environ["PATH"]     # where Homebrew puts Java
DEPTHS = (0, 1, 2, 3, 5, 10)


def page(ticket, path):
    return path


def plain(inner):
    def layer(ticket, path):
        return inner(ticket, path)
    return layer


def general(inner):
    def layer(*args, **options):
        return inner(*args, **options)
    return layer


class Layer:
    def __init__(self, inner):
        self.inner = inner

    def __call__(self, ticket, path):
        return self.inner(ticket, path)


def once(call, times=20_000):
    turns = range(times)
    start = time.perf_counter_ns()
    for _ in turns:
        call("gaspar", "/today")
    return (time.perf_counter_ns() - start) / times


def python():
    kinds = {"(ticket, path)": plain, "(*args, **options)": general, "object": Layer}
    best = {}
    calls = {}
    for kind, wrap in kinds.items():
        for depth in DEPTHS:
            call = page
            for _ in range(depth):
                call = wrap(call)
            calls[kind, depth] = call
    for _ in range(60):                        # the rows take turns, the smallest of each counts
        for key, call in calls.items():
            best[key] = min(best.get(key, 1e9), once(call))
    print(f"Python {platform.python_version()}, ns per call, by the number of layers")
    print(" " * 20 + "".join(f"{depth:7}" for depth in DEPTHS) + "   per layer")
    for kind in kinds:
        row = [best[kind, depth] for depth in DEPTHS]
        print(f"{kind:20}" + "".join(f"{ns:7.1f}" for ns in row) + f"{(row[-1] - row[0]) / DEPTHS[-1]:9.1f}")


def java():
    modes = (("the compiler may join calls", "alone", []),
             ("the same layers in four orders", "mixed", []),
             ("joining switched off", "alone", ["-XX:-Inline"]))
    best = {}
    for _ in range(3):
        for title, mode, options in modes:
            for depth in (0, 5):
                if mode == "mixed" and depth != 5:
                    continue
                line = subprocess.run(["java", "-Xshare:auto", "-XX:-TieredCompilation"] + options + ["-cp", CLASSES, "Speed", mode, str(depth)],
                                      capture_output=True, text=True, check=True, timeout=30).stdout
                best[title, depth] = min(best.get((title, depth), 1e9), float(line))
    print("ns per call, by the number of layers")
    print(" " * 32 + "".join(f"{depth:7}" for depth in (0, 5)))
    for title, _, _ in modes:
        print(f"{title:32}" + "".join(f"{best[title, depth]:7.2f}" if (title, depth) in best else "      -" for depth in (0, 5)))


if __name__ == "__main__":
    if sys.argv[1:] == ["python"]:
        python()
    elif sys.argv[1:] == ["java"]:
        import tempfile
        with tempfile.TemporaryDirectory() as CLASSES:
            subprocess.run(["javac", "-d", CLASSES, os.path.join(HERE, "Speed.java")], check=True, timeout=60)
            java()
    else:
        sys.exit("Run: speed.py python | java")
