# Break it: 1,000 shops with Ansel's app, 5 charged-back payments a day. How many boards leave in 90 days?
from step1 import ansel
NEVER, PER_DAY, DAYS = 0.10, 5, 90              # a tenth of the shops never updates, of the others a tenth each day

def old_share(day):
    return NEVER + (1 - NEVER) * 0.9 ** day

def boards(start, for_old_apps):                # from day `start` on, old apps get this number for such a payment
    lost = ansel(for_old_apps).startswith("HAND OUT")
    return sum(PER_DAY * old_share(day) * lost for day in range(start, DAYS))

if __name__ == "__main__":
    assert abs(boards(0, 6) - (0.5 * 90 + 4.5 * (1 - 0.9 ** 90) / 0.1)) < 1e-9
    print(f"old apps on day 0: {old_share(0):.0%}, on day 30: {old_share(30):.0%}, on day 90: {old_share(90):.0%}")
    print(f"the server sends 6 from day 0           {boards(0, 6):3.0f} boards")
    print(f"the server sends 6 from day 30          {boards(30, 6):3.0f} boards")
    print(f"from day 30, but old apps still get 4   {boards(30, 4):3.0f} boards")
