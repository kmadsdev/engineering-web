# The life of ADR-0007 in a real Git repository, with the tool from build/. Run: python3 life.py record|31|guard|due|log|line|diff
import json, os, pathlib, subprocess, sys, tempfile
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "build"))
from step1 import TITLES, new
from step2 import find, set_status, status_of, supersede
from step3 import check
from step4 import due
from step5 import guard

CONTEXT = """The orders database has 8 cores. It takes the orders, and it answers the list "my orders".

| Evening | Orders | Lists | Cores needed |
|---|---|---|---|
| ordinary peak | 46/s x 40 ms = 1.84 | 200/s x 8 ms = 1.60 | 3.44 of 8 |
| Black Friday | 116/s x 40 ms = 4.64 | 500/s x 8 ms = 4.00 | 8.64 of 8 |

On Black Friday that's more than there is, and then customers can't pay.
It is 25 November, seven weeks from now. The search index has room for 1,500 more requests a second.

Options:
1. A database machine with 16 cores. No: twice the price all year, for one day.
2. A second database server that only reads. No: nobody in the team has run one, and there are seven weeks.
3. A cache for the lists. No: most customers look once, so hardly any answer is used twice.
4. A copy of each order in the search index. Yes: 500 lists and 116 copies are 616 of 1,500 requests, 41 %."""
DECISION = """The orders service writes each order to the database, and a job copies it to the search index.
`shop/my_orders.py` reads the list from the copy. The database stays the truth.
Decided by the orders team (seven people) and Theo from search. Rosa was against it: "We will need
the second server anyway, so let's learn it now." """.rstrip()
BEFORE = """- Good: the database needs 4.64 of 8 cores on Black Friday, 58 %.
- Bad: every order is stored twice. A job compares both each night, and somebody reads its report.
- Bad: if the search index stops, the list stops too."""
LAG = """
- Bad: the list can be 30 s behind. Who has just paid sees the order on the page "Thank you", not in the list."""
CONTEXT_31 = """Since 2 February 2026 the orders database has 32 cores. On Black Friday it needs 8.64 of them with the
list, 27 %. The reason for ADR-0007 is gone. Its costs aren't: the nightly job, and a list that is 30 s behind."""
DECISION_31 = "`shop/my_orders.py` reads the list from the orders database. The copy and its nightly job are removed."
AFTER_31 = """- Good: one place for each order, and a new order is in the list at once.
- Bad: list and payment share a database again. If both double, Black Friday needs 17.28 of 32 cores, 54 %."""
RULES = "Accepted\n\nLook again: {}, or db_cores >= 16\nGuards: shop/my_orders.py"

RULES_31 = "Accepted\n\nLook again: 2029-02-20, or orders_per_s >= 232\nGuards: shop/my_orders.py"

def life(repo, until="9999"):
    """Plays the commits up to a day. Returns git, for questions about them."""
    adr, code, facts = repo / "doc/adr", repo / "shop/my_orders.py", repo / "facts.json"
    def git(*args, who="Ada", day="2022-01-10"):
        env = dict(os.environ, GIT_CONFIG_GLOBAL="/dev/null", GIT_CONFIG_NOSYSTEM="1", GIT_PAGER="cat", TZ="UTC")
        for role in ("AUTHOR", "COMMITTER"):
            env.update({f"GIT_{role}_NAME": who, f"GIT_{role}_EMAIL": f"{who.lower()}@example.com", f"GIT_{role}_DATE": f"{day}T10:00:00Z"})
        return subprocess.run(["git", *args], cwd=repo, env=env, capture_output=True, text=True, check=True).stdout.rstrip()
    def commit(day, who, message, change):
        if day <= until:
            change()
            git("add", "."); git("commit", "-qm", message, who=who, day=day)
    def start():
        adr.mkdir(parents=True); code.parent.mkdir()
        for title in TITLES[:6]: new(adr, title, "2022-01-10")
        facts.write_text('{"db_cores": 8}\n')
    def propose(): new(adr, TITLES[6], "2022-10-07", "Proposed", context=CONTEXT, decision=DECISION, consequences=BEFORE)
    def answer():
        page = find(adr, 7); page.write_text(page.read_text().rstrip() + LAG + "\n")
    def replace():
        for n in range(8, 31): new(adr, f"Decision {n}", "2024-01-10")
        new(adr, "The list my orders reads the database again", "2026-02-20", RULES_31, context=CONTEXT_31, decision=DECISION_31, consequences=AFTER_31)
        supersede(adr, 7, by=31)
    git("init", "-qb", "main")
    commit("2022-01-10", "Albin", "Start", start)
    commit("2022-10-03", "Albin", "ADR-0007 proposed", propose)
    commit("2022-10-05", "Albin", "ADR-0007: what a customer sees (Rosa asked)", answer)
    commit("2022-10-07", "Albin", "ADR-0007 accepted", lambda: set_status(find(adr, 7), RULES.format("2025-10-01")))
    commit("2022-10-20", "Albin", "Read my orders from the copy (ADR-0007)",
           lambda: code.write_text("def my_orders(customer):\n    return search.orders_of(customer)      # ADR-0007\n"))
    commit("2025-10-01", "Signe", "ADR-0007: sums done again, still 8 cores", lambda: set_status(find(adr, 7), RULES.format("2026-10-01")))
    commit("2026-02-02", "Rosa", "Orders database moves to 32 cores", lambda: facts.write_text('{"db_cores": 32}\n'))
    commit("2026-02-20", "Signe", "ADR-0031 accepted, replaces ADR-0007", replace)
    commit("2026-03-02", "Signe", "Read my orders from the database (ADR-0031)",
           lambda: code.write_text("def my_orders(customer):\n    return database.orders_of(customer)    # ADR-0031\n"))
    return git, adr, json.loads(facts.read_text())

if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "log"
    until = {"record": "2022-10-07", "guard": "2025-03-11", "line": "2025-03-11", "due": "2026-02-02"}.get(what, "9999")
    with tempfile.TemporaryDirectory() as folder:
        git, adr, facts = life(pathlib.Path(folder), until)
        if what == "record": print(find(adr, 7).read_text().rstrip())
        if what == "31": print(find(adr, 31).read_text().rstrip())
        if what == "guard": print(*guard(adr, ["shop/my_orders.py"], "Remove the copy, nobody needs it"), sep="\n")
        if what == "due": print(*[f"{day}: {found}" for day in ("2026-02-01", "2026-02-02")
                                  for found in due(adr, day, facts if day == "2026-02-02" else {"db_cores": 8}) or ["nothing"]], sep="\n")
        if what == "log": print(git("log", "--reverse", "--date=short", "--format=%h  %ad  %an  %s", "--", "doc/adr/0007*", "shop"))
        if what == "line": print(git("blame", "--date=short", "shop/my_orders.py"))
        if what == "diff": print(git("show", "--format=%an, %ad: %s", "--date=short", "--unified=1", "HEAD~1", "--", "doc/adr/0007*"))
        assert not check(adr)
