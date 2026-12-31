# answer4.py: a counter that goes up and down, and the same with two counters that only go up
def flips(before, after):
    return bin(before ^ after).count("1")


one = flips(0, 0)
value = 1023
for _ in range(500):
    one += flips(value, value + 1) + flips(value + 1, value)

ups, downs, two = 1023, 0, 0
for _ in range(500):
    two += flips(ups, ups + 1) + flips(downs, downs + 1)
    ups, downs = ups + 1, downs + 1
    assert ups - downs == 1023
print("1,000 steps at the border: %d flips with one counter, %d with two" % (one, two))
