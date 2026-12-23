# Step 1: a price on every arrow. One box of the theater is one gigabyte of a cloud.
PRICE = {"van": .045, "doors": .01 + .01, "gate": .09, "in": 0}   # dollars per box

season = [("cellar to hall A", "van", 40 * 100),                  # boxes a day x days
          ("hall A to Bruno and back", "doors", 50 * 4 * 100),
          ("out to the stage", "gate", 40 * 100),
          ("back from the stage", "in", 40 * 100)]

def bill(arrows):
    return [(name, units, units * PRICE[kind]) for name, kind, units in arrows]

if __name__ == "__main__":
    for name, units, cost in bill(season):
        print(f"{name:<26}{units:>7,} boxes  ${cost:>4.0f}")
    print(f"{'the season':<40} ${sum(row[2] for row in bill(season)):>4.0f}")
    hat = PRICE["van"] + PRICE["doors"] + PRICE["gate"]
    print(f"one hat, cellar to stage: {hat * 100:.1f} cents")
    assert round(hat, 3) == .155
