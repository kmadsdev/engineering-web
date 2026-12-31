# Step 5: forty villages. Elder claims what isn't theirs. Who believes it, and what does a register change?
# Run: python3 step5.py, or python3 step5.py register
import random, sys
from step2 import PAYS, SHARES, Net

def mountains(size=40, seed=18):                        # the six, three more big ones, and small ones that join
    dice, pays, shares = random.Random(seed), list(PAYS), list(SHARES)
    big = ["Fenn", "V07", "V08", "V09"]
    shares += [(a, b) for i, a in enumerate(big) for b in big[i + 1:]]
    open_to = big + ["Dunmore", "Corrie", "Brook"]
    for n in range(10, size + 1):
        me = f"V{n:02}"
        for _ in range(1 + (dice.random() < 0.5)):      # one provider or two, and who has many gets more
            wish = [v for v in open_to for _ in range(1 + sum(p == v for _, p in pays)) if (me, v) not in pays]
            pays.append((me, wish[int(dice.random() * len(wish))]))
        open_to.append(me)
    return pays, shares

PAY, SHARE = mountains()
VILLAGES = Net(PAY, SHARE).names

def lost(liar, checkers=(), exact=False):               # whose letters for Salt Bay end at the liar
    true = Net(PAY, SHARE).claim("Arden")
    false = Net(PAY, SHARE, register={"Arden"}, checkers=checkers)
    if not exact:
        false.claim("Arden")                            # the same name twice: two claims compete
    false.claim(liar)
    victims = []
    for start in VILLAGES:
        at = start
        while at not in (liar, "Arden"):                # follow the letter from village to village
            at = (false.best(at) or true.best(at))[0]   # the more exact name first, then the normal one
        if at == liar != start:
            victims.append(start)
    return victims

if __name__ == "__main__":
    if sys.argv[1:] == []:
        print("Villages, besides Arden and Elder, whose letters end at Elder, of 38")
        print("  Elder says 'Salt Bay':               ", len(lost("Elder")))
        print("  Elder says 'Salt Bay, harbor street':", len(lost("Elder", exact=True)))
    elif sys.argv[1:] == ["register"]:
        print("Elder says 'Salt Bay, harbor street'. Letters lost, of 38")
        print("  nobody checks:                 ", len(lost("Elder", exact=True)))
        print("  Elder's three neighbors check: ", len(lost("Elder", ["Corrie", "Dunmore", "Fenn"], True)))
        victims = lost("Elder", ["V11"], True)
        print(f"  only V11 checks:               {len(victims)}, its own letters {'too' if 'V11' in victims else 'are safe'}")
    else:
        sys.exit("Say nothing, or: register")
