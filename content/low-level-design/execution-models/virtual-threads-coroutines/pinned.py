# Who gives the carrier back while it waits? Starts Pinned.java. Run: python3 pinned.py, or python3 pinned.py events
import subprocess
import sys

import java

classes = java.compile_("Pinned")
subprocess.run([java.find(), "-Djdk.virtualThreadScheduler.parallelism=8", "--enable-native-access=ALL-UNNAMED",
                "-Dclasses=" + classes, "-cp", classes, "Pinned", "events" if "events" in sys.argv else "times"], timeout=30, check=True)
