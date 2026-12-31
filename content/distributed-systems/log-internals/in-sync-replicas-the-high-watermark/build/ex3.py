# Exercise 3: a follower hangs. How long do writes stand still, and how many records wait?
RATE = 5000                                    # records/s
for limit in (30, 5):
    check = limit / 2                          # the leader looks twice per limit
    shortest, longest = limit, limit + check
    print(f"limit {limit:>2} s: {shortest:g} to {longest:g} s, {shortest * RATE:,} to {longest * RATE:,.0f} records")
