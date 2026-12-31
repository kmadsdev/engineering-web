# The first wishes of a file, read in three ways, step by step. python3 read_trace.py, or python3 read_trace.py time
import io
import os
import pathlib
import sys
import tempfile
import time

WISHES = "418 birthday cake by six\n212 Crème brûlée, no nuts\n305 taxi at nine\n".encode()


def unix(path, note):
    fd = os.open(path, os.O_RDONLY)
    note("os.open", "a small number")
    while True:
        piece = os.read(fd, 16)
        note("os.read", piece)
        if not piece:
            break
    os.close(fd)
    note("os.close", None)


def nested(path, note):
    file = io.FileIO(path)
    note("FileIO", None)
    buffer = io.BufferedReader(file)
    note("BufferedReader", None)
    text = io.TextIOWrapper(buffer, encoding="utf-8")
    note("TextIOWrapper", None)
    for line in text:
        note("next line", line)
    text.close()
    note("close", None)


def one_call(path, note):
    note("read_text().splitlines()", pathlib.Path(path).read_text(encoding="utf-8").splitlines())


def main(timed):
    with tempfile.TemporaryDirectory() as folder:
        path = os.path.join(folder, "wishes.txt")
        with open(path, "wb") as file:
            file.write(WISHES)
        best = {}
        for _ in range(3000 if timed else 1):
            for way in unix, nested, one_call:
                steps, last = [], time.perf_counter_ns()

                def note(name, value):
                    nonlocal last
                    now = time.perf_counter_ns()
                    steps.append((name, value, now - last))
                    last = time.perf_counter_ns()
                way(path, note)
                old = best.get(way.__name__)
                best[way.__name__] = steps if old is None else [
                    (n, v, min(t, o[2])) for (n, v, t), o in zip(steps, old)]
        for way, steps in best.items():
            print(way)
            for name, value, ns in steps:
                print(f"  {name:<25}" + (f"{ns / 1000:6.1f} us" if timed else "" if value is None else repr(value)))
            if timed:
                print(f"  {'together':<25}{sum(s[2] for s in steps) / 1000:6.1f} us")


if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["time"]):
        sys.exit("python3 read_trace.py, or python3 read_trace.py time")
    main(sys.argv[1:] == ["time"])
