# Two values that pass the check of step 4 although they're no visit, and what step 5 says to them.
import step4, step5
for start, end in [("10", "9"), (float("nan"), 8)]:
    late = step4.DateRange(start, end)
    print("step 4 takes ", late.dates())
    try:
        print("step 5 takes ", step5.DateRange(start, end))
    except TypeError as refusal:
        print("step 5 refuses:", refusal)
