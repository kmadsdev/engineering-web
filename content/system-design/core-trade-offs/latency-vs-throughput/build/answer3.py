# Exercise 3: one bad row among 25. Run: python3 answer3.py
tries = 0
def write(rows):                               # a database that takes all rows or none
    global tries; tries += 1
    if 17 in rows: raise ValueError("bad row in this batch")

def save(rows):
    try: write(rows)
    except ValueError:
        if len(rows) == 1: print("put aside:", rows[0]); return
        half = len(rows) // 2
        save(rows[:half]); save(rows[half:])

save(list(range(1, 26)))
print("tries:", tries)
