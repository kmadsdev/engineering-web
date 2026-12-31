# Step 5: small calls. Eskil lays one brick at a time, the board is full, and Malik walks with a barrow for ten.
# Run: python3 step5.py
ROOM, BARROW, MORE = 30, 10, 60


def shift(oda_waits, malik_waits):
    lying, edge_room, calls, trips, ground = ROOM, 0, 0, [], MORE
    while ground:
        lying -= 1                                      # Eskil lays one
        free = ROOM - lying
        if free - edge_room >= (min(BARROW, ROOM // 2) if oda_waits else 1):
            edge_room, calls = free, calls + 1          # Oda calls "Room for ...!"
        load = min(edge_room, BARROW, ground)
        if load >= (min(BARROW, ROOM // 2, ground) if malik_waits else 1):
            trips.append(load)
            lying, edge_room, ground = lying + load, edge_room - load, ground - load
    return calls, trips


if __name__ == "__main__":
    print("who waits     calls   trips   bricks per trip")
    for name, oda, malik in (("nobody", False, False), ("Oda", True, False), ("Malik", False, True), ("both", True, True)):
        calls, trips = shift(oda, malik)
        print(f"{name:12} {calls:6} {len(trips):7} {sum(trips) / len(trips):12.0f}")
        assert sum(trips) == MORE and (len(trips) == MORE) == (name == "nobody")
