# The history that Jepsen recorded with etcd in June 2014, given to the checker of step 2.
# etcd2014.txt holds the lines as printed in https://aphyr.com/posts/316-jepsen-etcd-and-consul
from pathlib import Path
from step2 import Op, check

open_ops, ops = {}, []
for time, line in enumerate(Path(__file__).with_name("etcd2014.txt").read_text().splitlines()):
    who, kind, what, *value = line.split(maxsplit=3)
    if who == ":nemesis":                      # the test program cuts the network
        cut = time
    elif kind == ":invoke":
        open_ops[who] = time
    elif kind == ":ok":                        # :fail means: it surely didn't happen
        value = tuple(value[0].strip("[]").split()) if what == ":cas" else value[0]
        ops.append(Op("client " + who, open_ops.pop(who), time, what[1:], value))
print(f"{time + 1} lines, {len(ops)} finished operations, the network is cut at line {cut + 1}")
print("without the last read:", "an order fits" if check(ops, "nil")[0] else "NO ORDER FITS")
assert list(open_ops) == ["0"]                 # the last line is a read by client 0 that saw 1
last = Op("client 0", open_ops["0"], time + 1, "read", "1")
order, longest, looked = check(ops + [last], "nil")
print("with it:              ", "an order fits" if order else "NO ORDER FITS", f"({looked} states)")
for op in ops[-4:] + [last]:
    print(f"  line {op.start + 1} to {op.end + 1}: {op.who} {op.what} {op.value}")
