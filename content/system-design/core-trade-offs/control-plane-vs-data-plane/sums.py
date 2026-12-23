"""The sums of the page. Run: python3 sums.py"""
RPS, PROXIES, CHANGES, NODES, SEND = 1_200_000, 400, 30, 3, 250e6          # SEND: bytes/s per control node
ROUTES, ROUTE, TRAIN = 50_000, 400, 20                                     # bytes per route, minutes between trains
STAGES = [(1, 1), (4, 5), (40, 10), (400, 0)]                              # proxies, minutes until the next stage
TABLE = ROUTES * ROUTE

if __name__ == "__main__":
    print("RATES")
    print(f"requests per change     {RPS*3600//CHANGES:>14,}")
    print(f"requests/s per proxy    {RPS//PROXIES:>14,}")
    print(f"asked about each one    {RPS//NODES:>14,} questions/s per control node")
    down = 0.001 * 365 * 24
    print(f"\nA CONTROL PLANE OF 99.9 % is down {down:.2f} h a year")
    print(f"separate: {down*CHANGES:>14,.0f} changes wait")
    print(f"asked:    {down*3600*RPS:>14,.0f} requests fail")
    print(f"proxies of 99.99 % alone: {30*24*60*1e-4:.1f} min a month, with the question {30*24*60*(1-0.9999*0.999):.1f} min")
    print(f"new backends an hour    {2000/24:>14.0f}")
    per_h = 60 // TRAIN
    cap = NODES * SEND
    print("\nDISTRIBUTION                                 sent per hour   of what three nodes can send")
    for name, b in [("whole table for each change", CHANGES * PROXIES * TABLE), ("whole table for each train", per_h * PROXIES * TABLE),
                    ("only what changed", CHANGES * PROXIES * ROUTE), ("whole table for each new backend", 2000 / 24 * PROXIES * TABLE), ("whole table every 60 s", 60 * PROXIES * TABLE),
                    ("whole table every 10 s", 360 * PROXIES * TABLE)]:
        print(f"{name:<40}{b/1e9:>14,.4g} GB{b/3600/cap:>12.2%}")
    t = 0
    print("\nONE TRAIN                proxies on the new version")
    for n, wait in STAGES:
        print(f"minute {t:>2}{n:>16} = {n/PROXIES:.2%}, {n*RPS//PROXIES:>9,} requests/s")
        t += wait
    print("\nAN EMPTY FIELD BREAKS EVERY REQUEST OF A PROXY   failed requests")
    print(f"all 400 at once, undone after 10 minutes      {RPS*600:>14,}")
    print(f"one proxy first, undone after 1 minute        {RPS//PROXIES*60:>14,}")
    print(f"refused by the check                          {0:>14,}")
    print("\nA PORT OF 100 Gbit/s with the smallest packets")
    pps = 100e9 / (84 * 8)
    print(f"{pps/1e6:.1f} million packets/s, {1e9/pps:.1f} ns for each")
    assert RPS * 3600 // CHANGES == 144_000_000 and RPS * 600 == 720_000_000 and t <= TRAIN
