# Step 1: which files change together? Count pairs in a list of commits.
from collections import Counter
from itertools import combinations

def count(commits):
    single, pair = Counter(), Counter()
    for files in commits:
        files = sorted(set(files))
        single.update(files)
        pair.update(combinations(files, 2))      # (a, b) with a before b, once per commit
    return single, pair

def degree(single, pair, a, b):                  # shared commits, in % of the mean of both files
    return 100 * pair[min(a, b), max(a, b)] / ((single[a] + single[b]) / 2)

if __name__ == "__main__":
    commits = [["page", "mail"], ["page", "mail", "price"], ["page"], ["mail"], ["price"]]
    single, pair = count(commits)
    for (a, b), n in sorted(pair.items()):
        print(f"{a:5} {b:5}  together {n}, alone {single[a] - n} and {single[b] - n}, "
              f"degree {degree(single, pair, a, b):.0f} %")
    assert round(degree(single, pair, "page", "mail")) == 67     # by hand: 2 / ((3 + 3) / 2)
