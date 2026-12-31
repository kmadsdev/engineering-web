# Every door past private in Java 26, with and without its switch. Run: python3 doors.py
from java26 import start
RUNS = [([], "private"), ([], "final"), (["--enable-final-field-mutation=ALL-UNNAMED"], "final"),
        (["--illegal-final-field-mutation=deny"], "final"), ([], "static"), ([], "record"),
        ([], "jdk"), (["--add-opens", "java.base/java.lang=ALL-UNNAMED"], "jdk"),
        ([], "offset"), ([], "unsafe"), (["--sun-misc-unsafe-memory-access=deny"], "unsafe")]
for (switches, word), text in zip(RUNS, start("Doors", [(s, [w]) for s, w in RUNS])):
    print(f"[{word}] {' '.join(switches)}".rstrip())
    print("".join("   " + line + "\n" for line in text.splitlines()), end="")
