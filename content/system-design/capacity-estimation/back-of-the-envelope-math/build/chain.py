"""Step 1: the festival, a chain of multiplications. Run: python3 chain.py"""
guests, each, hours, rush = 5000, 1, 5, 3          # rush: the busiest hour is 3 times a usual one
places, minutes = 40, 8                            # one grill

sausages = guests * each
usual = sausages / hours
busiest = usual * rush
one_grill = places * 60 / minutes

print(f"{sausages:,} sausages, {usual:,.0f} in a usual hour, {busiest:,.0f} in the busiest")
print(f"one grill makes {one_grill:.0f} an hour")
print(f"planned with the average: {usual / one_grill:.1f} grills")
print(f"planned with the rush:    {busiest / one_grill:.1f} grills")
