# Step 3: the receiver writes the number down in the same transaction as its work.
from step1 import Dies, database
from step2 import new_world, place_order, relay

WAREHOUSE = """CREATE TABLE IF NOT EXISTS labels (order_id INTEGER);
               CREATE TABLE IF NOT EXISTS seen (number INTEGER PRIMARY KEY)"""

def receive(warehouse, number, careful=True):
    warehouse.execute("BEGIN IMMEDIATE")
    if careful:
        new = warehouse.execute("INSERT OR IGNORE INTO seen VALUES (?)", (number,)).rowcount
        if not new:
            warehouse.execute("COMMIT")
            return "known, nothing to do"
    warehouse.execute("INSERT INTO labels VALUES (?)", (number,))
    warehouse.execute("COMMIT")
    return "label printed"

if __name__ == "__main__":
    shop, broker = new_world("receiver")
    place_order(shop, 7001)
    try:
        relay(shop, broker, "after it has sent")
    except Dies:
        print("the relay died after it had sent 7001, and is started again")
    relay(shop, broker)
    copies = [n for (n,) in broker.execute("SELECT number FROM messages")]
    for careful in (False, True):
        warehouse = database(f"warehouse-{careful}.db", WAREHOUSE)
        for number in copies:
            print(f"  {'careful' if careful else 'careless'} receiver gets {number}:", receive(warehouse, number, careful))
        print("  labels in the end:", warehouse.execute("SELECT count(*) FROM labels").fetchone()[0])
