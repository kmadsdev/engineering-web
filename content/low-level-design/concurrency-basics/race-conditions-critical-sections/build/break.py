# One teller has learned the cure, the other one works as before. Run: python3 break.py
from step1 import Bank
from step3 import explore, honest, now_has
from step4 import one_sentence, stays_on_the_line
for cure in (one_sentence, stays_on_the_line):
    found = explore([cure, now_has], Bank, honest)
    print(f"{cure.__name__} and now_has: {found['orders']} orders, {len(found['bad'])} bad")
found = explore([one_sentence, now_has], Bank, honest)
print("\n".join(found["bad"][0]))
