# Runs a command and gives back what it printed. Shared by iface.py, slots.py and bench.py.
import os, subprocess
SDK = "/Library/Developer/CommandLineTools/SDKs/MacOSX26.5.sdk"
if os.path.exists(SDK): os.environ["SDKROOT"] = SDK    # the newest SDK on this Mac doesn't fit its linker

def out(*command):
    return subprocess.run(command, check=True, capture_output=True, text=True).stdout
