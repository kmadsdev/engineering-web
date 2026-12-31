# Garbage.java twice: as usual, and with the optimization that avoids short-lived objects switched off.
from start import start
for name, options in (("Java 26 as usual", ["-Xmx1g"]), ("without escape analysis", ["-Xmx1g", "-XX:-DoEscapeAnalysis"])):
    done = start("Garbage.java", options=options)
    print(name); print((done.stdout + done.stderr).rstrip())
