"""The house: one program, one front door. Each room keeps its tables in a file of its own."""
import os, sqlite3


def open_house(folder, rooms=("stock", "orders", "shipping")):
    from importlib import import_module
    db = sqlite3.connect(os.path.join(folder, "house.db"), isolation_level=None)
    for room in rooms:
        db.execute(f"ATTACH ? AS {room}", (os.path.join(folder, room + ".db"),))
        import_module("shop." + room).build(db)
    return db
