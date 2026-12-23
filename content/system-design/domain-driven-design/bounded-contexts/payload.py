"""The note that Buying hands out, and what two readers make of it: python3 payload.py"""
import json
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent / "build"))
from step2 import SHOE, parcel_from, placed
from step4 import entry_from

note = {"type": "OrderPlaced", "placed_at": "2026-12-16T20:14:03Z", "customer": 88213, "currency": "EUR", **placed(SHOE)}
small = lambda x: len(json.dumps(x, separators=(",", ":")))
parcel, entry = parcel_from(note)._asdict(), entry_from(note)._asdict()
print("{\n" + ",\n".join(f"  {json.dumps(k)}: {json.dumps(v)}" for k, v in note.items()) + "\n}")
print("Goods keeps:", json.dumps(parcel))
print("Books keeps:", json.dumps(entry))
print(f"note {small(note)} bytes, parcel {small(parcel)} bytes, entry {small(entry)} bytes")
assert entry["net_cents"] + entry["vat_cents"] == note["total_cents"] == sum(x["quantity"] * x["each_cents"] for x in note["lines"])
