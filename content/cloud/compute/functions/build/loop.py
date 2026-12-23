import collections, sys, threading, time
import step3

DEEP = int(sys.argv[1]) if len(sys.argv) > 1 else None          # the cure: a number that travels along

service, started = step3.Service(limit=20), time.perf_counter()
born, refused, children = collections.Counter(), collections.Counter(), []

def page(generation):                                           # reads a page, calls itself for 2 links
    if service.call({"order": generation, "ms": 60})["how"] == "429":
        refused[generation] += 1
        return
    born[generation] += 1
    if DEEP is not None and generation >= DEEP:
        return
    if time.perf_counter() - started < 3:                       # we pull the plug after 3 s
        for link in range(2):
            t = threading.Thread(target=page, args=(generation + 1,))
            children.append(t)
            t.start()

page(0)
for t in children: t.join()                                     # the list grows while we wait
print("calls per generation:", [born[g] for g in range(6)])
print("first refusal in generation:", min(refused, default="none"))
print("ended by itself:", time.perf_counter() - started < 3)
service.stop()
