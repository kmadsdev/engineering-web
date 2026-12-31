# Exercise 2: how large may the largest shop be? Run: python3 ex2.py
def times_the_mean(share, shards):
    return 1 + share * (shards - 1)


for shards in (16, 64, 1024):
    limit = 0.2 / (shards - 1)
    assert abs(times_the_mean(limit, shards) - 1.2) < 1e-9
    print(f"{shards:5} shards: at most {limit:.2%} of all orders = {limit * 1e9:12,.0f}, and 4 % makes {times_the_mean(0.04, shards):5.1f} x the mean")
