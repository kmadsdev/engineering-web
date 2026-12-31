"""Every order of up to 7 different days, and every list of up to 6 photos from 3 days.
Run: python3 every_order.py          with the right sign
     python3 every_order.py broken   with < instead of <=, in one line"""
import itertools, sys
import step1, step2, step3, step4

def right_order(before, after):
    """Nothing lost, days never fall, and on the same day the old place rises."""
    return len(before) == len(after) and set(before) == set(after) and all(a < b for a, b in zip(after, after[1:]))

different = [list(p) for n in range(8) for p in itertools.permutations(range(n))]
repeated = [list(p) for n in range(7) for p in itertools.product(range(3), repeat=n)]
assert (len(different), len(repeated)) == (5914, 1093)      # 1+1+2+6+24+120+720+5040 and 1+3+9+27+81+243+729

if sys.argv[1:] == ["broken"]:
    step1.may_go_first = lambda left, right: left[0] < right[0]
elif sys.argv[1:]:
    sys.exit("only the word broken is known here")
for name, lists in (("different days", different), ("3 days, repeated", repeated)):
    for step in (step2, step3, step4):
        wrong = unsorted = 0
        for days in lists:
            photos = [(day, place) for place, day in enumerate(days)]
            after = step.sort(photos)
            wrong += not right_order(photos, after)
            unsorted += [day for day, place in after] != sorted(days)
        print(f"{name:16} {step.__name__}  {len(lists):5,} lists, {unsorted} not sorted, {wrong:3} lost the old order of a day")
