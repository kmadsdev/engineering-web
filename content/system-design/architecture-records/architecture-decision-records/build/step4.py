"""Step 4: find the pages whose day has come, or whose condition has fallen."""
import re, tempfile
from step1 import pages
from step2 import find, set_status, shop, status_of

def in_force(folder):
    return [p for p in pages(folder) if status_of(p).startswith("Accepted")]

def due(folder, today, facts):
    found = []
    for page in in_force(folder):
        line = re.search(r"^Look again: (.*)", status_of(page), re.M)
        rule = line and re.fullmatch(r"(\d{4}-\d\d-\d\d)(?:, or (\w+) >= (\d+))?", line[1].strip())
        if line and not rule:
            found.append(f"{page.name[:4]}: no program can read \"{line[1]}\"")
        elif rule and today >= rule[1]:                         # 2026-02-02 sorts like a date
            found.append(f"{page.name[:4]}: its day was {rule[1]}")
        elif rule and rule[2] and facts.get(rule[2], 0) >= int(rule[3]):
            found.append(f"{page.name[:4]}: {rule[2]} is {facts[rule[2]]}, and the page holds below {rule[3]}")
    return found

if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        shop(folder)
        set_status(find(folder, 7), "Accepted\n\nLook again: 2026-10-01, or db_cores >= 16")   # as if 31 didn't exist
        for today, cores in (("2026-02-01", 8), ("2026-02-02", 32), ("2026-10-01", 8)):
            print(today, f"{cores:2} cores:", *due(folder, today, {"db_cores": cores}) or ["nothing to look at"])
        set_status(find(folder, 7), "Accepted\n\nLook again: when the load changes")
        print("a weak condition:   ", *due(folder, "2026-02-01", {}))
