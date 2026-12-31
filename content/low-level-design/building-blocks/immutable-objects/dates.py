# Starts Dates.java: one shared formatter, 1 to 16 threads, 20 runs each. Run: python3 dates.py
from start import start
done = start("Dates.java")
print((done.stdout + done.stderr).rstrip())
