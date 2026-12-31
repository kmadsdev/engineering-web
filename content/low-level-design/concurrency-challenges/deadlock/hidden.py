# Five deadlocks in Java, and what Java's own detector says after 2 s. Run: python3 hidden.py
import os, subprocess
from java import find_java

here, (java, version) = os.path.dirname(os.path.abspath(__file__)), find_java()
print(f"Java {version:<33} threads that hang   the detector finds   state")
for word, name in (("crossed", "two locks, two platform threads"), ("virtual", "the same with virtual threads"), ("classes", "two classes that need each other"),
                   ("upgrade", "read lock, then write lock"), ("pool", "a pool of 2 that waits for itself")):
    out = subprocess.run([java, os.path.join(here, "Hidden.java"), word], stdout=subprocess.PIPE, universal_newlines=True, timeout=30, check=True).stdout.split()
    print(f"{name:38} {out[0]:>19}   {'both' if out[1] == '2' else 'nothing':>18}   {out[2]}")
