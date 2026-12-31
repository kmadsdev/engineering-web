# Starts Bytes.java (Java 22 or newer, macOS). python3 bytes_run.py count, or python3 bytes_run.py time
import os
import shutil
import subprocess
import sys

if sys.argv[1:] not in (["count"], ["time"]):
    sys.exit("python3 bytes_run.py count, or python3 bytes_run.py time")
here = os.path.dirname(os.path.abspath(__file__))
brew = "/opt/homebrew/opt/openjdk/bin"                  # Homebrew keeps its Java here, outside of the PATH
java = shutil.which("java", path=brew) or "java"
sys.exit(subprocess.run([java, "--enable-native-access=ALL-UNNAMED",
                         os.path.join(here, "Bytes.java"), sys.argv[1]]).returncode)
