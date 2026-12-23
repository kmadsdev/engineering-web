"""Step 3: behind the seal. Badge, slip number, sign on the wall, and the clock of the bill.
Run: python3 step3.py"""
import itertools, threading
from urllib.parse import parse_qs
from step2 import serve, send

RIGHTS = {"stage-manager": {"RunInstances", "TerminateInstances"}}
QUOTA, VCPU, PRICE = 40, 4, 0.192                       # vCPUs per account, per machine, dollars per hour
running, tokens, lock, number = {}, {}, threading.Lock(), itertools.count(1)   # machine -> hour it started, slip number -> (slip, answer)
clock, bill = [18.0], [0.0]                             # the hour of day, and what is owed so far

def answer(badge, body):
    form = {k: v[0] for k, v in parse_qs(body).items()}
    action = form["Action"]
    if action not in RIGHTS[badge]: return 403, f"UnauthorizedOperation: {badge} may not {action}"
    with lock:                                          # check and entry are one step
        if action == "TerminateInstances":
            for name in form["Ids"].split(","):
                if name in running: bill[0] += (clock[0] - running.pop(name)) * PRICE
            return 200, f"{len(running)} left"
        token = form.get("ClientToken")
        if token in tokens:
            old, reply = tokens[token]
            return (200, reply) if old == body else (400, "IdempotentParameterMismatch")
        n = int(form["Count"])
        if (len(running) + n) * VCPU > QUOTA:
            return 400, f"VcpuLimitExceeded: {len(running) * VCPU} in use, {n * VCPU} asked, {QUOTA} allowed"
        names = [f"i-{next(number)}" for _ in range(n)]
        for name in names: running[name] = clock[0]
        reply = ",".join(names)
        if token: tokens[token] = (body, reply)
        return 200, reply

if __name__ == "__main__":
    port = serve(answer).server_port
    order = "Action=RunInstances&Count=6&ClientToken=premiere-lamps-1"
    print("six machines      ", *send(port, order))
    print("the same slip     ", *send(port, order), "-> running:", len(running))
    print("same number, 7    ", *send(port, order.replace("=6", "=7")))
    print("five more         ", *send(port, "Action=RunInstances&Count=5"))
    print("empty the bucket  ", *send(port, "Action=DeleteBucket"))
    clock[0] = 23.0
    print("23:00, four back  ", *send(port, "Action=TerminateInstances&Ids=i-1,i-2,i-3,i-4"))
    clock[0] = 23.0 + 48
    print("two days later    ", *send(port, "Action=TerminateInstances&Ids=i-5,i-6"))
    evening, forgotten = 6 * 5 * PRICE, 2 * 48 * PRICE
    assert abs(bill[0] - evening - forgotten) < 1e-9
    print(f"bill ${bill[0]:.2f} = evening ${evening:.2f} + forgotten ${forgotten:.2f}")
