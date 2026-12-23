# Break it: checkout is released with a new name for a field, stock isn't. Run: python3 rename.py
import tempfile
from hall import Hall

with tempfile.TemporaryDirectory() as folder:
    hall = Hall(folder)
    print("old checkout, old stock:", hall.call("stock", "/reserve", 1, {"item": "kettle", "quantity": 1}))
    print("new checkout, old stock:", hall.call("stock", "/reserve", 2, {"item": "kettle", "count": 1}))
    print("the same order again:   ", hall.call("stock", "/reserve", 2, {"item": "kettle", "quantity": 1}))
    print("both names for a while: ", hall.call("stock", "/reserve", 3, {"item": "kettle", "count": 1, "quantity": 1}))
    hall.show()
    hall.end()
