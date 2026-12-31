"""int(text) and str(number) for long numbers, in the Python that runs this and in Apple's 3.9. Run: python3 ints.py"""
import os, subprocess, sys, time


def measure():
    if hasattr(sys, "set_int_max_str_digits"):
        sys.set_int_max_str_digits(0)       # take the limit away, only in this process
    for digits in [4300] + [50_000 * 2 ** k for k in range(4)]:
        text = "7" * digits
        number, hexa = int(text), "7" * digits
        cells = [9e9] * 3
        for _ in range(3):                  # the three jobs take turns
            for k, job in enumerate((lambda: int(text), lambda: str(number), lambda: int(hexa, 16))):
                start = time.perf_counter()
                job()
                cells[k] = min(cells[k], (time.perf_counter() - start) * 1e3)
        print(f"{digits:>8,} {cells[0]:>10.3f} {cells[1]:>10.3f} {cells[2]:>10.3f}", flush=True)


if sys.argv[1:] == ["child"]:
    measure()
else:
    for python in dict.fromkeys(["/usr/bin/python3", sys.executable]):
        if os.path.exists(python):
            version = subprocess.run([python, "-c", "import sys; print(sys.version.split()[0])"], capture_output=True, text=True).stdout.strip()
            print(f"Python {version}, ms, best of 3\n{'digits':>8} {'int(text)':>10} {'str(n)':>10} {'hex text':>10}", flush=True)
            subprocess.run([python, os.path.abspath(__file__), "child"], check=True)
