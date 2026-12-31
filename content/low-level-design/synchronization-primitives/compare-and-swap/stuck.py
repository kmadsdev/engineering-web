"""Starts Stuck.java. Run: python3 stuck.py"""
import pathlib, shutil, subprocess, sys
java = shutil.which("java", path="/opt/homebrew/opt/openjdk/bin") or shutil.which("java")
if not java: sys.exit("This program needs Java 17 or newer.")
sys.exit(subprocess.run([java, str(pathlib.Path(__file__).with_name("Stuck.java"))], timeout=60).returncode)
