# Split an amount so that no cent is lost. Run: python3 step3.py
from step2 import Money

def allocate(total, weights):                           # total >= 0, weights >= 0, not all 0
    s = sum(weights)
    parts = [total * w // s for w in weights]           # 1. cut every part
    rests = [total * w % s for w in weights]            # 2. what each one lost by the cut
    order = sorted(range(len(weights)), key=lambda i: (-rests[i], i))   # most lost first, then the first in the list
    for i in order[:total - sum(parts)]:                # 3. one cent each, until none is left
        parts[i] += 1
    return parts

if __name__ == "__main__":
    print("equal shares:     ", allocate(1000, [1, 1, 1]))
    print("4, 2 and 1 hours: ", allocate(1000, [4, 2, 1]))
    voucher = allocate(1000, [4990, 6500, 1500])
    print("voucher of 10.00: ", voucher, "sum", sum(voucher))
    to_pay = [price - off for price, off in zip([4990, 6500, 1500], voucher)]
    print("left to pay:      ", *(Money(m, "EUR") for m in to_pay), "sum", Money(sum(to_pay), "EUR"))
