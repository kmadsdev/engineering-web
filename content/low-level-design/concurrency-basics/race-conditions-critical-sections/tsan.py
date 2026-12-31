# Starts race.c under ThreadSanitizer and keeps the lines of its report that are the same in each run. Run: python3 tsan.py
import os, re, subprocess, sys, tempfile
here = os.path.dirname(os.path.abspath(__file__))
sdk = ["xcrun", "--sdk", "macosx"] if sys.platform == "darwin" else []
with tempfile.TemporaryDirectory() as home:
    for name, flag in (("plain balance", []), ("atomic balance", ["-DATOMIC"])):
        subprocess.run(sdk + ["cc", "-g", "-O1", "-fsanitize=thread", *flag, "-o", home + "/race", here + "/race.c"], check=True)
        p = subprocess.run([home + "/race"], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, timeout=30)
        reports = p.stderr.split("==================\n")[1::2]
        print(f"{name}: {p.stdout.strip()}, reports: {len(reports)}")
        for text in "".join(reports[:1]).splitlines():
            if re.search(r"WARNING|of size|race\.c:|Location|Thread T|SUMMARY", text):
                text = re.sub(r"\(tid=\d+, (\w+)\)", r"(\1)", text)
                text = re.sub(r"0x[0-9a-f]+", "0x...", text)
                print("  " + re.sub(r" \((pid|race:|race\+).*?\)|/\S*/", "", text).rstrip())
