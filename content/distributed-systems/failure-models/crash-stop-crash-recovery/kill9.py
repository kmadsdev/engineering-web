# What kill -9 destroys: 1,000 records of 100 bytes, written in two ways, never flushed to disk.
# Run: python3 kill9.py          The child kills itself after the last record.
import os, signal, tempfile

RECORD = b"vote term=8 for=S2".ljust(99) + b"\n"

def child(path, buffered):
    if buffered:                           # the program collects 8 KiB before it calls write()
        f = open(path, "wb", buffering=8192)
        for _ in range(1000):
            f.write(RECORD)
    else:                                  # one write() per record: copied into the page cache
        fd = os.open(path, os.O_WRONLY | os.O_CREAT)
        for _ in range(1000):
            os.write(fd, RECORD)
    os.kill(os.getpid(), signal.SIGKILL)   # no exit handler, no flush, no fsync

for name, buffered in (("write() per record", False), ("8 KiB buffer in the program", True)):
    path = os.path.join(tempfile.mkdtemp(), "wal")
    pid = os.fork()
    if pid == 0:
        child(path, buffered)
    _, status = os.waitpid(pid, 0)
    size = os.path.getsize(path)
    print(f"{name:28} signal {os.WTERMSIG(status)}, file {size:7,} bytes, "
          f"whole records {size // 100:5,}, lost {1000 - size // 100}")
