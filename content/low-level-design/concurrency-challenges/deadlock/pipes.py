# A child that writes, and a parent that waits for its end before it reads. Run: python3 pipes.py
import subprocess, sys

CHILD = "import sys; sys.stdout.write('x' * int(sys.argv[1]))"

def talk(size, patient):
    with subprocess.Popen([sys.executable, "-c", CHILD, str(size)], stdout=subprocess.PIPE) as p:
        try:
            if patient: p.communicate(timeout=20)              # reads all the time
            else: p.wait(timeout=2)                            # wants to read when the child is done
            return "fine"
        except subprocess.TimeoutExpired:
            p.kill()
            return "hangs"

for size, patient in ((65_536, False), (65_537, False), (1 << 20, True)):
    print(f"{'reads at once' if patient else 'waits, then reads':18} {size:9,} bytes: {talk(size, patient)}")
