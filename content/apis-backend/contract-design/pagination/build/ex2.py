from step1 import add, db
from step2 import START, after

def before(place, take=10):                 # the nearest newer ones, then turned round
    rows = db.execute("""SELECT created_at, id FROM orders WHERE (created_at, id) > (?, ?)
                         ORDER BY created_at, id LIMIT ?""", (*place, take)).fetchall()
    return rows[::-1]

one = after(START); two = after(one[-1]); three = after(two[-1])
back = before(three[0])
print("page 3 begins with", three[0][1])
print("page before it:", *[id for _, id in back])
assert back == two
add(4731, 4733)
newer = [id for _, id in before(one[0])]
print("before page 1, after the coffee:", *newer)
assert newer == [4733, 4732, 4731]
