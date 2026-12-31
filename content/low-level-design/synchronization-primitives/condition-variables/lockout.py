"""Starts Lockout.java. Run: python3 lockout.py (with Java 21 or newer, JAVA names another one)"""
import os, pathlib, subprocess, sys
java = os.environ.get("JAVA", "/opt/homebrew/opt/openjdk@26/bin/java")
if not os.path.exists(java): java = "java"
sys.exit(subprocess.run([java, str(pathlib.Path(__file__).with_name("Lockout.java"))], timeout=60).returncode)
