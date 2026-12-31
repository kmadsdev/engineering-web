# Step 1: the old rule. Divide the number of the farm by the number of dairies. The rest is the dairy.
FOUR = ["agnes", "birch", "cobalt", "dahlia"]
FIVE = FOUR + ["ember"]


def old_rule(farm, dairies):
    return dairies[farm % len(dairies)]


if __name__ == "__main__":
    print("farm  with 4  with 5")
    for farm in range(1, 13):
        before, after = old_rule(farm, FOUR), old_rule(farm, FIVE)
        print(f"{farm:>4}  {before:7} {after:7}", "" if before == after else "moves")
    for farms in (12, 1_000_000):
        moved = sum(old_rule(f, FOUR) != old_rule(f, FIVE) for f in range(1, farms + 1))
        print(f"{moved:,} of {farms:,} farms move = {moved / farms:.0%}")
