# Eight checks between two instances: groups remember, network ACLs don't.
# A model of the documented rules, not AWS's code. Run: python3 filters.py
# Flow: checkout 10.40.12.7:41822 to orders database 10.40.96.15:5432

class Interface:                       # security groups: allow rules plus memory
    def __init__(s, out, into, idle):
        s.rules, s.idle, s.seen = {"out": out, "in": into}, idle, {}
    def check(s, way, flow, port, syn, now):
        last = s.seen.get(flow)
        if last is not None and now - last <= s.idle:
            s.seen[flow] = now
            return "entry"
        s.seen.pop(flow, None)
        if syn and port in s.rules[way]:
            s.seen[flow] = now
            return "rule"
        return None

def acl(rules, port):                  # lowest number first, the first match decides
    for number, ports, verdict in sorted(rules):
        if port in ports:
            return f"rule {number}" if verdict else None
    return None                        # the last rule, *, denies

def send(name, frm, to, acl_out, acl_in, port, syn, now, flow="41822-5432"):
    checks = [("group out", frm.check("out", flow, port, syn, now)),
              ("acl out", acl(acl_out, port)), ("acl in", acl(acl_in, port))]
    path = []
    for where, why in checks + [("group in", None)]:
        if where == "group in":
            why = to.check("in", flow, port, syn, now)
        path.append(f"{where}: {why or 'DROP'}")
        if not why:
            break
    print(f"{now:>6} s {name:<9}", " | ".join(path))
    return bool(why)

ANY, PG, EPH = range(65536), range(5432, 5433), range(32768, 61000)
def night(title, idle, answers=EPH, times=(0,)):
    print(title)
    co, db = Interface(ANY, range(0), idle), Interface(range(0), PG, idle)
    for t in times:
        ok = send("SYN" if t == 0 else "query", co, db, [(100, ANY, 1)], [(100, PG, 1)], 5432, t == 0, t)
        ok and send("answer", db, co, [(100, answers, 1)], [(100, EPH, 1)], 41822, False, t)

night("1. everything right", 350)
night("2. subnet border answers only to Windows ports", 350, range(49152, 65536))
night("3. idle for 10 h, limit 432,000 s", 432000, times=(0, 36000))
night("4. idle for 10 h, limit 350 s", 350, times=(0, 36000))
night("5. a keepalive every 240 s, limit 350 s", 350, times=(0, 240, 480))
