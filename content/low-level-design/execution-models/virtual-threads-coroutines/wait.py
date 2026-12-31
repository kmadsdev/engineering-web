# One request goes from one carrier to another. Starts Wait.java. Run: python3 wait.py, or python3 wait.py box
import subprocess
import sys

import java

inside = [w for m in ("jdk.internal.misc", "jdk.internal.vm") for w in ("--add-exports", "java.base/%s=ALL-UNNAMED" % m)]
opened = [w for m in ("java.lang", "jdk.internal.vm") for w in ("--add-opens", "java.base/%s=ALL-UNNAMED" % m)]
classes = java.compile_("Wait", *inside)
subprocess.run([java.find(), *inside, *opened, "-Djdk.virtualThreadScheduler.parallelism=2", "-Djdk.virtualThreadScheduler.maxPoolSize=2",
                "-cp", classes, "Wait", "box" if "box" in sys.argv else "times"], timeout=30, check=True)
