# Two ways to lose events with a reader of the log: a slot that was dropped, a slot that fell too far behind. Run: python3 slots.py
import pg

home = pg.start("wal_level=logical", "max_slot_wal_keep_size=64MB", "min_wal_size=32MB", "max_wal_size=48MB", "autovacuum=off")
db = pg.Conn(home)
db.q("CREATE TABLE outbox (id bigint PRIMARY KEY, what text)")
make = lambda name: db.q(f"SELECT pg_create_logical_replication_slot('{name}', 'test_decoding')")
event = lambda n: db.q(f"INSERT INTO outbox VALUES ({n}, 'created')")
def read(name):
    return [int(r[0].split("id[bigint]:")[1].split()[0]) for r in db.q(f"SELECT data FROM pg_logical_slot_get_changes('{name}', NULL, NULL)") if "INSERT" in r[0]]

make("relay"); event(7001)
got = read("relay")
print("The relay reads", got)
db.q("SELECT pg_drop_replication_slot('relay')"); event(7002)
print("The slot is dropped. Order 7002 comes. Somebody makes a new slot with the same name")
make("relay"); event(7003)
got += read("relay")
print("The relay has read", got, "and no error was reported")
there = [int(i) for i, in db.q("SELECT id FROM outbox ORDER BY id")]
print("The table still knows better:", sorted(set(there) - set(got)), "is missing\n")

print("A relay that stands still, with max_slot_wal_keep_size = 64 MB, segments of 16 MB")
for n in range(1, 8):
    event(7003 + n); db.q("SELECT pg_switch_wal()"); db.q("CHECKPOINT")
    status = db.q("SELECT wal_status, coalesce(invalidation_reason, '-'), coalesce(restart_lsn::text, '-') FROM pg_replication_slots")[0]
    print(f"   {n} segments later: {status[0]:10} {status[1]}")
try:
    read("relay")
except RuntimeError as error:
    print("  ", str(error).splitlines()[0])
