# The burglar in the test suite: runs on every build. Run: python3 step6.py | python3 step6.py friday
import sys
from pg import Postgres, SETUP, POLICY

TABLES = """SELECT c.relname FROM pg_class c JOIN pg_attribute a ON a.attrelid = c.oid AND a.attname = 'tenant_id'
  WHERE c.relkind IN ('r', 'p')"""
UNLOCKED = TABLES + """ AND NOT (c.relrowsecurity AND c.relforcerowsecurity
  AND EXISTS (SELECT 1 FROM pg_policy p WHERE p.polrelid = c.oid)) ORDER BY 1;"""
STRONG = "SELECT rolname FROM pg_roles WHERE rolname = 'folha_app' AND (rolsuper OR rolbypassrls);"

with Postgres() as db:
    admin = db.connect("admin"); admin(SETUP + POLICY)
    if "friday" in sys.argv:                                 # a new feature, written in a hurry
        admin("""CREATE TABLE notes (tenant_id bigint, text text); GRANT SELECT ON notes TO folha_app;
                 INSERT INTO notes VALUES (12, 'Bellevue is for sale');""")
    checks = [("every table with a tenant_id is locked", admin(UNLOCKED)), ("the app's role can't skip policies", admin("RESET ROLE;" + STRONG))]
    app = db.connect("folha_app")
    for table in admin(TABLES + " ORDER BY 1;").split("\n"):
        app("BEGIN; SET LOCAL app.tenant = '4711';")         # Astoria tries to read everything
        checks.append((f"Astoria sees no foreign row in {table}", app(f"SELECT * FROM {table} WHERE tenant_id <> 4711;")))
        app("ROLLBACK;")
    for name, found in checks:
        print(f"ok    {name}" if found == "(nothing)" else f"FAIL  {name}: {found}")
    print("build", "passes" if all(found == "(nothing)" for _, found in checks) else "stopped")
