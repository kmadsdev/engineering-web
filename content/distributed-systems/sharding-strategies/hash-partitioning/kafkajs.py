# Starts kafkajs.js with Node.js and passes on what it prints. Run: python3 kafkajs.py
import os, pathlib, shutil, subprocess, sys
node = shutil.which("node", path=os.environ.get("PATH", "") + ":/opt/homebrew/bin:/usr/local/bin") or sys.exit("Node.js isn't installed")
done = subprocess.run([node, str(pathlib.Path(__file__).with_name("kafkajs.js"))], capture_output=True, text=True, timeout=60)
print(done.stdout, end="")
sys.exit(done.stderr or 0)
