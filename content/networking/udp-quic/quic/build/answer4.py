# Exercise 4: early requests can arrive twice. Run: python3 answer4.py
EARLY = {("GET", "/visas")}                             # addresses that somebody has looked at, not methods

def server(careful):
    paid = 0
    def handle(request, early):
        nonlocal paid
        method, _, rest = request.partition(" ")
        if careful and early and (method, rest) not in EARLY: return "425 Too Early"
        if method == "POST" and rest == "/pay/500": paid += 500; return f"200 paid, {paid} in all"
        if method == "GET" and rest == "/visas": return "200 the rules for visas"
        if method == "GET" and rest == "/unsubscribe": return "200 unsubscribed"
        return "404"
    return handle

assert server(True)("GET /unsubscribe", True) == "425 Too Early"
for careful in (False, True):
    handle = server(careful)
    print("careful" if careful else "careless")
    for request in ("GET /visas", "GET /unsubscribe", "POST /pay/500"):
        print(f"  {request:16} early        ", handle(request, True))
        print(f"  {request:16} early, copied", handle(request, True))
    if careful: print("  POST /pay/500    after the handshake", handle("POST /pay/500", False))
