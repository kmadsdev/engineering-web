# One machine hour on its way to a team's page. Durations are set, prices are list. Run: python3 pipeline.py
from datetime import datetime, timedelta
from decimal import Decimal as D
TEAM_OF_ACCOUNT = {"444455556666": "seating"}                 # 111122223333 is used by many teams, so it isn't here
TEAMS = {"checkout", "seating", "search"}
RATE = D("234914") / D("765086")                              # pot / owned cost of the month, from allocate.py
t = datetime(2026, 12, 8, 22, 0)
def log(text, **later):
    global t; t += timedelta(**later); print(f"{t:%b %d %H:%M:%S}  {text}")
log("a load-test machine starts its hour in account 111122223333")
log("the hour is full, a usage record goes to the provider's metering", hours=1)
row = dict(account="111122223333", team="checkout", list=D("0.192"), effective=D("0.192") * D("0.72"))
log(f"the new export is there, with a row for this hour: list price {row['list']}", hours=4, minutes=10)
log("our job starts and loads the whole month again", minutes=5)
own = TEAM_OF_ACCOUNT.get(row["account"]); log(f"account table: {own}, many teams use this account", seconds=20)
own = own or (row["team"] if row["team"] in TEAMS else None); log(f"tag team = {row['team']}: on the list of teams", seconds=20)
log(f"a commitment covered this hour: take {row['effective'].normalize()}, not {row['list']}", seconds=20)
pot = row["effective"] * RATE
log(f"share of the pot: {row['effective'].normalize()} x {RATE:.4f} = {pot:.5f}", seconds=20)
log(f"full cost {row['effective'] + pot:.5f}. All teams + rest = the export's total: publish", minutes=1, seconds=40)
log("Max opens Checkout's page", hours=5, minutes=22)
assert f"{t:%H:%M}" == "08:40"
print(f"seen after {(t - datetime(2026, 12, 8, 22)).total_seconds() / 3600:.1f} hours. One night of 400 machines x 10 h:")
print(f"  list ${4000 * row['list']:.2f}, with the commitment ${4000 * row['effective']:.2f}, with its share of the pot ${4000 * (row['effective'] + pot):.2f}")
