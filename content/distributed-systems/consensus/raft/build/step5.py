# Step 5: break it. Without the up-to-date rule a confirmed entry disappears.
from step3 import Server, cluster, show

for rule in (True, False):
    Server.CHECK_LOG = rule
    print("up-to-date rule", "on" if rule else "off")
    net, (s1, s2, s3, s4, s5) = cluster()
    for lonely in ("S4", "S5"):
        net.cut(lonely, "S1", "S2", "S3")
    s1.propose("ana -100")
    net.run(10)                                       # S1, S2, S3 have it: Ana hears yes
    s3.wait(180)
    s4.wait(150)
    net.heal()
    net.cut("S1", "S2", "S3", "S4", "S5")
    net.run(240)
    show(net)
