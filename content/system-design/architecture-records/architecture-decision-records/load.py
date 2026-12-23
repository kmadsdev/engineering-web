# The sum behind ADR-0007: how many cores the orders database needs. Run: python3 load.py
ORDER, LIST = 0.040, 0.008                                  # seconds of one core per order, per "my orders" list
EVENINGS = {"ordinary peak": (46, 200), "Black Friday": (116, 500)}      # orders per second, lists per second

def cores(orders, lists, copy):
    return orders * ORDER + (0 if copy else lists * LIST)

if __name__ == "__main__":
    print(f"{'evening':14}{'cores':>6}{'list reads the database':>26}{'list reads the copy':>22}")
    for size in (8, 16, 32):
        for name, (orders, lists) in EVENINGS.items():
            both, alone = cores(orders, lists, False), cores(orders, lists, True)
            print(f"{name:14}{size:6}{both:14.2f} = {both / size:6.1%}{'':3}{alone:12.2f} = {alone / size:5.1%}")
    worst = cores(116, 500, False)
    assert abs(worst - (4.64 + 4.00)) < 1e-9
    index = 500 + 116
    print(f"\nthe search index gets {index} of 1,500 more requests a second that it can take: {index / 1500:.0%}")
    print(f"Black Friday, 8 cores, no copy: {worst:.2f} asked, 8 there, so {1 - 8 / worst:.1%} of the work can't be done")
