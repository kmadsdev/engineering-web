# Exercise 1: Black Friday. 116 orders/s, 11,600 requests/s of 62 ms, a mail pool of 50, and a mail takes 500 ms.
rate, slots, pool, mail = 116, 40 * 64, 50, 0.5
free = slots - 11_600 * 0.062
sends = pool / mail
print(f"the pool sends {sends:.0f}/s, {rate - sends:.0f} orders/s pile up")
print(f"{free:.0f} free slots are gone after {(free - pool) / (rate - sends):.0f} s")
print(f"then {(1 - sends / rate) * 100:.0f} % of all requests are refused")
print(f"full from {pool / rate * 1000:.0f} ms per mail on, and 500 ms would need {rate * mail:.0f} connections")
