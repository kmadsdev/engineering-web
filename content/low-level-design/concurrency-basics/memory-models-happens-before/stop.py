# How often does a waiting thread miss a plain flag for good? 20 starts of Stop.java per row. Run: python3 stop.py
import os, shutil, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
here = os.path.dirname(os.path.abspath(__file__))
java = next((p for p in ("/opt/homebrew/opt/openjdk/bin/java", shutil.which("java")) if p and os.path.exists(p)), None)
if not java: sys.exit("no Java found")
version = subprocess.run([java, "-version"], capture_output=True, text=True).stderr.split('"')[1]
if int(version.split(".")[0]) < 21: sys.exit(f"this needs Java 21 or newer, found {version}")
print("Java", version.split(".")[0])
with tempfile.TemporaryDirectory() as home:
    subprocess.run([java + "c", "-d", home, here + "/Stop.java"], check=True)
    def once(words): return subprocess.run([java, *words[:-1], "-cp", home, "Stop", words[-1]], capture_output=True, text=True, timeout=30, check=True).stdout.strip()
    for name, words in (("plain", ["plain"]), ("plain, not compiled", ["-Xint", "plain"]), ("plain, with a hint", ["hint"]), ("volatile", ["volatile"])):
        with ThreadPoolExecutor(3) as pool: ends = list(pool.map(once, [words] * 20))
        print(f"{name:20} still waiting 0.5 s after the flag went up: {ends.count('waits'):2} of 20")
