"""Step 3: a check that finds broken links, links without a way back, missing and double numbers."""
import re, sys, tempfile
from collections import Counter
from step1 import new, number_of, pages
from step2 import find, set_status, shop, status_of

BACK = {"Superseded by": "Supersedes", "Supersedes": "Superseded by"}

def links(page):
    """All links in the status, "ADR-0031" or a Markdown link to the file: [("Superseded by", 31)]"""
    found = re.findall(r"(Superseded by|Supersedes) (?:ADR-|\[[^\]]*\]\()(\d+)", status_of(page))
    return [(word, int(number)) for word, number in found]

def check(folder):
    problems, count = [], Counter(number_of(p) for p in pages(folder))
    for number in range(1, max(count, default=0) + 1):
        if count[number] == 0:
            problems.append(f"{number:04} is missing: a page is replaced, never removed")
        if count[number] > 1:
            problems.append(f"{number:04} exists {count[number]} times: the later one needs a new number")
    for page in pages(folder):
        if not status_of(page):
            problems.append(f"{page.name[:4]} has no status: is it in force?")
        for word, target in links(page):
            if not count[target]:
                problems.append(f"{page.name[:4]} says \"{word}\" {target:04}, and that page isn't there")
            elif (BACK[word], number_of(page)) not in links(find(folder, target)):
                problems.append(f"{page.name[:4]} says \"{word}\" {target:04}, but {target:04} doesn't say \"{BACK[word]}\"")
    return problems

if __name__ == "__main__":
    for harm in sys.argv[1:] or ["nothing"]:
        with tempfile.TemporaryDirectory() as folder:
            shop(folder)
            if harm == "delete":
                find(folder, 7).unlink()
            if harm == "forget":
                set_status(find(folder, 31), "Accepted")
            if harm == "markdown":                            # the same mistake as GOV.UK writes it
                set_status(find(folder, 31), "Accepted")
                set_status(find(folder, 7), "Superseded by [The list reads the database again]" + "(0031-the-list.md)")
            if harm == "double":
                page = new(folder, "Mails wait in a queue", "2026-03-04")
                page.rename(page.with_name("0031-mails-wait-in-a-queue.md"))
            print(f"{harm}:", *check(folder) or ["all links lead there and back"], sep="\n  ")
