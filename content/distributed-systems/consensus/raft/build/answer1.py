# Exercise 1: which groups still confirm an entry when one or two servers are cut off?
from step3 import cluster

for n in (3, 4, 5, 6):
    for lonely in (1, 2):
        net, s = cluster(n, quiet=True)
        for server in s[-lonely:]:
            net.cut(server.name, *net.servers)
        s[0].propose("ana -100")
        net.run(60)
        print(f"{n} servers, {lonely} cut off: {'confirmed' if s[0].commit == 81 else 'waits'}")
