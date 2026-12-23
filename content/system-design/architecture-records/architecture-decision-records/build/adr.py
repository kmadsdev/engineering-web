"""The tool for your own repository. Run it in the repository's top folder:
  adr.py new TITLE        adr.py supersede OLD NEW      adr.py check
  adr.py due [facts.json] git diff --name-only --no-renames main... | adr.py guard "MESSAGE" """
import datetime, json, sys
from pathlib import Path
from step1 import new
from step2 import supersede
from step3 import check
from step4 import due
from step5 import guard

FOLDER, today = Path("doc/adr"), datetime.date.today().isoformat()
START = "Proposed\n\nLook again: YYYY-MM-DD, or some_value >= 100\nGuards: path/to/the_odd_file.py"

def main(command="help", *args):
    found = []
    if command == "new":
        FOLDER.mkdir(parents=True, exist_ok=True)
        print(new(FOLDER, args[0], today, status=START))
    elif command == "supersede":
        supersede(FOLDER, int(args[0]), by=int(args[1]))
    elif command == "check":
        found = check(FOLDER)
    elif command == "due":
        found = due(FOLDER, today, json.loads(Path(args[0]).read_text()) if args else {})
    elif command == "guard":
        found = guard(FOLDER, sys.stdin.read().splitlines(), args[0])
    else:
        print(__doc__)
    print(*found, sep="\n", end="\n" if found else "")
    return 1 if found else 0                                  # a build server stops at 1

if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:]))
