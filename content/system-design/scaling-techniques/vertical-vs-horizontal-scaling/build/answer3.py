# Exercise 3: "each mail address only once", on one database and on two. Run: python3 answer3.py
import sqlite3, zlib

def sign_up(databases, choose, orders):
    for customer, mail in orders:
        db = databases[choose(customer, mail) % len(databases)]
        try:
            db.execute("INSERT INTO customer VALUES (?, ?)", (customer, mail))
            print(f"  customer {customer} {mail}: accepted")
        except sqlite3.IntegrityError as error:
            print(f"  customer {customer} {mail}: refused, {error}")

def databases(count):
    fleet = [sqlite3.connect(":memory:") for _ in range(count)]
    for db in fleet:
        db.execute("CREATE TABLE customer (id INTEGER, mail TEXT UNIQUE)")
    return fleet

two = [(7001, "ines@example.com"), (7002, "ines@example.com")]
print("one database")
sign_up(databases(1), lambda customer, mail: 0, two)
print("two, divided by customer number")
sign_up(databases(2), lambda customer, mail: customer, two)
print("two, divided by mail address")
sign_up(databases(2), lambda customer, mail: zlib.crc32(mail.encode()), two)
