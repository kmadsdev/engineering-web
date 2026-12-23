# The database adds the missing line by itself. Run: python3 step4.py
from pg import Postgres, SETUP, POLICY

def show(title, answer): print(f"-- {title}\n{answer}\n")

with Postgres() as db:
    db.connect("admin")(SETUP + POLICY)
    app = db.connect("folha_app")
    show("1. nobody has said for whom", app("SELECT * FROM invoices;"))
    app("BEGIN; SET LOCAL app.tenant = '4711';")
    show("2. Astoria asks, and the programmer forgot the WHERE", app("SELECT * FROM invoices;"))
    show("3. Astoria asks for 90210", app("SELECT * FROM invoices WHERE id = 90210;"))
    show("4. the plan of request 3", app("EXPLAIN (COSTS OFF) SELECT * FROM invoices WHERE id = 90210;"))
    show("5. Astoria writes an invoice for tenant 12", app("INSERT INTO invoices VALUES (12, 90212, 'nobody', 1);"))
