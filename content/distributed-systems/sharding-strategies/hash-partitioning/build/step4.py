# Step 4: hash tags. Only the text between the first { and the next } goes into the hash.
import step1, step3
from step1 import SIX, crc16, node_of

def slot(key):
    start = key.find("{")
    if start >= 0:
        end = key.find("}", start + 1)
        if end > start + 1:                         # {} with nothing inside doesn't count
            key = key[start + 1:end]
    return crc16(key.encode()) % 16384

def together(*keys):                                # one change to several keys needs one slot
    return "OK" if len({slot(k) for k in keys}) == 1 else "CROSSSLOT"

if __name__ == "__main__":
    for key in ("cart:42", "cart:42:coupon", "cart:42:items", "cart:42:total",
                "{cart:42}:coupon", "{cart:42}:items", "{cart:42}:total", "foo{}{bar}", "foo{bar}{zap}"):
        print(f"{key:17} slot {slot(key):5}  node {node_of(slot(key), SIX)}")
    print("without tags:", together("cart:42", "cart:42:coupon", "cart:42:items"))
    print("with tags:   ", together("cart:42", "{cart:42}:coupon", "{cart:42}:items"))
    assert slot("foo{}{bar}") == step1.slot("foo{}{bar}") and slot("foo{bar}{zap}") == step1.slot("bar")
    wide = [node_of(slot("{shop}:cart:%d" % i), SIX) for i in range(1000)]
    print("1000 carts with the tag {shop}: carts per node", *[wide.count(n) for n in SIX])
