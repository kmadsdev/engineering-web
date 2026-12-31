"""Exercise 1: the drawer by hand."""
from step1 import Endpoint, text_hash

for host, port in [("db4", 5432), ("db1", 5440)]:
    print(host, port, " text", text_hash(host), " hash", hash(Endpoint(host, port)), " drawer", hash(Endpoint(host, port)) % 8)
assert text_hash("db4") == 100 * 961 + 98 * 31 + 52 == 99190
assert (31 * 99190 + 5432) % 8 == 2 and (31 * 99187 + 5440) % 8 == 5
