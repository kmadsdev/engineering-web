"""One class for four contexts, in numbers. python3 fields.py mare | questions | odoo [folder of an Odoo 18.0 checkout]"""
import ast
import sys
from collections import Counter
from pathlib import Path

OWN = {  # Mare's class Order: 58 fields, by the context that decides their value. The order number belongs to all
    "Buying": "customer_id basket_id placed_at status total_cents currency voucher_code discount_cents deliver_to "
              "gift_message sales_channel campaign locale loyalty_points cancel_until lines",
    "Payments": "authorization_id payment_method card_last4 authorized_at captured_at captured_cents refunded_cents "
                "payment_status risk_score acquirer retry_count",
    "Goods": "weight_g length_mm width_mm height_mm pieces warehouse_id shelf_list picker_id packed_at carrier "
             "tracking_code left_at reserved_at customs_code",
    "Books": "invoice_number invoice_date net_cents vat_rate vat_cents vat_country bill_to tax_id due_date "
             "ledger_account booked_at period open_cents dunning_level credit_note_number exported_at"}
READ = {  # which fields of others each context reads
    "Buying": "payment_status reserved_at tracking_code left_at", "Payments": "total_cents currency left_at",
    "Goods": "deliver_to lines", "Books": "customer_id placed_at total_cents currency lines captured_at left_at"}
OWN, READ = ({k: v.split() for k, v in d.items()} for d in (OWN, READ))
FIELDS = 1 + sum(map(len, OWN.values()))
READINGS = sum(map(len, READ.values()))
CROSSING = Counter(f for fs in READ.values() for f in fs)
CHANGES = 12                                   # a week, on the class Order
assert FIELDS == 58 and all(f not in OWN[k] for k in READ for f in READ[k])
assert all(any(f in o for o in OWN.values()) for f in CROSSING)


def questions(groups):                         # each group brings 3 changes a week and as many fields as at Mare,
    changes = CHANGES / 4 * groups             # and each pair of groups exchanges as much as at Mare
    fields, readings = 1 + (FIELDS - 1) / 4 * groups, READINGS / 12 * groups * (groups - 1)
    return changes * (groups - 1), changes * readings / fields


def mare():
    print("context    own  of others  number  needs   of 58")
    for name in OWN:
        need = len(OWN[name]) + len(READ[name]) + 1
        print(f"{name:9}{len(OWN[name]):5}{len(READ[name]):11}{1:8}{need:7}{need / FIELDS:8.0%}")
    print(f"{len(CROSSING)} of {FIELDS} fields cross a border, {READINGS} readings in all")
    print("most read:", ", ".join(f"{f} {n}" for f, n in CROSSING.most_common(4)))


def table():
    print("groups  pairs  one class  contexts   (questions a week)")
    for n in (2, 4, 6, 8, 12):
        one, many = questions(n)
        print(f"{n:6}{n * (n - 1) // 2:7}{one:11.0f}{many:10.1f}")
    assert questions(4)[0] == 36 and round(questions(4)[1], 1) == 3.3


def odoo(folder=None):
    listing = Path(__file__).with_name("odoo_order_fields.txt")
    if folder:                                 # count again: fields declared in models/sale_order.py or sale.py of each module
        rows = []
        for file in sorted(f for f in Path(folder).glob("addons/*/models/sale*.py") if f.stem in ("sale", "sale_order")):
            found = []
            for cls in (c for c in ast.parse(file.read_text()).body if isinstance(c, ast.ClassDef)):
                assigns = [a for a in cls.body if isinstance(a, ast.Assign)]
                model = {a.targets[0].id: ast.unparse(a.value) for a in assigns if hasattr(a.targets[0], "id")}
                if "'sale.order'" in (model.get("_name") or model.get("_inherit", "")):
                    found += [k for k, v in model.items() if v.startswith("fields.")]
            if found and "l10n" not in str(file):
                rows.append(file.parts[-3] + ": " + " ".join(found))
        listing.write_text("\n".join(rows) + "\n")
    count = {r.split(":")[0]: len(r.split()) - 1 for r in listing.read_text().splitlines()}
    return dict(sorted(count.items(), key=lambda x: (-x[1], x[0])))


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "mare"
    if what == "odoo":
        count = odoo(*sys.argv[2:3])
        total, first = sum(count.values()), list(count.items())
        for name, n in first[:8]:
            print(f"{name:24}{n:4}{n / total:6.0%}")
        print(f"{len(first) - 8} more modules         {sum(n for _, n in first[8:]):4}")
        print(f"at least {total} declarations in {len(first)} modules, {total - first[0][1]} of them not in the module sale")
    else:
        {"mare": mare, "questions": table}[what]()
