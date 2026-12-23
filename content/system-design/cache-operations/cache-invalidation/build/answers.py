"""Answers to the exercises that have a program. Run: python3 answers.py 1"""
import sys
import step1, step3, step4

def answer1():
    """Delete before AND after the commit."""
    for writer in (["commit", "delete"], ["delete", "commit"], ["delete", "commit", "delete"]):
        for copy in (59, None):
            ends = [step1.play(o, copy) for o in step1.orders(writer, step1.READER)]
            print(f"{', '.join(writer):24} {'old copy there' if copy else 'no copy yet':15} {ends.count(False)} of {len(ends)} wrong")

def answer3():
    """The follower saves its position first and deletes afterwards. It dies after 250 deletes."""
    db, cache = step4.shop()
    db.execute("UPDATE product SET price = 49"); db.commit()
    done = 0
    for run in range(2):
        while True:
            at = db.execute("SELECT position FROM follower").fetchone()[0]
            rows = db.execute("SELECT position, id FROM log WHERE position > ? ORDER BY position LIMIT 100", (at,)).fetchall()
            if not rows: break
            db.execute("UPDATE follower SET position = ?", (rows[-1][0],)); db.commit()
            for position, id in rows[:50] if run == 0 and done == 200 else rows:
                cache.pop(id, None); done += 1
            if run == 0 and done == 250: break
    print(done, "deletes done,", step4.wrong(db, cache), "copies stay wrong")

def answer4():
    """When does a loader note the numbers of the tags: before or after it asks the database?"""
    for early in (True, False):
        price, cache = 59, step3.TagCache()
        if early: noted = cache.numbers(["product:88121"])
        value = price                                         # the loader reads 59
        price = 49; cache.purge("product:88121")              # change and purge fall in between
        if not early: noted = cache.numbers(["product:88121"])
        cache.put("card", value, noted)
        print(f"numbers noted {'before' if early else 'after'} the query: the cache answers {cache.get('card')}, the price is {price}")

if __name__ == "__main__":
    globals()["answer" + sys.argv[1]]()
