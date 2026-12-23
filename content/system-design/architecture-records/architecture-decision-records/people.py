# Who still knows why, if a fixed share of the people leaves each year. Run: python3 people.py
LEAVE = 0.20

def nobody(people, years, leave=LEAVE):
    """The chance that none of them is left, if each leaves independently of the others."""
    return (1 - (1 - leave) ** years) ** people

if __name__ == "__main__":
    print("years  left of 8  nobody left of:  1       2       8")
    for years in range(6):
        print(f"{years:5}{8 * (1 - LEAVE) ** years:11.1f}{'':14}" + "".join(f"{nobody(n, years):8.1%}" for n in (1, 2, 8)))
    assert abs(nobody(2, 5) - (1 - 0.32768) ** 2) < 1e-12
    print(f"\nA median stay of 4.1 years would mean that {1 - 0.5 ** (1 / 4.1):.0%} leave each year")
    print(f"With {LEAVE:.0%} a year the median stay is {__import__('math').log(0.5, 1 - LEAVE):.1f} years")
