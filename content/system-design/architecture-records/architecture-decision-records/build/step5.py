"""Step 5: stop a change to a guarded file until its message names the record."""
import fnmatch, re, tempfile
from step2 import find, set_status, shop, status_of
from step4 import in_force

def guard(folder, files, message):
    stops = []
    for page in in_force(folder):
        rule = re.search(r"Guards: (.+)", status_of(page))
        hit = [f for f in files if rule and any(fnmatch.fnmatch(f, p) for p in rule[1].split())]
        if hit and f"ADR-{page.name[:4]}" not in message:
            title = page.read_text().splitlines()[0].split(". ", 1)[1]
            stops.append(f"STOP {hit[0]}: read ADR-{page.name[:4]}, \"{title}\", and name it in your message")
    return stops

if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        shop(folder)
        set_status(find(folder, 7), "Accepted\n\nGuards: shop/my_orders.py shop/copy_*.py")
        for files, message in ((["shop/basket.py"], "Bigger buttons"),
                               (["shop/my_orders.py"], "Remove the copy, nobody needs it"),
                               (["shop/my_orders.py"], "Sort the list by day, the copy stays (ADR-0007)")):
            print(f"{files[0]:18} | {message}\n   ", *guard(folder, files, message) or ["goes through"])
