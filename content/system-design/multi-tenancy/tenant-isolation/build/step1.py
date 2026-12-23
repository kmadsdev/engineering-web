# The one line that is missing. Folha keeps the invoices of all its customers in one table. Run: python3 step1.py
import sqlite3
db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE invoices (tenant_id INT, id INT, customer TEXT, euros INT)")
db.executemany("INSERT INTO invoices VALUES (?, ?, ?, ?)", [
    (12,   90210, "Mar Azul Travel", 14400),      # tenant 12 is Hotel Bellevue
    (12,   90211, "Tennis Club",      2100),
    (4711, 31007, "Lopes Wedding",    5200)])     # tenant 4711 is Hotel Astoria

def right(tenant, number):
    return db.execute("SELECT * FROM invoices WHERE tenant_id = ? AND id = ?", (tenant, number)).fetchall()

def forgotten(tenant, number):
    return db.execute("SELECT * FROM invoices WHERE id = ?", (number,)).fetchall()

print("Astoria asks for 90210, right:    ", right(4711, 90210))
print("Astoria asks for 90210, forgotten:", forgotten(4711, 90210))
