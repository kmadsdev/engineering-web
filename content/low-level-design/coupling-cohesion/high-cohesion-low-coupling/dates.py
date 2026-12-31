# One helper, two reasons to change. A mail is repaired at 14:10, and at 23:00 the invoices of the day are refused.
# Run: python3 dates.py
import datetime

def import_invoices(rows):                       # the accountant's program. It belongs to somebody else
    good, bad = 0, []
    for number, day in rows:
        try:
            datetime.datetime.strptime(day, "%d/%m/%Y")
            good += 1
        except ValueError as problem:
            bad.append((number, str(problem)))
    return good, bad

def evening(title, mail_date, invoice_date):
    day = datetime.date(2027, 3, 4)
    print(title)
    print("  mail     Your tea arrives on", mail_date(day))
    good, bad = import_invoices([(n, invoice_date(day)) for n in range(501, 713)])       # 212 invoices
    print(f"  invoices {good} taken, {len(bad)} refused" + (f", the first: {bad[0]}" if bad else ""))
    return len(bad)

old = lambda day: day.strftime("%d/%m/%Y")
new = lambda day: f"{day.day} {'January February March April'.split()[day.month - 1]}"     # enough months for the example

assert evening("before the repair: both use format_date", old, old) == 0
assert evening("after the repair: both use format_date", new, new) == 212
assert evening("two functions, one per reason", new, old) == 0
