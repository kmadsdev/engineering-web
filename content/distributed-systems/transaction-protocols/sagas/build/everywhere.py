# Kills step4.py at every point, starts it again, and looks into the books of all four companies.
import os
import sqlite3
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))

def start(folder, *words):
    return subprocess.run([sys.executable, os.path.join(HERE, "step4.py"), folder, "311", *words],
                          capture_output=True, text=True, timeout=30)

def book(folder, name):
    db = sqlite3.connect(os.path.join(folder, name + ".db"))
    rows = db.execute("SELECT state FROM work").fetchall()
    db.close()
    return rows[0][0] if rows else None

def one(job):
    words, n = job
    with tempfile.TemporaryDirectory() as folder:
        first = start(folder, *words, f"die={n}")
        if first.returncode == 0:
            return None                     # the program has fewer than n points
        assert first.returncode == 9, first.stderr
        second = start(folder, *words)
        assert second.returncode == 0, second.stderr
        end = second.stdout.split()[-1]
        books = [book(folder, name) for name in ("hotel", "card", "flight", "email")]
        if end == "undone":                 # what was never booked may be missing
            assert "done" not in books, (words, n, books)
        else:
            assert books == ["done"] * 4, (words, n, books)
        return end

if __name__ == "__main__":
    with ThreadPoolExecutor(4) as pool:
        for words, title in ([], "flight free, go on"), (["no"], "flight full, go on"), (["back"], "flight free, turn around"):
            ends = [e for e in pool.map(one, [(words, n) for n in range(1, 25)]) if e]
            print(f"{title:26} killed at {len(ends)} points: {ends.count('finished'):2} finished, {ends.count('undone'):2} undone, none in between")
