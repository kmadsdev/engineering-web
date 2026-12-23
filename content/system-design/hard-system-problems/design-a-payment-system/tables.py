# The tables of a payment, and five commands, four of which the database refuses: python3 tables.py
import sqlite3
SQL = """
CREATE TABLE payment (
  id TEXT PRIMARY KEY, shop TEXT NOT NULL, idem_key TEXT NOT NULL,
  amount INTEGER NOT NULL CHECK (amount > 0), currency TEXT NOT NULL,
  captured INTEGER NOT NULL DEFAULT 0 CHECK (captured BETWEEN 0 AND amount),
  refunded INTEGER NOT NULL DEFAULT 0 CHECK (refunded BETWEEN 0 AND captured),
  UNIQUE (shop, idem_key));
CREATE TABLE attempt (
  number TEXT PRIMARY KEY, payment_id TEXT NOT NULL REFERENCES payment (id), bank TEXT NOT NULL,
  state TEXT NOT NULL CHECK (state IN ('sent', 'unknown', 'yes', 'no', 'canceled')), sent_at TEXT NOT NULL,
  unwanted INTEGER NOT NULL DEFAULT 0);
CREATE UNIQUE INDEX one_open_attempt ON attempt (payment_id) WHERE state IN ('sent', 'unknown', 'yes');
CREATE TABLE refund (
  number TEXT PRIMARY KEY, payment_id TEXT NOT NULL REFERENCES payment (id), amount INTEGER NOT NULL CHECK (amount > 0),
  state TEXT NOT NULL CHECK (state IN ('sent', 'unknown', 'yes', 'no')));
CREATE TABLE entry (
  payment_id TEXT NOT NULL REFERENCES payment (id), kind TEXT NOT NULL, account TEXT NOT NULL, cents INTEGER NOT NULL,
  UNIQUE (payment_id, kind, account));
"""
if __name__ == "__main__":
    db = sqlite3.connect(":memory:"); db.execute("PRAGMA foreign_keys = ON"); db.executescript(SQL)
    db.execute("INSERT INTO payment VALUES ('pay_88', 'flowers', '8412907-pay', 4290, 'EUR', 0, 0)")
    db.execute("INSERT INTO attempt (number, payment_id, bank, state, sent_at) VALUES ('8412907-1', 'pay_88', 'alder', 'unknown', '17:00:00')")
    def try_it(words, sql):
        try: db.execute(sql); print(f"{words:34} allowed")
        except sqlite3.IntegrityError as error: print(f"{words:34} {error}")
    second = "INSERT INTO attempt (number, payment_id, bank, state, sent_at) VALUES ('8412907-2', 'pay_88', 'birch', 'sent', '17:00:31')"
    try_it("the same key again", "INSERT INTO payment VALUES ('pay_89', 'flowers', '8412907-pay', 4290, 'EUR', 0, 0)")
    try_it("Birch while Alder is unknown", second)
    try_it("refund before the money is there", "UPDATE payment SET refunded = 100 WHERE id = 'pay_88'")
    db.execute("UPDATE attempt SET state = 'canceled' WHERE number = '8412907-1'")
    try_it("Birch after Alder is canceled", second)
    db.execute("UPDATE payment SET captured = 4290, refunded = 2000 WHERE id = 'pay_88'")
    try_it("refund 25.00 after 20.00 of 42.90", "UPDATE payment SET refunded = refunded + 2500 WHERE id = 'pay_88'")
