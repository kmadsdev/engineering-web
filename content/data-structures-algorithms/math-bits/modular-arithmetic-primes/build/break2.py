"""Break it, 2: two keys whose makers drew the same prime."""
from step1 import gcd
from step2 import inverse
from step3 import power

ana, ben, e = 221, 299, 5                      # both numbers are public
secret = power(100, e, ana)                    # somebody sends Ana the message 100
print("the wire carries", secret)

a, b = ben, ana
while b:
    print(f"{a} = {a // b} * {b} + {a % b}")
    a, b = b, a % b
p = gcd(ana, ben)
assert p == a
q = ana // p
d = inverse(e, (p - 1) * (q - 1))
print(f"shared prime {p}, so {ana} = {p} * {q}. Ana's secret d is {d}, the message was {power(secret, d, ana)}")
