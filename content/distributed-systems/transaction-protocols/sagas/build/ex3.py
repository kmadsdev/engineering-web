# Exercise 3: a computer that dies again soon after every start.
import os
import sqlite3
import subprocess
import sys
import tempfile
import step3

for points in 2, 3, 4:
    with tempfile.TemporaryDirectory() as folder:
        for start in range(1, 31):
            run = subprocess.run([sys.executable, step3.__file__.replace("step3", "step4"), folder, "311", f"die={points}"],
                                 stdout=subprocess.PIPE, text=True)
            if run.returncode == 0:
                break
        db = sqlite3.connect(os.path.join(folder, "saga.db"))
        notes = db.execute("SELECT count(*) FROM log").fetchone()[0]
        db.close()
        print(f"dies at point {points}: {start} starts, {notes} notes, {run.stdout.strip() or 'still not finished'}")
