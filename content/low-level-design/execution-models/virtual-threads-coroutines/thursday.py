# Thursday in the reading room, in real Java. Run: python3 thursday.py, thursday.py free, or thursday.py dump
import json
import os
import subprocess
import sys
import tempfile

import java

classes = java.compile_("Thursday")
with tempfile.TemporaryDirectory() as folder:
    path = os.path.join(folder, "dump.json")
    out = subprocess.run([java.find(), "-Djdk.virtualThreadScheduler.parallelism=4", "-Djdk.virtualThreadScheduler.maxPoolSize=4",
                          "--enable-native-access=ALL-UNNAMED", "-cp", classes, "Thursday", "free" if "free" in sys.argv else "chained", path],
                         capture_output=True, text=True, timeout=30, check=True).stdout
    if "dump" not in sys.argv:
        print(out, end="")
        sys.exit()
    if "raw" in sys.argv:
        print(open(path).read())
        sys.exit()
    dump = json.load(open(path))["threadDump"]
threads = [t for c in dump["threadContainers"] for t in c["threads"]]
for t in threads:
    if t.get("virtual") and (t["name"] == "Emeka" or t["name"] in ("reader 1", "a new guest")):
        t["stack"] = [line for line in t["stack"] if "Thursday" in line or "VirtualThread.park" in line]
        del t["time"]
        print("{" + ",\n ".join("%s: %s" % (json.dumps(k), json.dumps(v)) for k, v in t.items()).replace('", "Thursday', '",\n           "Thursday') + "}")
