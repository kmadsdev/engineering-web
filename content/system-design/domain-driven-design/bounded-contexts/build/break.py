"""Break it: a number crosses the border without its unit. python3 break.py, and with the cure: python3 break.py unit"""
import sys
from step2 import GRAMS, SHOE, parcel_from, placed

TRUCK_KG = 1000
real_kg = parcel_from(placed(SHOE)).grams / 1000
note = {"order": 8412907, "weight": round(real_kg / 0.45359237, 2)}     # the scale's note. In what?

believed = note["weight"]                                                # Goods: "kilograms, of course"
if "unit" in sys.argv:
    note = {"order": 8412907, "weight_lb": note["weight"]}               # the name says it
    believed = round(note["weight_lb"] * 0.45359237, 2)                  # so the translator can turn it
parcels = int(TRUCK_KG / believed)
print(f"Goods believes {believed} kg, the parcel weighs {real_kg} kg")
print(f"truck 'full' after {parcels} parcels, and really carries {parcels * real_kg:.0f} of {TRUCK_KG} kg")


def doubt(kg, expected_kg):                                               # the translator doubts
    if not 0.8 < kg / expected_kg < 1.25:
        return f"refused: {kg} is {kg / expected_kg:.2f} times what our own list says"
    return f"accepted: {kg} kg"


print(doubt(believed, real_kg))
