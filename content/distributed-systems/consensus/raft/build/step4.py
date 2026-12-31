# Step 4: cut the leader off in the middle of entry 81, and watch.
from step3 import cluster, show

net, (s1, s2, s3, s4, s5) = cluster()
net.cut("S1", "S4", "S5")
s1.propose("ana -100")                                # reaches S2 and S3 ...
net.cut("S1", "S2", "S3")                             # ... and now S1 is alone
net.run(1)
s3.wait(189)                                          # the timers of the page: 190 and 160 ms
s4.wait(159)
net.run(100)
s1.propose("paul -50")                                # S1 still takes itself for the leader
net.run(345)
show(net)
print("        S1 is connected again")
net.heal()
net.run(400)
show(net)
assert all(s.log[81:] == [(7, "ana -100"), (9, "no-op")] for s in net.servers.values())
