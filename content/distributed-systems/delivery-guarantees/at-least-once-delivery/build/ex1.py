# Exercise 1: "minus 1" with a version check. The two orders arrive in the wrong sequence.
from step5 import *

class MinusVersion(Versioned):
    def work(self, offset, order):
        version = SAYS[order][1]
        if self.db.execute("UPDATE seen SET version = ? WHERE version < ?", (version, version)).rowcount:
            self.db.execute("UPDATE stock SET qty = qty - 1")

if __name__ == "__main__":
    for service in (MinusVersion, Flagged):
        print(f"{service.__name__:13} 7001, 7002: {feed(service, (7001, 7002))[-1]}   7002, 7001: {feed(service, (7002, 7001))[-1]}")
