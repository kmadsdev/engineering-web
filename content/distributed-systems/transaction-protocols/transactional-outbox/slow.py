# The times of the two slow motions, from the values of the reference shop. Run: python3 slow.py
CALL, FLUSH, SEND, POLL, RESTART = 0.5, 0.9, 3.0, 100, 500      # ms: database call, flush, broker's yes, look, restart
t = 0.0
def then(ms, what):
    global t
    t += ms
    print(f"{t:7.1f} ms  {what}")
    return t
print("Order 7001 and a relay that dies")
then(0, "the shop opens a transaction and sends the order")
then(CALL, "the order is written, nobody else sees it")
then(CALL, "the event is written into the outbox")
yes = then(CALL + FLUSH, "COMMIT: both are on disk")
t = 40.0
then(0, "relay A looks into the outbox")
then(CALL, "it has 7001 and sends it")
then(SEND / 2, "the broker has 7001")
died = then(0.5, "relay A dies. The broker's yes finds nobody")
then(RESTART, "relay B is started and looks: 7001 is still there")
then(CALL, "it sends 7001 again")
then(SEND, "the broker has it twice, relay B has the yes")
end = then(CALL + FLUSH, "7001 is deleted from the outbox")
assert (yes, round(died, 1), round(end, 1)) == (2.4, 42.5, 547.4)
print("\nThe number that came late (an hour of the scene = 100 ms, the relay looks at 0 and at 100)")
for clock, what in (("10:48", "A draws 7001, its transaction stays open"), ("10:54", "B draws 7002"), ("10:57", "B commits"),
                    ("11:00", "the relay looks"), ("11:06", "A commits"), ("12:00", "the relay looks")):
    h, m = map(int, clock.split(":"))
    print(f"{((h - 11) * 60 + m) * POLL / 60:7.1f} ms  {clock}  {what}")
