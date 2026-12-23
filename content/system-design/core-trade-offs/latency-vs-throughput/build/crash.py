# Break it: the program dies while a cabin fills. Run: python3 crash.py
import os, subprocess, sys, tempfile
CHILD = """
import os, signal, sys
early, file, batch = sys.argv[1] == "early", open(sys.argv[2], "a"), []
for number in range(1000):
    batch.append(number)
    if early: print("saved", number, flush=True)               # says yes at the door of the cabin
    if len(batch) == 60:
        file.write("".join(f"{n}\\n" for n in batch)); file.flush(); os.fsync(file.fileno())
        if not early: print("\\n".join(f"saved {n}" for n in batch), flush=True)      # says yes at the top
        batch = []
    if number == 199: os.kill(os.getpid(), signal.SIGKILL)     # 200 have come, and here the program dies
"""
for when in "early", "after the flush":
    with tempfile.TemporaryDirectory() as folder:
        path = os.path.join(folder, "log")
        child = subprocess.Popen([sys.executable, "-c", CHILD, when, path], stdout=subprocess.PIPE, text=True)
        promised = len(child.communicate()[0].splitlines())     # what it said until it died
        kept = len(open(path).readlines())
    print(f"confirms {when:16} promised {promised}, in the file {kept}, lost {max(0, promised - kept)}")
