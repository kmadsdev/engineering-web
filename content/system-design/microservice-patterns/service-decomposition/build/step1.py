# Step 1: the paper on the wall. Who walked to whose bench in one week?  Run: python3 step1.py
WALKS = [("saw", "train paint", 30), ("train paint", "wheels", 90),             # 30 trains, 4 moves each
         ("carving", "face paint", 20), ("face paint", "strings", 20), ("strings", "sewing", 40),    # 20 puppets
         ("train paint", "paint store", 10), ("face paint", "paint store", 10),
         ("strings", "wheels", 15)]                                             # the screws stand at the wheels

HANNE = {"train paint", "face paint", "sewing", "paint store"}                  # by craft: these move across
ABDOU = {"carving", "face paint", "strings", "sewing"}                          # by toy: the puppets move across

def crossing(walks, moved):
    return sum(n for a, b, n in walks if (a in moved) != (b in moved))

if __name__ == "__main__":
    total = sum(n for _, _, n in WALKS)
    for name, moved in (("Hanne, by craft", HANNE), ("Abdou, by toy  ", ABDOU)):
        n = crossing(WALKS, moved)
        print(f"{name}: {n:3} of {total} walks cross the street, {n * 6 / 60:4.1f} hours a week")
