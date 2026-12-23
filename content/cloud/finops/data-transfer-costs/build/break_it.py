# Break it: forget the second door, and the bill between zones is half of the real one.
import step2
right = step2.total(step2.marola)
step2.FLAT["zones"] = .01                      # the price as it stands in the list, for one side
wrong = step2.total(step2.marola)
print(f"both sides ${right:,.0f}, one side ${wrong:,.0f}: ${right - wrong:,.0f} a month are missing on paper")
assert round(right - wrong) == 2_500_000 * .01
