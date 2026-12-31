"""A real process is killed at random moments. How many events are done and not yet ticked, for five sizes of a row?
Run: python3 kills.py. Work 0.1 ms and commit 5 ms are set values, kept by a busy loop. The kill is a real SIGKILL."""
import os, random, signal, struct, subprocess, sys, tempfile, time
WORK, COMMIT, SIZES = 0.0001, 0.005, {1: 40, 10: 40, 100: 40, 500: 40, 10000: 20}      # records per commit: number of kills

def spin(seconds):
    end = time.perf_counter() + seconds
    while time.perf_counter() < end:
        pass

def member(path, size):
    fd, done = os.open(path, os.O_RDWR), 0
    while True:
        for _ in range(size):
            spin(WORK)
            done += 1
            os.pwrite(fd, struct.pack("<Q", done), 0)            # the effect
        spin(COMMIT)
        os.pwrite(fd, struct.pack("<Q", done), 8)                # the tick

def expected(n):
    """During the work 0 to n - 1 events are open, during the commit all n."""
    return (n * WORK * (n - 1) / 2 + COMMIT * n) / (n * WORK + COMMIT)

def one_kill(size, rng):
    with tempfile.NamedTemporaryFile() as f:
        f.write(bytes(16)); f.flush()
        child = subprocess.Popen([sys.executable, __file__, "member", f.name, str(size)])
        try:
            while struct.unpack("<QQ", os.pread(f.fileno(), 16, 0))[0] == 0:
                time.sleep(0.0005)
            begin = time.perf_counter()
            time.sleep(0.03 + rng.random() * 2 * (size * WORK + COMMIT))                # anywhere within two rows
        finally:
            child.send_signal(signal.SIGKILL)
            child.wait()
        done, ticked = struct.unpack("<QQ", os.pread(f.fileno(), 16, 0))
        return done - ticked

if __name__ == "__main__":
    if sys.argv[1:2] == ["member"]:
        member(sys.argv[2], int(sys.argv[3]))
    rng = random.Random(83)
    print("records per commit   kills   done twice per kill: mean   most   by formula   records/s by formula")
    for n, kills in SIZES.items():
        open_ = [one_kill(n, rng) for _ in range(kills)]
        assert max(open_) <= n
        print(f"{n:18,} {kills:7} {sum(open_) / kills:27,.1f} {max(open_):6,} {expected(n):12,.1f} {n / (n * WORK + COMMIT):22,.0f}")
