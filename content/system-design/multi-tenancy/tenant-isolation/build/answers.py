# The answers to the exercises. Run: python3 answers.py cache | view | move
import sys
import step2
from pg import Postgres, SETUP, POLICY

def cache():
    def cached(cache, design, tenant, number):
        key = (tenant, number)                               # the tenant is part of the name
        if key not in cache: cache[key] = step2.find(design, tenant, number)
        return cache[key]
    for design in "pool", "bridge", "silo":
        store = {}
        print(design, "Bellevue:", cached(store, design, 12, 90210), "Astoria:", cached(store, design, 4711, 90210))

def view():
    with Postgres() as db:
        db.connect("admin")(SETUP + POLICY)
        owner, app = db.connect("folha_owner"), db.connect("folha_app")
        owner("ALTER TABLE invoices NO FORCE ROW LEVEL SECURITY; CREATE VIEW large AS SELECT * FROM invoices WHERE euros > 5000; GRANT SELECT ON large TO folha_app;")
        app("SET app.tenant = '4711';")
        print("view of the owner:"); print(app("SELECT * FROM large;"))
        owner("ALTER VIEW large SET (security_invoker = true);")
        print("security_invoker: "); print(app("SELECT * FROM large;"))

def move():
    with Postgres() as pool, Postgres() as silo:
        a, b = pool.connect("admin"), silo.connect("admin")
        a(SETUP + "RESET ROLE;"); b(SETUP + "DELETE FROM invoices; RESET ROLE;")
        proof = "SELECT count(*), sum(euros), md5(string_agg(i::text, ';' ORDER BY id)) FROM invoices i WHERE tenant_id = 12;"
        a(f"COPY (SELECT * FROM invoices WHERE tenant_id = 12) TO '{pool.home}/12.copy';")
        b(f"COPY invoices FROM '{pool.home}/12.copy';")
        print("pool:", a(proof)); print("silo:", b(proof))
        assert a(proof) == b(proof)
        a("DELETE FROM invoices WHERE tenant_id = 12;")
        print("left in the pool:", a("SELECT count(*) FROM invoices WHERE tenant_id = 12;"))

{"cache": cache, "view": view, "move": move}[sys.argv[1]]()
