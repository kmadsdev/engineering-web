# Exercise 1: count a mail function by hand, then let the program count. Then move two decisions inside.
from step2 import count, show


def send_mail(host, port, user, password, sender, to, subject, body, encoding, retries=3): pass
def send(to, subject, body, sender=None): pass


before = count([send_mail], ["a refused address is an exception", "a second call sends the mail twice"])
after = count([send], ["a refused address is an exception", "a second call sends the mail twice"])
show("before", before)
show("after", after)
assert (before["must know"], after["must know"]) == (13, 7)
