# Step 2: is there a better plan? Try them all. The boats signal in turn, and nobody signals before
# they have seen the light before. A rule says for each boat after how many seen lights it pulls.
# Run: python3 step2.py
from itertools import product

def try_all_rules(lights, silence_means_no=True):
    """How many rules are there, and how many never tear the net and sometimes catch fish?"""
    ines_views = lights // 2 + 1                 # the Inês sees lights 2, 4, 6 ...: 0, 1, 2 ... of them
    marlin_views = (lights + 1) // 2 + 1         # the Marlin sees lights 1, 3, 5 ...
    rules, good = 0, []
    for ines in product([False, True], repeat=ines_views):
        for marlin in product([False, True], repeat=marlin_views):
            if silence_means_no and (ines[0] or marlin[0]):
                continue                         # without any light nobody may pull
            rules += 1
            # the fog can swallow any light, and then the later ones are never sent
            runs = [(ines[got // 2], marlin[(got + 1) // 2]) for got in range(lights + 1)]
            if all(a == b for a, b in runs) and (True, True) in runs:
                good.append((ines, marlin))
    return rules, good

if __name__ == "__main__":
    print("lights in the plan   rules tried   rules that work")
    for lights in range(1, 11):
        rules, good = try_all_rules(lights)
        print(f"{lights:18} {rules:13,} {len(good):17}")
        assert not good
    rules, good = try_all_rules(3, silence_means_no=False)
    print(f"3 lights, and pulling without any light is allowed: {len(good)} of {rules} rules works:")
    for ines, marlin in good:
        print("  the Inês pulls after 0, 1 lights:", *ines, "| the Marlin after 0, 1, 2:", *marlin)
