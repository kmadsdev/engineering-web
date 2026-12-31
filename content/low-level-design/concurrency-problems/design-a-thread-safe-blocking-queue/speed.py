"""Starts Speed.java, about 13 seconds. Run: python3 speed.py
   python3 speed.py sleeps    how often somebody falls asleep, by the number of places, 3 seconds"""
import pathlib, re, shutil, subprocess, sys
java = next((j for j in ("/opt/homebrew/opt/openjdk/bin/java", shutil.which("java")) if j and pathlib.Path(j).exists()), None)
version = java and re.search(r'version "(\d+)', subprocess.run([java, "-version"], capture_output=True, text=True).stderr)
if not version or int(version[1]) < 21: sys.exit("This program needs Java 21 or newer.")
sys.exit(subprocess.run([java, str(pathlib.Path(__file__).with_name("Speed.java")), *sys.argv[1:]]).returncode)
