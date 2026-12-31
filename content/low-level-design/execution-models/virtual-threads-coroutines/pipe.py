# Does a file read that doesn't return get an extra carrier? Starts Fifo.java. Run: python3 pipe.py
import os
import subprocess
import tempfile

import java

classes = java.compile_("Fifo")
with tempfile.TemporaryDirectory() as folder:
    pipe = os.path.join(folder, "pipe")
    os.mkfifo(pipe)
    for what in ("sleep", "read"):
        subprocess.run([java.find(), "-Djdk.virtualThreadScheduler.parallelism=2", "-cp", classes, "Fifo", pipe, what], timeout=15, check=True)
