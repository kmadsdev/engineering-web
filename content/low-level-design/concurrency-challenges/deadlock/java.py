# Finds a Java that's new enough for this page's programs. Used by hang.py, dump.py and hidden.py. Run: python3 java.py
import re, shutil, subprocess, sys

def find_java(oldest=21):
    for name in ("/opt/homebrew/opt/openjdk/bin/java", "java", "/usr/local/opt/openjdk/bin/java"):
        if shutil.which(name):
            text = subprocess.run([name, "-version"], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, universal_newlines=True, timeout=20).stdout
            found = re.search(r'version "(\d+)', text)
            if found and int(found.group(1)) >= oldest: return shutil.which(name), int(found.group(1))
    sys.exit(f"this program needs Java {oldest} or newer (the page used Java 26)")

if __name__ == "__main__":
    print("Java", find_java()[1])
