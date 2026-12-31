# Answer 4: who waits for whom? Reads a thread dump of Java 26. Run: python3 who.py
import json
import os
import subprocess
import sys

here = os.path.dirname(os.path.abspath(__file__))
raw = subprocess.run([sys.executable, os.path.join(here, "thursday.py"), "dump", "raw"], capture_output=True, text=True, check=True).stdout
threads = {t["tid"]: t for c in json.loads(raw)["threadDump"]["threadContainers"] for t in c["threads"]}
waiting = {}
for t in threads.values():
    owner = t.get("parkBlocker", {}).get("owner")
    if owner:
        waiting.setdefault(owner, []).append(t)
for tid, line in waiting.items():
    owner = threads[tid]
    print("%s holds a lock that %d threads want, %d of them on a carrier." % (owner["name"], len(line), sum("carrier" in t for t in line)))
    print("%s is %s and has %s." % (owner["name"], owner["state"], "a carrier" if "carrier" in owner else "no carrier"))
