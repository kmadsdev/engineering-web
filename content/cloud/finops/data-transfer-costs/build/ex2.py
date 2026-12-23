# Exercise 2: one NAT gateway for three zones, or one in each?
saved = 2 * .045 * 730                      # two gateways less, all hours of a month
print(f"saves ${saved:.2f} in hours, costs $0.02 per GB from the other two zones: equal at {saved / .02:,.0f} GB")
for gb in 1_000, 3_285, 300_000:            # GB a month from the other two zones
    print(f"{gb:>8,} GB: one gateway ${gb * .02 - saved:>+9,.2f} against three")
