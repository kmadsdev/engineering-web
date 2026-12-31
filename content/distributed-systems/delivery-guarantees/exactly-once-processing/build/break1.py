# Break it: the program asks the clock. Every coin still counts once, but in which minute?
from step1 import coins, money

def run(crash, ask_the_clock):
    """Coin n is thrown in at second n and counted at once. A note is taken every 100 coins. A crash costs 20 seconds."""
    book = {"place": 4200, "minutes": {}}
    clock, place, minutes = 4200, 4200, {}
    while place < 4500:
        minute = (clock if ask_the_clock else place) // 60       # now, or the time that's written on the coin
        minutes[minute] = minutes.get(minute, 0) + coins[place]
        place += 1
        clock = max(clock + 1, place) if clock <= place else clock     # behind? then count without a pause
        if place == crash:
            clock, place, minutes, crash = clock + 20, book["place"], dict(book["minutes"]), None
        elif place % 100 == 0:
            book = {"place": place, "minutes": dict(minutes)}
    return minutes

if __name__ == "__main__":
    for ask in (True, False):
        calm, crashed = run(None, ask), run(4390, ask)
        print("the clock on the wall" if ask else "the time on the coin")
        for m in sorted(calm.keys() | crashed.keys()):
            a, b = calm.get(m, 0), crashed.get(m, 0)
            print(f"   minute {m}: no crash {money(a):>6}   crash {money(b):>6}   {'' if a == b else f'{(b - a) / 100:+.2f}'}".rstrip())
        print(f"   together:  no crash {money(sum(calm.values()))}   crash {money(sum(crashed.values()))}")
        assert sum(calm.values()) == sum(crashed.values()) and (ask or calm == crashed)
