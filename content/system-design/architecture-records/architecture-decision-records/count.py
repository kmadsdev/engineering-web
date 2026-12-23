# Counts the records of three public repositories. Run: python3 count.py      (records.tsv is made by history.py)
import os
from collections import Counter
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))
KINDS = (("replaced", ("superseded by",)), ("in force", ("accepted", "approved", "implemented", "partly superseded")),
         ("open", ("proposed", "pending", "draft", "incomplete", "none")), ("dropped", ("rejected", "abandoned")))

def load():
    rows, last, commits = [], {}, {}
    for line in open(os.path.join(HERE, "records.tsv"), encoding="utf-8").read().splitlines()[1:]:
        if line.startswith("# commits"):
            commits[line.split()[2]] = dict(w.split(":") for w in line.split()[3:])
            continue
        if line.startswith("#"):
            last[line.split()[1]] = date.fromisoformat(line.split()[-1])
            continue
        repo, number, first, status = line.split("\t")
        kind = next(k for k, words in KINDS if status.lower().startswith(words))
        rows.append((repo, int(number), date.fromisoformat(first), kind, status))
    return rows, last, commits

if __name__ == "__main__":
    rows, last, commits = load()
    print(f"{'repository':16}{'records':>8}" + "".join(f"{k:>10}" for k, _ in KINDS) + f"{'open > 1 year':>15}{'1st year':>10}")
    total = Counter()
    for repo in last:
        mine = [r for r in rows if r[0] == repo]
        start = min(r[2] for r in mine)
        kinds = Counter(r[3] for r in mine)
        old = sum(r[3] == "open" and (last[repo] - r[2]).days > 365 for r in mine)
        year = sum((r[2] - start).days < 365 for r in mine)
        total.update(kinds); total.update({"all": len(mine), "old": old, "year": year})
        print(f"{repo:16}{len(mine):8}" + "".join(f"{kinds[k]:10}" for k, _ in KINDS) + f"{old:15}{year:10}")
    print(f"{'together':16}{total['all']:8}" + "".join(f"{total[k]:10}" for k, _ in KINDS) + f"{total['old']:15}{total['year']:10}")
    print(f"\nreplaced: {total['replaced'] / total['all']:.1%} of all, open for more than a year: {total['old'] / total['all']:.0%}")
    still = sum("implemented" in r[4].lower() and "not" not in r[4].lower() and r[3] == "open" for r in rows)
    print(f"open by their status, although it also says \"implemented\": {still}")
    print("\nnew records / commits of all kinds, per year")
    for repo in last:
        years = Counter(str(r[2].year) for r in rows if r[0] == repo)
        print(f"{repo:16}" + "  ".join(f"{y[2:]}: {years[y]}/{commits[repo][y]}" for y in commits[repo] if y >= min(years)))
