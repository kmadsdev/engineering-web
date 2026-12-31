# Starts Many.java. Run: python3 many.py
import subprocess

import java

classes = java.compile_("Many")
subprocess.run([java.find(), "-cp", classes, "Many"], timeout=40, check=True)
