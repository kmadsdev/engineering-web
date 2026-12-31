"""Starts SelfCall.java. Needs Java 11 or later."""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.exit(subprocess.run(["java", os.path.join(HERE, "SelfCall.java")], timeout=60).returncode)
