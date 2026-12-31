# What each kind of read and write waits for, near and far. Round trips only, plus one flush where
# something is written (0.9 ms). Run: python3 costs.py
FLUSH = 0.9
CITY = {"zone 1": {"zone 2": 0.6, "zone 3": 0.6}, "zone 2": {"zone 1": 0.6, "zone 3": 0.6}}
WORLD = {"Virginia": {"Frankfurt": 90, "São Paulo": 115}, "Frankfurt": {"Virginia": 90, "São Paulo": 200},
         "São Paulo": {"Virginia": 115, "Frankfurt": 200}}


def row(near, leader, me):
    """The copy at `me` counts too, so two of three means: the nearest other one."""
    to_leader = 0 if me == leader else near[me][leader]
    majority_of_leader, my_majority = min(near[leader].values()), min(near[me].values())
    return {"any copy": 0, "leader, from memory or lease": to_leader,
            "leader asks first (ReadIndex)": to_leader + majority_of_leader,
            "read as a log entry": to_leader + majority_of_leader + FLUSH,
            "no leader, versions agree": my_majority,
            "no leader, write back": 2 * my_majority + FLUSH,
            "write through the leader": to_leader + majority_of_leader + FLUSH,
            "write without a leader": 2 * my_majority + FLUSH}


columns = [row(CITY, "zone 1", "zone 1"), row(WORLD, "Virginia", "Virginia"),
           row(WORLD, "Virginia", "Frankfurt"), row(WORLD, "Virginia", "São Paulo")]
print(f"{'milliseconds':32}{'one city':>10}{'Virginia':>10}{'Frankfurt':>11}{'São Paulo':>11}")
for name in columns[0]:
    print(f"{name:32}" + "".join(f"{c[name]:{w}.1f}" for c, w in zip(columns, (10, 10, 11, 11))))
assert columns[2]["leader asks first (ReadIndex)"] == 90 + 90
