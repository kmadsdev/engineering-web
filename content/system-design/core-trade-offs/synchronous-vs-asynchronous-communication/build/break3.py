# Break it, 3: the whole shop is killed while Bruno is on his way. Then a new Bruno opens the same book.
import os, subprocess, sys, tempfile, threading

keep = tempfile.TemporaryDirectory()
os.environ["BOOK"] = keep.name
shop, seen = subprocess.Popen([sys.executable, "step3.py", "slow"], stdout=subprocess.PIPE, text=True), ""
while not ("slip" in seen and "off to" in seen):                   # Hanna has her slip, and Bruno has left
    line = shop.stdout.readline()
    seen += line
    print("old shop", line, end="")
shop.kill(); shop.wait()
print("killed")

from step3 import *                                                # opens the book in the same folder
print("in the book:", book().execute("SELECT * FROM orders").fetchall())
threading.Thread(target=run_errands, name="Bruno", daemon=True).start()
wait_until_done()
print("in the book:", book().execute("SELECT * FROM orders").fetchall())
