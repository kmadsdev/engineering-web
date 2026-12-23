# The database as a wall: a role per module on a real PostgreSQL. Run: python3 grants.py   (needs PostgreSQL 17)
import os, shutil, subprocess, tempfile

ROOT = os.environ.get("PGROOT", "/opt/homebrew/opt/postgresql@17") + "/bin/"
home = tempfile.mkdtemp(prefix="pg", dir="/tmp")

def run(title, user, text):
    """prints each statement and below it what the server says"""
    answer = subprocess.run([ROOT + "psql", "-h", home, "-U", user, "-d", "postgres", "-qAt", "-a", "-v", "VERBOSITY=terse"], input=text.strip() + "\n",
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True).stdout
    if title:
        print(f"--- {title}\n{answer.strip()}")
    elif "ERROR" in answer:
        raise SystemExit(answer)

try:
    subprocess.run([ROOT + "initdb", "-D", home, "-U", "ada", "--locale=C", "-E", "UTF8"], check=True, capture_output=True)
    subprocess.run([ROOT + "pg_ctl", "-D", home, "-w", "-l", home + "/log", "-o", f"-c listen_addresses='' -k {home}", "start"], check=True, capture_output=True)
    run("a role and a schema per module", "ada", """
CREATE ROLE stock; CREATE ROLE orders; CREATE ROLE shipping;
CREATE SCHEMA AUTHORIZATION stock; CREATE SCHEMA AUTHORIZATION orders; CREATE SCHEMA AUTHORIZATION shipping;
CREATE ROLE mare LOGIN;
GRANT stock, orders, shipping TO mare WITH INHERIT FALSE, SET TRUE;""")
    run("", "ada", """
SET ROLE stock; CREATE TABLE stock.items (item text PRIMARY KEY, pieces int CHECK (pieces >= 0)); INSERT INTO stock.items VALUES ('key rack', 5), ('lamp', 9);
SET ROLE orders; CREATE TABLE orders.orders (order_no int PRIMARY KEY, item text);
SET ROLE shipping; CREATE TABLE shipping.parcels (order_no int PRIMARY KEY, address text);""")
    run("one transaction, three roles", "mare", """
BEGIN;
SET LOCAL ROLE stock;
UPDATE stock.items SET pieces = pieces - 1 WHERE item = 'key rack' RETURNING pieces;
SET LOCAL ROLE orders;
INSERT INTO orders.orders VALUES (6001, 'key rack');
SET LOCAL ROLE shipping;
INSERT INTO shipping.parcels VALUES (6001, 'Mill Lane 4');
COMMIT;""")
    run("shipping looks into the wardrobe of orders", "mare", """
SET ROLE shipping;
SELECT item, address FROM shipping.parcels JOIN orders.orders USING (order_no);""")
    run("a foreign key is a way through the wall", "ada", """
SET ROLE stock; GRANT USAGE ON SCHEMA stock TO orders; GRANT REFERENCES ON stock.items TO orders;
SET ROLE orders; ALTER TABLE orders.orders ADD FOREIGN KEY (item) REFERENCES stock.items;
SET ROLE stock; DELETE FROM stock.items WHERE item = 'key rack';""")
    run("not a wall against somebody who wants to get through", "mare", """
SET ROLE shipping;
SELECT current_user;
RESET ROLE; SET ROLE orders;
SELECT count(*) FROM orders.orders;""")
finally:
    subprocess.run([ROOT + "pg_ctl", "-D", home, "-m", "immediate", "stop"], capture_output=True)
    shutil.rmtree(home, ignore_errors=True)
