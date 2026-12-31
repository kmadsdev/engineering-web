# Exercise 3: L has two payments that F1 doesn't know. Which may be entered again, at F1, without asking anybody?
new = {"Ana": 5000, "Bruno": 20000, "Chloe": 54000}                        # balances at F1 in cents, after Ana's 450.00
seen = {"T3"}                                                              # payments that F1 has
tail = [("T1", "Ana", "Bruno", 10000), ("T2", "Bruno", "Chloe", 5000), ("T3", "Ana", "Chloe", 45000)]
for name, giver, taker, cents in tail:
    if name in seen: print(name, "is there already, under the same name: leave it"); continue
    if new[giver] < cents: print(name, f"needs {cents / 100:.2f}, {giver} has {new[giver] / 100:.2f}: a human decides"); continue
    new[giver] -= cents; new[taker] += cents; seen.add(name)
    print(name, "fits:", ", ".join(f"{who} {c / 100:.2f}" for who, c in new.items()))
assert new == {"Ana": 5000, "Bruno": 15000, "Chloe": 59000}
