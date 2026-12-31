# A debit is committed, the server dies, and a copy that was a moment behind takes over. What does it say about the debit?
# Needs PostgreSQL 13 or later, and commit.py in the same folder. Run: python3 failover.py
import subprocess
import time
import commit
from commit import psql, status

DEBIT = "BEGIN; UPDATE account SET balance = balance - 100 WHERE id = {}; SELECT pg_current_xact_id(); COMMIT;"

def debit(port, account):                    # returns the number of the transaction
    return psql(port, DEBIT.format(account))[0].strip()

def balance(port):
    return psql(port, "SELECT balance FROM account WHERE id = 7")[0].strip()

if __name__ == "__main__":
    home = commit.begin()
    subprocess.run(["pg_basebackup", "-D", f"{home}/copy", "-h", home, "-p", "1", "-U", "postgres", "-R"], check=True)
    commit.start("copy", 3)
    psql(3, "ALTER SYSTEM SET primary_conninfo = ''")        # the copy stops hearing the old server
    psql(3, "SELECT pg_reload_conf()")
    end = time.monotonic() + 10
    while psql(1, "SELECT count(*) FROM pg_stat_replication")[0].strip() != "0" and time.monotonic() < end:
        time.sleep(0.05)
    number = debit(1, 7)
    print(f"old server:  {number} is {status(number)}, balance of account 7: {balance(1)}")
    subprocess.run(["pg_ctl", "-D", f"{home}/data", "-m", "immediate", "stop"], check=True, stdout=subprocess.DEVNULL)
    subprocess.run(["pg_ctl", "-D", f"{home}/copy", "-w", "promote"], check=True, stdout=subprocess.DEVNULL)
    print(f"the copy:    {status(number, 3)}, balance {balance(3)}")
    other = debit(3, 8)
    print(f"then somebody debits account 8, and that transaction gets the number {other}")
    print(f"the copy:    {number} is {status(number, 3)}, balance of account 7: {balance(3)}")
    assert (other, status(number, 3), balance(3)) == (number, "committed", "500")
