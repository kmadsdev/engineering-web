# Step 0: a list, a bookmark and a stock. The crash is an exception between the work and the tick.
log = [7001, 7002]
shop = {"bookmark": 0, "kettles": 42}

def member(dies_at=None):
    for order in log[shop["bookmark"]:]:
        shop["kettles"] -= 1                         # the work
        if order == dies_at:
            raise RuntimeError(f"dead after the work for {order}")
        shop["bookmark"] += 1                        # the tick

try:
    member(dies_at=7001)
except RuntimeError as crash:
    print(crash, shop)
member()                                             # somebody else goes on at the bookmark
print("two orders later:", shop)
