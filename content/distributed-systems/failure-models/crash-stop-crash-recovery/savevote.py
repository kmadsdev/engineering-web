# Ilse's rule on a real file: write, flush, and only then say yes. Run: python3 savevote.py
import fcntl, os, tempfile

def flush(fd):
    if hasattr(fcntl, "F_FULLFSYNC"):          # macOS: fsync alone stops at the drive's own cache
        fcntl.fcntl(fd, fcntl.F_FULLFSYNC)
    else:
        os.fsync(fd)

def open_log(path):                            # at every start, before the first vote
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_APPEND)
    folder = os.open(os.path.dirname(path), os.O_RDONLY)
    flush(folder)                              # the file's name stands in the folder, so flush that too
    os.close(folder)
    return fd

def vote(fd, record, say):
    if os.write(fd, record) != len(record):    # in the page cache, if all of it fitted
        raise OSError("half a record: stop, and answer nothing")
    flush(fd)                                  # on the disk, or an exception
    say("yes")                                 # only now

with tempfile.TemporaryDirectory() as folder:
    log = open_log(os.path.join(folder, "votes.log"))
    vote(log, b"term=8 vote=S2\n", lambda word: print("S3 to S2:", word))
    os.close(log)
