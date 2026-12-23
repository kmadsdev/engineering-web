# Cut the way on: take checkout out of report's trust policy, then revoke both roles
import step5 as s
keys = s.lend(s.CHECKOUT, "08:40", 360)
chained = s.assume(keys, s.REPORT, "09:20")
s.TRUST[s.REPORT] = []                                          # 1. nobody may borrow report any more
s.revoke(s.CHECKOUT, "09:41:30"); s.revoke(s.REPORT, "09:41:30")      # 2. and what was lent is worth nothing
print("09:42 checkout reads a seat map ->", s.call(keys, "09:42"))
print("09:42 report reads a receipt    ->", s.call(chained, "09:42", what="receipts/7001.pdf", lists=[]))
fresh = s.lend(s.CHECKOUT, "09:45", 360)
print("09:50 new keys borrow report    ->", s.assume(fresh, s.REPORT, "09:50"))
