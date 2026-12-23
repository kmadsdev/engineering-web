# Break it, 2: Dora takes over, and nobody tells Ivo. Run: python3 break2.py
from step4 import Cook

ivo, dora = Cook(), Cook()
for n in range(100): ivo.turn(n, "rare")
dora.steaks = list(ivo.steaks)                  # the handover, without ivo.close()
said_yes = 0
for n in range(100, 200): said_yes += ivo.turn(n, "medium") != "moved"   # guests who still know Ivo
for n in range(200, 300): said_yes += dora.turn(n, "well done") != "moved"
print("changes with a yes after the handover:", said_yes)
for name, cook in ("Ivo", ivo), ("Dora", dora):
    print(f"{name:5} knows", sum(s in ("medium", "well done") for s in cook.steaks), "of them")
