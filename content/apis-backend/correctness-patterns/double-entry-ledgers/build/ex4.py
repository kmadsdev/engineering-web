"""Exercise 4: a trip abroad. Each currency adds up to zero alone. Run: python3 ex4.py"""
import step1, step2, step5


class Ledger(step5.Ledger):
    def post(self, day, what, key=None, **sides):
        for currency in ("usd", "eur"):
            rest = sum(a for e, a in sides.items() if e.endswith("_usd") == (currency == "usd"))
            if rest:
                raise ValueError(f"off by {rest} {currency}: {what}")
        return super().post(day, what, key, **sides)


camp = Ledger()
step1.monday(camp)
step2.attempt(camp.post, "Wed", "100 euros become 110 dollars", trips=-100, trips_usd=110)
step2.attempt(camp.post, "Wed", "100 euros become 110 dollars", trips=-100, exchange=100, trips_usd=110, exchange_usd=-110)
for envelope in ("trips", "trips_usd", "exchange", "exchange_usd"):
    print(envelope)
    camp.statement(envelope)
