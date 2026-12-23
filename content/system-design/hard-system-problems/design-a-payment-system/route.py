# Which payments get a yes while bank Alder is silent (minute 20 to 40): python3 route.py [minutes]
import sys
YES, SOFT, SAVED = 0.90, 0.03, 1 / 3        # of the answered: yes, a no that another bank might not give, and how often it doesn't
SILENT, BOOKED = 0.80, 0.50                 # in the fog: calls without an answer, and how many of those reached the bank
second = YES + SOFT * SAVED
def fog(m): return SILENT if 20 <= m < 40 else 0.0
def one_bank(m): return (1 - fog(m)) * YES
def second_try(m): return (1 - fog(m)) * second          # only after a clear no. Silence may not go to another bank
def switch(m):                                           # new payments go to Birch while Alder was silent a minute ago
    alder = 0.01 if fog(m - 1) > 0.05 else 1.0           # 1 % stays, to see when the fog lifts
    return alder * second_try(m) + (1 - alder) * YES
if "minutes" in sys.argv:
    for m in range(60): print(m, *(f"{100 * f(m):.2f}" for f in (one_bank, second_try, switch)))
else:
    print("                                clear day   in the fog, first minute   later")
    for name, f in (("one bank", one_bank), ("second bank after a clear no", second_try), ("and new payments go elsewhere", switch)):
        print(f"{name:30} {f(5):10.1%} {f(20):24.1%} {f(30):10.1%}")
    calls = 10_000_000 / 1440 * 20
    double = calls * SILENT * BOOKED * YES * YES
    print(f"after silence straight to Birch: {calls:,.0f} payments in 20 minutes, {double:,.0f} paid twice = {double * 45 / 1e6:.1f} M EUR")
    assert abs(double - 138_889 * 0.324) < 1
