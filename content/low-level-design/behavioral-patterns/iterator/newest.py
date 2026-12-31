# Helper of inside.py and layers.py: go on in the newest Python of this computer.
import os
import re
import shutil
import subprocess
import sys


def restart():
    found = {}
    for path in ["/opt/homebrew/bin/python3"] + [shutil.which(f"python3.{n}") for n in range(9, 20)]:
        if path and os.path.exists(path):
            text = subprocess.run([path, "--version"], capture_output=True, text=True).stdout
            version = re.search(r"3\.(\d+)", text)
            if version:
                found[int(version[1])] = path
    if found and max(found) > sys.version_info[1]:
        os.execv(found[max(found)], [found[max(found)], *sys.argv])
