# Starts Database.java. Run: python3 database.py
import subprocess

import java

classes = java.compile_("Database")
subprocess.run([java.find(), "-cp", classes, "Database"], timeout=40, check=True)
