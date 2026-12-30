# Exercise 3: a client that forgets that it has just logged in. Run: python3 ex3.py
import step1
from step1 import GOOD, KEYS, ORDER, ask, start
from step2 import change_date, what_next

def forgetful(port, patience):                             # logs in again after every 401, without counting
    for request in range(1, patience + 1):
        status, _, _ = ask(port, "PATCH", ORDER, "key_duarte", '"8"', GOOD)
        if what_next(status) != "log in": return request, status
    return request, status

port = start()
del KEYS["key_duarte"]                                     # the shop's account was closed this morning
print("forgetful client: %d requests, the last one %d, still trying when we pulled the plug" % forgetful(port, 100))
print("step 2:           " + " -> ".join(change_date(port, ORDER, "key_duarte", '"8"', GOOD)))
