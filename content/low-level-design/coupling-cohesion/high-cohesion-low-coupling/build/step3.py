# Step 3: somebody reformats all files in one commit. What does that do to the numbers?
import history
from step2 import read, report

print("huge     without a rule                    without commits of more than 30 files")
print("commits  pairs seen  reported  false       reported  false   payment + giftcards")
for huge in (0, 1, 3, 5, 10):
    commits = read(history.make(huge))
    loose, _, seen = report(commits)
    strict, _, _ = report(commits, max_files=30)
    false = [sum((a, b) not in history.PLANTED for _, _, a, b in found) for found in (loose, strict)]
    both = [next(d for d, _, a, b in found if a == "giftcards/services.py" and b == "payment/services.py") for found in (loose, strict)]
    print(f"{huge:7}  {len(seen):10}  {len(loose):8}  {false[0]:5}       {len(strict):8}  {false[1]:5}   {both[0]:.0f} % / {both[1]:.0f} %")
    assert false[1] == 0 and len(strict) == 3
