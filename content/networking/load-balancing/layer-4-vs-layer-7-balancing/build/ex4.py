# Exercise 4: 12 proxies with 83,333 chats each are replaced one by one. Mean length of a chat: 4 hours.
from math import exp, log
MEAN, EACH = 4 * 3600, 83_333
print(f"wait until 1 % is left: {log(100) * MEAN / 3600:.1f} h per proxy, {12 * log(100) * MEAN / 86_400:.1f} days for 12")
left = EACH * exp(-300 / MEAN)
print(f"wait 5 minutes, then cut: {left:,.0f} chats per proxy are cut")
print(f"ask 100 a second to come back: {EACH / 100 / 60:.0f} minutes per proxy, {12 * EACH / 100 / 3600:.1f} h for 12, nobody is cut")
