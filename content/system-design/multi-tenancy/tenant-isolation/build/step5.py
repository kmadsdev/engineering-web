# One connection, two customers, one after the other. Run: python3 step5.py session | transaction
import sys
from pg import Postgres, SETUP, POLICY
kind = sys.argv[1]

with Postgres() as db:
    db.connect("admin")(SETUP + POLICY)
    c7 = db.connect("folha_app")                             # connection 7 of the pool
    def step(who, sql):
        answer = c7(sql)
        print(f"{who:10}{sql}")
        if answer != "(nothing)": print("            " + answer.replace("\n", "\n            "))
    step("Bellevue", "BEGIN;")
    step("Bellevue", "SET app.tenant = '12';" if kind == "session" else "SET LOCAL app.tenant = '12';")
    step("Bellevue", "SELECT id, customer, euros FROM invoices;")
    step("Bellevue", "COMMIT;")
    print("          connection 7 goes back into the pool, and Astoria's request gets it")
    step("Astoria", "BEGIN;")                                # an old report, whose programmer forgot to set the tenant
    step("Astoria", "SELECT id, customer, euros FROM invoices;")
    step("Astoria", "ROLLBACK;")
