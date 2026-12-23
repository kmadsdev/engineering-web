# Order 8001 at Maré, computed from the set values of the page. Run: python3 order_trace.py [good|late|silent] [span]
# good: every service answers. late: payments charges, but its first answer is lost. silent: payments never answers.
import hashlib, json, sys
CPU, COMMIT, STOCK, PAY, KNOWN = 20, 5, 20, 160, 18        # ms: own work, one commit, stock, bank call, a key that is known already
TRY, STEP, WAY = 250, 800, 0.25                            # ms: limit of one attempt, limit of the whole payment step, one way of a call
PAUSES = (60, 120)                                         # ms: random pauses, drawn from 0-100 and 0-200, fixed here

def run(mode):                                             # a span: who measured it, what, from, how long, number of its parent, depth
    t, spans = 0, [["web", "POST /buy to checkout", -WAY, None, None, 0], ["checkout", "POST /buy", 0, None, 0, 1]]   # t = 0: checkout has the order
    def own(what, ms):
        nonlocal t
        spans.append(["checkout", what, t, ms, 1, 2]); t += ms
    def call(who, path, patience, takes=None):             # the caller's span, and below it the span of the service itself, if it ever sends one
        nonlocal t
        lost = takes is None or (mode == "late" and takes == PAY); ms = patience if lost else takes
        spans.append(["checkout", f"{path} to {who}" + ", no answer" * lost, t, ms, 1, 2])
        if takes: spans.append([who, path, t + WAY, takes - 2 * WAY, len(spans) - 1, 3])
        t += ms
    own("check cart and prices", CPU); own("commit PENDING", COMMIT); call("stock", "POST /reserve", TRY, STOCK)
    start, state = t, "PAID"
    if mode == "good": call("payments", "POST /charge", TRY, PAY)
    else:
        call("payments", "POST /charge", TRY, PAY if mode == "late" else None); own("pause", PAUSES[0])
        if mode == "late": call("payments", "POST /charge", TRY, KNOWN)
        else: call("payments", "POST /charge", TRY); own("pause", PAUSES[1]); call("payments", "POST /charge", min(TRY, STEP - (t - start))); state = "UNKNOWN"
    own(f"commit {state}" + (" and 3 notes" if state == "PAID" else ""), COMMIT)
    spans[0][3], spans[1][3] = t + 2 * WAY, t
    return spans, t, state

good, late, silent = (run(m)[1] for m in ("good", "late", "silent"))
assert good == 20 + 5 + 20 + 160 + 5 == 210
assert late == 20 + 5 + 20 + 250 + 60 + 18 + 5 == 378
assert silent == 20 + 5 + 20 + 800 + 5 == 850

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "good"
    spans, total, state = run(mode)
    trace = hashlib.sha256(b"order 8001").hexdigest()[:32]
    ident = lambda i: hashlib.sha256(f"span {i}".encode()).hexdigest()[:16]
    print(f"trace {trace}, order 8001, {mode}\nspan              measured by     from      ms  what")
    for i, (who, what, start, ms, parent, depth) in enumerate(spans): print(f"{ident(i)}  {who:11} {start:8.2f} {ms:7.2f}  {'  ' * depth}{what}")
    print(f"answer after {total} ms: {state}")
    if "span" in sys.argv:
        i, (_, _, start, ms, parent, _) = next((i, s) for i, s in enumerate(spans) if "no answer" in s[1])
        ns = lambda t: str((1798027200_000 + t) * 10**6)             # 23 December 2026, 12:00 UTC, in nanoseconds since 1970
        print(json.dumps({"traceId": trace, "spanId": ident(i), "parentSpanId": ident(parent), "name": "POST /charge", "kind": 3,
            "startTimeUnixNano": ns(start), "endTimeUnixNano": ns(start + ms), "status": {"code": 2},
            "attributes": [{"key": "order.id", "value": {"intValue": "8001"}}, {"key": "error.type", "value": {"stringValue": "timeout"}}]}, indent=1))
