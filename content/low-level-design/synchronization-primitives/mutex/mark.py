"""Starts Mark.java. Run: python3 mark.py (with Java 24 or newer, JAVA names another one)"""
import os, pathlib, subprocess, sys
java = os.environ.get("JAVA", "/opt/homebrew/opt/openjdk@26/bin/java")
if not os.path.exists(java): java = "java"
sys.exit(subprocess.run([java, "--sun-misc-unsafe-memory-access=allow", str(pathlib.Path(__file__).with_name("Mark.java"))], stderr=subprocess.DEVNULL, timeout=60).returncode)
