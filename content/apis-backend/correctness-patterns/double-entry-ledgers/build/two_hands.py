"""Break it: two people ask first and write later, without a hold and with one. Run: python3 two_hands.py"""
import step1, step2, step3, step4

camp = step3.Ledger()
step1.monday(camp)
question = "SELECT amount FROM balance WHERE envelope = 'trips'"
seen = {who: camp.db.execute(question).fetchone()[0] for who in ("Emil", "Lotte")}      # both ask
print("they read", seen)
for who, amount in seen.items():                                                        # then both write
    if amount >= 100:
        camp.post("Tue", f"{who} takes 100", trips=-100, spent=100)
camp.show()
assert camp.db.execute(question).fetchone()[0] == -30

print("-- the same two with step 4")
camp = step4.Ledger()
step1.monday(camp)
for who in ("Emil", "Lotte"):
    print(who, end=" ")
    step2.attempt(camp.reserve, "trips", 100)
assert camp.available("trips") == 70
