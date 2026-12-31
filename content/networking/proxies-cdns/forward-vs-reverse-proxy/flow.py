# When does what arrive? One order through both proxies, from four set times. Run: python3 flow.py
HOUSE, WORLD, HALL, WORK = 1.0, 20.0, 0.5, 5.0      # round trips laptop-Dina, Dina-Cem, Cem-stall, and the stall's work, in ms

def behind_cem():                                   # stall 17 refuses, stall 31 is new to him, then the order
    return HALL + HALL + HALL / 2 + WORK + HALL / 2

def plain():
    t, steps = 0.0, []
    def at(add, text):
        nonlocal t
        t += add
        steps.append((t, text))
    at(HOUSE, "the laptop is connected to Dina and sends wire 1")
    at(HOUSE / 2, "Dina has it, checks her rules, looks up the hall")
    at(WORLD, "Dina is connected to Cem and sends wire 2")
    at(WORLD / 2, "Cem has it and tries stall 17")
    at(HALL, "stall 17 refuses, Cem tries stall 31")
    at(HALL, "Cem is connected to stall 31 and sends wire 3")
    at(HALL / 2, "stall 31 has it and works")
    at(WORK, "stall 31 answers")
    at(HALL / 2, "Cem has the answer and passes it on")
    at(WORLD / 2, "Dina has it, and may keep a copy")
    at(HOUSE / 2, "the laptop has the apples")
    return steps

def direct(world=WORLD):                            # round trips: connection, TLS 1.3 handshake, order
    return 3 * world + behind_cem()

def tunnel(house=HOUSE, world=WORLD):               # connect to Dina, CONNECT and her connection, handshake, order
    return house + (house + world) + (house + world) + (house + world) + behind_cem()

if __name__ == "__main__":
    for t, text in plain():
        print(f"{t:5.2f} ms  {text}")
    assert plain()[-1][0] == 2 * HOUSE + 2 * WORLD + behind_cem() == 48.5
    print(f"\nfrom Dina's own copy      {2 * HOUSE:5.1f} ms")
    print(f"plain, through Dina       {plain()[-1][0]:5.1f} ms")
    print(f"sealed, without Dina      {direct():5.1f} ms")
    print(f"sealed, CONNECT via Dina  {tunnel():5.1f} ms")
    far = tunnel(house=100, world=100) - direct(20)     # Dina is 100 ms from everybody, the shop 20 ms from the laptop
    print(f"a tunnel over a proxy 100 ms away costs {far:.0f} ms more")
    assert far == 4 * 100 + 3 * (100 - 20) and tunnel() - direct() == 4 * HOUSE
