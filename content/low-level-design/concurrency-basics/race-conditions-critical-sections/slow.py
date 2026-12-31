# The two withdrawals in nanoseconds: one minute of the scene is 10 ns. Run: python3 slow.py
NS, LATER, WINDOW = 10, 2, 5                     # Aylin calls 2 minutes later, counting the money takes 5
def bad():
    card, seen = 100, {}
    for minute, who, what in sorted([(0, "Yannis", "look"), (LATER, "Aylin", "look"), (WINDOW, "Yannis", "act"), (LATER + WINDOW, "Aylin", "act")]):
        if what == "look": seen[who] = card
        else: card = seen[who] - 80
        yield minute, who, what, seen[who], card
def cured():
    card = 100
    for minute, who in ((0, "Yannis"), (LATER, "Aylin")):
        yes = card >= 80
        if yes: card -= 80
        yield minute, who, "yes" if yes else "no", None, card
if __name__ == "__main__":
    print("scene      program  who     step  has seen  card after it")
    for m, who, what, seen, card in bad(): print(f"11:{m:02}  {m * NS:6} ns  {who:8}{what:6}{seen:8}{card:15}")
    print("with one sentence")
    for m, who, what, _, card in cured(): print(f"11:{m:02}  {m * NS:6} ns  {who:8}{what:6}{'':8}{card:15}")
