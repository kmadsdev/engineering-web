# Step 4: the order lies in a database, and two programs press a button at the same moment.
import os, sqlite3, sys, tempfile

how = sys.argv[1] if len(sys.argv) > 1 else ""
if how not in ("read", "where"): sys.exit("say read or where")

with tempfile.TemporaryDirectory() as folder:
    path = os.path.join(folder, "shop.db")
    website, counter = (sqlite3.connect(path, isolation_level=None) for _ in range(2))
    website.execute("CREATE TABLE orders (id INTEGER PRIMARY KEY, state TEXT NOT NULL)")
    website.execute("INSERT INTO orders VALUES (5018, 'packed')")
    done = []

    def look(program):
        return program.execute("SELECT state FROM orders WHERE id = 5018").fetchone()[0]

    if how == "read":                            # first look, then act, then write
        seen_w, seen_c = look(website), look(counter)
        print("website sees", seen_w, "| counter sees", seen_c)
        if seen_c == "packed":
            done.append("the parcel is on the van")
            counter.execute("UPDATE orders SET state = 'shipped' WHERE id = 5018")
        if seen_w == "packed":
            done.append("12.00 went back to Maelle")
            website.execute("UPDATE orders SET state = 'canceled' WHERE id = 5018")
    else:                                        # write under a condition, act only if a row changed
        move = "UPDATE orders SET state = ? WHERE id = 5018 AND state = 'packed'"
        rows_c = counter.execute(move, ("shipped",)).rowcount
        rows_w = website.execute(move, ("canceled",)).rowcount
        print("counter changed", rows_c, "row | website changed", rows_w)
        if rows_c: done.append("the parcel is on the van")
        if rows_w: done.append("12.00 went back to Maelle")
        else: print("website tells Maelle: too late to cancel, it is", look(website))
    print("state:", look(counter), "|", " AND ".join(done))
    website.close(); counter.close()
