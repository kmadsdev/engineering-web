# Two threads that take, reach, give back and rest, in equal steps. Run: python3 polite.py
import random

def crown(rest, seed, limit=10_000):
    """Returns the number of tries that the faster one needs, or None if both are still trying after the limit."""
    rnd, holder = random.Random(seed), {17: None, 42: None}
    twins = [dict(own=17, other=42, wake=0, has=False, tries=0), dict(own=42, other=17, wake=0, has=False, tries=0)]
    for tick in range(limit):
        for me in rnd.sample(twins, 2):                    # in the same tick, chance decides who is a hair earlier
            if tick < me["wake"]: continue
            if not me["has"]:
                if holder[me["own"]] is None: holder[me["own"]], me["has"], me["wake"], me["tries"] = me, True, tick + 1, me["tries"] + 1
            elif holder[me["other"]] is None: return me["tries"]
            else: me["back"] = True                        # taken: puts its own back at the end of this tick
        for me in twins:
            if me.pop("back", False): holder[me["own"]], me["has"], me["wake"] = None, False, tick + 1 + rest(rnd)
    return None

games = range(4000)
print("rest between two tries   tries until one has both")
print(f"always 3 steps           {'never' if all(crown(lambda rnd: 3, s) is None for s in range(20)) else 'done'} (10,000 steps, 20 games)")
for longest in (2, 6, 16):
    mean = sum(crown(lambda rnd: rnd.randint(1, longest), s) for s in games) / len(games)
    by_hand = 1 + longest / (longest - 1)                  # the first try fails, then 1 of `longest` pairs of rests is equal
    print(f"1 to {longest:2} steps, by chance   {mean:.2f}   (by hand {by_hand:.2f})")
    assert abs(mean - by_hand) < 0.1
