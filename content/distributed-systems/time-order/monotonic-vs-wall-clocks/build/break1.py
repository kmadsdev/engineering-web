# Break it: a login that ends after 30 minutes is kept in a file, with its end as a reading of the counter.
import json, os, tempfile
from step4 import Machine

DAY, LIMIT = 86_400_000, 30 * 60_000
folder = tempfile.TemporaryDirectory()
path = os.path.join(folder.name, "login.json")

def left(form, m): return json.load(open(path))[form] - getattr(m, form)()

for old, new in ((40 * DAY, 60_000), (60_000, 40 * DAY)):
    m = Machine(wall=100 * DAY, mono=old)
    json.dump({"mono": m.mono() + LIMIT, "wall": m.wall() + LIMIT}, open(path, "w"))
    m = Machine(wall=m.wall() + 60_000, mono=new)         # a minute later another start, or another machine
    print(f"counter was at {old / DAY:7.4f} days, is at {new / DAY:7.4f}:  "
          f"login lives {left('mono', m) / 60_000:10,.0f} min by mono, {left('wall', m) / 60_000:3,.0f} min by wall")
