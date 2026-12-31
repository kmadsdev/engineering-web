"""Starts Streams.java. Needs Java 11 or later. Run: streams.py order | flush"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.exit(subprocess.run(["java", os.path.join(HERE, "Streams.java")] + sys.argv[1:], timeout=60).returncode)
