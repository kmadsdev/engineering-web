"""Step 2: kill the program in the middle of an order, and look at what is left."""
import os, signal, subprocess, sys, tempfile
import step1 as shop

def in_pieces(db, product, cents):              # the same three calls, each one saved on its own
    shop.take_stock(db, product)
    order = shop.write_order(db, product)
    shop.take_payment(db, order, cents)

def die_after(name, place, path):               # runs in a process of its own, only to be killed
    work = getattr(shop, name)
    def last_act(*args):
        work(*args)
        os.kill(os.getpid(), signal.SIGKILL)
    setattr(shop, name, last_act)
    place(shop.connect(path), "stove", 4900)

if __name__ == "__main__" and len(sys.argv) == 4:
    die_after(sys.argv[1], {"together": shop.place_order, "pieces": in_pieces}[sys.argv[2]], sys.argv[3])
elif __name__ == "__main__":
    print("stoves, orders, payments. Before: (5, 0, 0)")
    print("killed after    one transaction    in pieces")
    for name in ("take_stock", "write_order", "take_payment"):
        left = []
        for way in ("together", "pieces"):
            with tempfile.TemporaryDirectory() as folder:
                path = os.path.join(folder, "shop.db")
                db = shop.connect(path)
                db.execute("INSERT INTO stock VALUES ('stove', 5)")
                child = subprocess.run([sys.executable, __file__, name, way, path])
                assert child.returncode == -signal.SIGKILL
                left.append(shop.count(db))
                db.close()
        print(f"{name:15} {str(left[0]):18} {left[1]}")
        assert left[0] == (5, 0, 0)
