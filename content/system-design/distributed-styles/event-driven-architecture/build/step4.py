# Step 4: a map of all readers, made from the bookmarks. Nobody has to be asked.
import glob, json, os
import step1
from step2 import publish, read, readers
from step3 import fraud

def the_map():
    end = len(read(0))
    print(f"   {'reader':<13}{'team':<11}{'reads':<13}{'next':>4}{'behind':>8}")
    for path in sorted(glob.glob(os.path.join(step1.FOLDER, "*.bookmark"))):
        with open(path) as f:
            mark = json.load(f)
        name = os.path.basename(path)[:-len(".bookmark")]
        print(f"   {name:<13}{mark['team']:<11}{mark['wants'][0]:<13}{mark['next']:>4}{end - mark['next']:>8}")

def why(order):
    number = next(n for n, event in read(0) if event["data"]["order"] == order)
    print(f"   order {order} is event {number}")
    for reader in readers + [fraud]:
        print(f"   {reader.name:<13}{'has passed it' if reader.bookmark() > number else 'NOT YET, stands at ' + str(reader.bookmark())}")

if __name__ == "__main__":
    import contextlib, io
    with contextlib.redirect_stdout(io.StringIO()):       # the readers work quietly here
        for order in range(8412905, 8412911):
            publish("OrderPlaced", order, customer=88213, cents=7900)
            for reader in readers + [fraud]:
                if reader.name != "warehouse" or order < 8412907:
                    reader.run()
    print("Who reads what?")
    the_map()
    print("Why was order 8412907 not sent?")
    why(8412907)
