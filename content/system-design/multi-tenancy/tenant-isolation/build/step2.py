# The same request through three designs, right and with three bugs. Run: python3 step2.py
import sqlite3
ROWS = [(12, 90210, "Mar Azul Travel", 14400), (4711, 31007, "Lopes Wedding", 5200)]
COLS = "(tenant_id INT, id INT, customer TEXT, euros INT)"

pool = sqlite3.connect(":memory:")                           # one database, one table for all
pool.execute("CREATE TABLE invoices " + COLS)
bridge = sqlite3.connect(":memory:")                         # one database, a table for each tenant
silo = {t: sqlite3.connect(":memory:") for t in (12, 4711)}  # a database for each tenant
for row in ROWS:
    bridge.execute(f"CREATE TABLE t{row[0]}_invoices " + COLS)
    silo[row[0]].execute("CREATE TABLE invoices " + COLS)
    for db, table in (pool, "invoices"), (bridge, f"t{row[0]}_invoices"), (silo[row[0]], "invoices"):
        db.execute(f"INSERT INTO {table} VALUES (?, ?, ?, ?)", row)

def find(design, tenant, number, where=True):
    db = {"pool": pool, "bridge": bridge, "silo": silo[tenant]}[design]
    table = f"t{int(tenant)}_invoices" if design == "bridge" else "invoices"
    rule = f" AND tenant_id = {int(tenant)}" if where else ""
    return db.execute(f"SELECT customer FROM {table} WHERE id = ?{rule}", (number,)).fetchone()

def cached(cache, design, tenant, number):                   # the key names the invoice, but not the tenant
    if number not in cache:
        cache[number] = find(design, tenant, number)
    return cache[number]

if __name__ == "__main__":
    print(f"{'':8}{'no bug':12}{'no WHERE':12}{'tenant from request':22}cache key without tenant")
    for design in "pool", "bridge", "silo":
        cache = {}
        cached(cache, design, 12, 90210)                         # Bellevue looks at its own invoice first
        answers = [find(design, 4711, 90210), find(design, 4711, 90210, where=False),
                   find(design, 12, 90210),                      # Astoria's request says "I'm tenant 12"
                   cached(cache, design, 4711, 90210)]
        words = ["LEAK" if a else "nothing" for a in answers]
        print(f"{design:8}{words[0]:12}{words[1]:12}{words[2]:22}{words[3]}")
