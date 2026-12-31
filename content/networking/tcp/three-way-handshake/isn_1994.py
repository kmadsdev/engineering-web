# The 20 answers of the computer "x-terminal" on 25 December 1994, from Shimomura's packet log.
# Run: python3 isn_1994.py          figures/draw.py reads the same list
ANSWERS = [                                  # seconds after 14:18, first sequence number
    (26.094731, 2021824000), (26.694691, 2021952000), (27.174846, 2022080000), (27.714932, 2022208000),
    (28.224935, 2022336000), (28.734953, 2022464000), (29.274572, 2022592000), (29.755054, 2022720000),
    (30.265684, 2022848000), (30.775232, 2022976000), (31.284694, 2023104000), (31.795260, 2023232000),
    (32.335373, 2023360000), (32.845373, 2023488000), (33.355505, 2023616000), (33.985966, 2023744000),
    (34.375641, 2023872000), (34.885071, 2024000000), (35.395723, 2024128000), (35.905684, 2024256000)]
USED = 2024384001                            # the ACK that the attacker sent at 14:18:36.755522

if __name__ == "__main__":
    steps = {b[1] - a[1] for a, b in zip(ANSWERS, ANSWERS[1:])}
    gaps = [b[0] - a[0] for a, b in zip(ANSWERS, ANSWERS[1:])]
    print("steps between answers:", steps)
    print(f"gaps in time: {min(gaps):.2f} to {max(gaps):.2f} s, mean {sum(gaps) / len(gaps):.2f} s")
    # 4.3BSD adds 128,000 per second in two halves, and 64,000 for each connection
    halves = [int(a[0] / 0.5) for a in ANSWERS] + [int(36.245045 / 0.5)]
    print("half seconds of the 20 answers and the forged SYN:", halves[0], "to", halves[-1])
    assert halves == list(range(halves[0], halves[0] + 21)), "one tick between two connections"
    print("one half-second tick + one connection:", 128_000 // 2 + 128_000 // 2)
    guess = ANSWERS[-1][1] + steps.pop() + 1
    print("last answer + step + 1 =", guess, "| sent by the attacker:", USED, "|", guess == USED)
