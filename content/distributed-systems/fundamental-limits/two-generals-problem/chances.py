# The numbers of the page's tables and of the graph: what n lights or n tries give. Run: python3 chances.py
def torn(loss, n):                 # the Inês pulls at six whatever happens: torn if all n lights are lost
    return loss ** n
def silent(loss, n):               # n tries, each a request and a reply, and no answer to any of them
    return (1 - (1 - loss) ** 2) ** n
def charged_if_silent(loss, n):
    return 1 - loss ** n / silent(loss, n)

def with_outage(loss, n, outage=10, day=86_400):
    """The same with one outage a day. Tries go out second by second: k of them fall into the outage."""
    all_silent = all_untouched = 0
    for start in range(day):       # the outage takes the seconds n to n + outage - 1 of this day
        k = sum(n <= start + i < n + outage for i in range(n)) if start < n + outage else 0
        all_silent += silent(loss, n - k)
        all_untouched += loss ** (n - k)
    return all_silent / day, 1 - all_untouched / all_silent

if __name__ == "__main__":
    print("copies   torn at 10 % loss   torn at 50 % loss")
    for n in range(1, 10):
        print(f"{n:6} {torn(.1, n):19.1e} {torn(.5, n):19.5f}")
    print("tries    silent at 10 % loss   charged, given silence")
    for n in (1, 3, 5, 9):
        print(f"{n:5} {silent(.1, n):22.2e} {charged_if_silent(.1, n):24.1%}")
    print("the same with an outage of 10 s a day")
    for n in (1, 3, 5, 9):
        rate, charged = with_outage(.1, n)
        print(f"{n:5} {rate:22.2e} {charged:24.1%}")
    print("one try, other losses:", ", ".join(f"{p:.2%} -> {charged_if_silent(p, 1):.2%}" for p in (.01, .0001)))
    p, q = .1, .9
    twice = q * p / (q * p + q * q)
    print(f"new number on each try: charged more than once {twice:.1%}, mean charges {q / (q * q):.3f}, mean tries {1 / (q * q):.3f}")
    assert abs(silent(.1, 1) - .19) < 1e-12 and abs(charged_if_silent(.1, 1) - 900 / 1900) < 1e-12
    outage, span, day = 10, 8, 86_400
    print(f"9 tries within {span} s fall into one outage of {outage} s a day: {(outage - span) / day:.1e}")
