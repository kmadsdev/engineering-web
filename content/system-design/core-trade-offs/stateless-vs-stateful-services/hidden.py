# State that nobody meant to keep: one dictionary, used again for each request. Run: python3 hidden.py
def serve(shared):
    box = {}
    def request(cookie):                        # what a web server hands to the program
        env = box if shared else {}
        env.clear(); env.update(cookie=cookie, answer=None)
        return env
    def background(env):                        # a report from request 1 that's finished late
        who = env["cookie"]                     # reads the cookie ...
        yield
        if who: env["answer"] = f"you are {who}"                        # ... and writes the answer's cookie
        yield
    first = request(None)                       # 1: somebody who isn't logged in
    late = background(first)
    request("nadia")                            # 2: Nadia. The background work starts now
    next(late)
    third = request("joel")                     # 3: Joel. The background work ends now
    next(late)
    return third["answer"]

print("one dictionary for all requests: Joel's browser is told:", serve(shared=True))
print("a new one for each request:      Joel's browser is told:", serve(shared=False))
