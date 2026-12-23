# Step 1: three rooms, one transaction. Run: python3 step1.py [crash]
import os, subprocess, sys, tempfile
from shop import open_house, orders, shipping, stock

def show(db):
    print(f"   stock {stock.left(db, 'key rack')}   orders {orders.count(db)}   parcels {shipping.parcels(db)}")

if __name__ == "__main__":
    if sys.argv[1:2] == ["child"]:                       # this process dies in the middle of the order
        shipping.prepare = lambda *any: os._exit(1)
        orders.place(open_house(sys.argv[2]), 6001, "key rack", "Mill Lane 4")
    with tempfile.TemporaryDirectory() as folder:
        db = open_house(folder)
        print("before"); show(db)
        if sys.argv[1:] == ["crash"]:
            db.close()
            subprocess.run([sys.executable, __file__, "child", folder])
            db = open_house(folder)
            print("the program died between the order and the parcel. Started again:")
        else:
            print("order 6001:", orders.place(db, 6001, "key rack", "Mill Lane 4"))
        show(db)
        db.close()
