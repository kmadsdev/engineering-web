"""Step 2: a new page replaces an old one, and both say so."""
import re, tempfile
from step1 import TITLES, new, number_of, pages

def find(folder, number):
    for page in pages(folder):
        if number_of(page) == number:
            return page
    raise SystemExit(f"there is no ADR-{number:04}")

def status_of(page):
    found = re.search(r"^## Status\n+(?!#)(.*?)\n+(?=## |\Z)", page.read_text(), re.S | re.M)
    return found[1] if found else ""                          # some pages have no such part

def set_status(page, status):
    text = page.read_text()
    page.write_text(text.replace(f"## Status\n\n{status_of(page)}\n", f"## Status\n\n{status}\n", 1))

def supersede(folder, old, by):
    old_page, new_page = find(folder, old), find(folder, by)                 # both must be there before one is changed
    if old == by:
        raise SystemExit(f"ADR-{old:04} can't replace itself")
    for number, page in ((old, old_page), (by, new_page)):
        if not status_of(page).startswith("Accepted"):
            state = status_of(page).split("\n")[0] or "without a status"
            raise SystemExit(f"ADR-{number:04} is \"{state}\": only accepted pages replace each other")
    set_status(new_page, status_of(new_page) + f"\n\nSupersedes ADR-{old:04}")
    before = re.findall(r"^Supersedes .*", status_of(old_page), re.M)        # what it replaced itself stays readable
    set_status(old_page, "\n\n".join([f"Superseded by ADR-{by:04}", *before]))   # its rules go, its reasons stay

def shop(folder):
    """Seven pages with names, 23 more from a loop, and page 31, which replaces page 7."""
    for title in TITLES + [f"Decision {n}" for n in range(8, 31)]:
        new(folder, title, "2022-10-07")
    new(folder, "The list my orders reads the database again", "2026-02-20")
    supersede(folder, 7, by=31)

if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        shop(folder)
        for number in (7, 31):
            print(f"{number:04} says: {status_of(find(folder, number))}\n")
        for old, by in ((31, 31), (7, 30), (99, 31)):
            try:
                supersede(folder, old, by)
            except SystemExit as refusal:
                print(f"supersede {old} {by}: {refusal}")
