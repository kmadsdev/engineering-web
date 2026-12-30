# A payment server killed with SIGKILL at five points, then called again with the same key.
# Run: python3 crash_lab.py SOCKET_DIR   (a throwaway PostgreSQL 17; schema.sql in this folder)
import os, signal, subprocess, sys, time

SOCK, LEASE = sys.argv[1], 1.5                     # lease in seconds, short for the lab
HERE = os.path.dirname(os.path.abspath(__file__))
KEY, FP, ORDER, AMOUNT = "k1", "\\xab12", "ord_7Q2M9KX4", 12990

def sql(text, db="postgres"):
    r = subprocess.run(["psql", "-h", SOCK, "-XqAt", "-v", "ON_ERROR_STOP=1", db],
                       input=text, capture_output=True, text=True)
    if r.returncode: raise RuntimeError(r.stderr.strip())
    return r.stdout.strip()

def bank(ref, wait=True):                          # another process with its own database
    p = subprocess.Popen(["psql", "-h", SOCK, "-XqAt", "bank", "-c", "SELECT pg_sleep(0.2)", "-c",
        f"INSERT INTO transfer (ref, amount) VALUES ('{ref}', {AMOUNT}) ON CONFLICT DO NOTHING"],
        stdout=subprocess.DEVNULL, start_new_session=True)
    if wait: p.wait()

def die(): os.kill(os.getpid(), signal.SIGKILL)

def handle(crash=""):
    claim = f"""BEGIN;
      INSERT INTO idempotency_record (account_id, key, fingerprint, locked_until, payment_id)
        VALUES ('acct_1', '{KEY}', '{FP}', now() + interval '{LEASE} s', 'pay_{os.getpid()}')
        ON CONFLICT DO NOTHING;
      INSERT INTO payment SELECT payment_id, account_id, '{ORDER}', {AMOUNT}, 'EUR', 'pending'
        FROM idempotency_record WHERE account_id = 'acct_1' AND key = '{KEY}'
        ON CONFLICT (id) DO NOTHING RETURNING id;"""
    if crash == "A": sql(claim); die()             # the connection ends without COMMIT
    mine = sql(claim + "COMMIT;")
    attempt = 1
    if not mine:                                   # somebody was here before
        state, code, body, fp = sql(f"""SELECT state, status_code, response_body, fingerprint
          FROM idempotency_record WHERE account_id = 'acct_1' AND key = '{KEY}'""").split("|")
        if fp != FP: return "422 key used with another request"
        if state == "done": return f"{code} {body} (replayed)"
        took = sql(f"""UPDATE idempotency_record SET attempt = attempt + 1,
            locked_until = now() + interval '{LEASE} s' WHERE account_id = 'acct_1' AND key = '{KEY}'
            AND state = 'started' AND locked_until < now() RETURNING attempt""")
        if not took: return "409 still running"
        attempt = int(took)
    ref = sql(f"SELECT payment_id FROM idempotency_record WHERE key = '{KEY}'")
    if crash == "B": die()
    if crash == "C": bank(ref, wait=False); die()  # sent, and nobody listens to the answer
    bank(ref)
    if crash == "D": die()
    done = sql(f"""WITH fence AS (
        UPDATE idempotency_record SET state = 'done', status_code = 201, response_body = 'paid'
        WHERE account_id = 'acct_1' AND key = '{KEY}' AND state = 'started' AND attempt = {attempt}
        RETURNING payment_id)
      UPDATE payment SET status = 'paid' FROM fence WHERE id = fence.payment_id RETURNING 'ok'""")
    if crash == "E": die()
    return "201 paid" if done else "409 lost the lease"

if "bank" not in sql("SELECT datname FROM pg_database").split(): sql("CREATE DATABASE bank")
print("crash  record after    at bank  retry at once        retry after the lease  transfers")
for dedupes in (True, False):
    print(f"-- the bank {'recognizes' if dedupes else 'does not recognize'} a repeated reference")
    for point in "ABCDE":
        sql(open(os.path.join(HERE, "schema.sql")).read())
        sql(f"DROP TABLE IF EXISTS transfer; CREATE TABLE transfer (ref text {'UNIQUE' if dedupes else ''}, amount bigint)", "bank")
        if os.fork() == 0: handle(point); os._exit(0)
        os.wait()
        rec = sql("SELECT state || ', attempt ' || attempt FROM idempotency_record") or "none"
        at_bank = sql("SELECT count(*) FROM transfer", "bank")
        first = handle(); time.sleep(LEASE + 0.3); second = handle()
        n = sql("SELECT count(*) FROM transfer", "bank")
        print(f"{point}      {rec:<19} {at_bank}  {first:<20} {second:<22} {n}")
