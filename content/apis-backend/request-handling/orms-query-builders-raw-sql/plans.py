"""One join, two table sizes, two settings, 20 new samples each: which way does PostgreSQL take? Run it alone: python3 plans.py"""
import re, statistics
from pg import SHOP, Server
server = Server()
server.script(SHOP + "CREATE TABLE few AS SELECT * FROM customers WHERE id % 10 = 1; ALTER TABLE few ADD PRIMARY KEY (id); VACUUM ANALYZE few;")
db = server.connect()
print("customers  random_page_cost   guessed open orders   Hash Join, reads all    Nested Loop, index")
for table, cost in (("few", 4), ("few", 1.1), ("customers", 4)):
    db.run(f"SET random_page_cost = {cost}")     # what the planner believes a jump on the disk costs
    guesses, times = [], {"Hash Join": [], "Nested Loop": []}
    for _ in range(20):
        db.run("ANALYZE orders")                 # looks at 30,000 of the 100,000 orders, others each time
        for _ in range(3):
            plan = "\n".join(line for (line,) in db.run("EXPLAIN (ANALYZE) SELECT o.id, c.name FROM orders o "
                             f"JOIN {table} c ON c.id = o.customer_id WHERE o.status = 'open' ORDER BY o.id"))
        guesses.append(int(re.search(r"Scan using \w+ on orders o .*?rows=(\d+)", plan).group(1)))
        times[re.search(r"Hash Join|Nested Loop", plan).group()].append(float(re.search(r"Execution Time: ([\d.]+)", plan).group(1)))
    cells = [f"{len(t):2} times, {statistics.median(t):.2f} ms" if t else " 0 times" for t in times.values()]
    print(f"{'20,000' if table == 'few' else '200,000':>9} {cost:>17} {min(guesses):>14} to {max(guesses):3}   {cells[0]:22}  {cells[1]}")
