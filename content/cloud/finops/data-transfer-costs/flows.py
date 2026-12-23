# Who sends between zones? Flow records joined with the list of subnets. Run: python3 flows.py
# The records are generated (seed 36) in the proportions of Marola's month, field names as in AWS flow logs.
import random, sqlite3
random.seed(36)
NET = {"a": 0, "b": 32, "c": 64}                                    # 10.40.0.0/19, .32.0/19, .64.0/19
PORT = {9092: ("Kafka", 900, 1/7), 8080: ("service calls", 800, .1), 5432: ("database replicas", 500, .01), 443: ("network balancer", 300, .1)}   # TB, share of the requests
db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE subnet(prefix TEXT, zone TEXT)")
db.execute('CREATE TABLE flow("interface-id" TEXT, srcaddr TEXT, dstaddr TEXT, srcport INT, dstport INT, bytes INT, "flow-direction" TEXT)')
db.executemany("INSERT INTO subnet VALUES (?,?)", [(f"10.40.{n + i}.", z) for z, n in NET.items() for i in range(32)])

def host(zone): return f"10.40.{NET[zone] + random.randrange(32)}.{random.randrange(4, 255)}"
def flow(client, server, port, size, asked):
    a, b, high = host(client), host(server), random.randrange(32768, 61000)          # the client's port is random
    for src, dst, sport, dport, part in (a, b, high, port, round(size * asked)), (b, a, port, high, size - round(size * asked)):
        for owner, way in (src, "egress"), (dst, "ingress"):          # both network cards write a record
            db.execute("INSERT INTO flow VALUES (?,?,?,?,?,?,?)", ("eni-" + owner, src, dst, sport, dport, part, way))

for port, (name, tb, asked) in PORT.items():
    parts = [random.random() for _ in range(1000)]
    for p in parts:
        size = round(p / sum(parts) * tb * 1e6)                       # 1 TB of the month = 1 MB here
        flow(*random.sample("abc", 2), port, size, asked)
        if port in (8080, 9092): flow(*[random.choice("abc")] * 2, port, size // 2, asked)   # stays at home

QUERY = """SELECT {what}, SUM(bytes) / 1e6 AS tb
FROM flow
JOIN subnet s ON s.prefix = rtrim(srcaddr, '0123456789')
JOIN subnet d ON d.prefix = rtrim(dstaddr, '0123456789')
WHERE s.zone <> d.zone {also}
GROUP BY 1 ORDER BY 2 DESC"""
one = """AND "flow-direction" = 'egress'"""
service = "MIN(srcport, dstport) AS port"
print(QUERY.format(what=service, also=one), "\n")
rows = db.execute(QUERY.format(what=service, also=one)).fetchall()
for port, tb in rows: print(f"port {port:<5}{tb:7.0f} TB  ${tb * 1000 * .02:>7,.0f}  {PORT[port][0]}")
right = sum(r[1] for r in rows)
wrong = sum(r[1] for r in db.execute(QUERY.format(what=service, also="")))
print(f"together  {right:7.0f} TB  ${right * 20:>7,.0f}\nwithout the filter on the direction: {wrong:,.0f} TB")
assert round(right) == 2500 and round(wrong) == 5000
seen = {p: tb for p, tb in db.execute(QUERY.format(what="dstport", also=one)) if p in PORT}
print(f"by dstport alone the four services would show {sum(seen.values()):,.0f} TB of {right:,.0f}")
