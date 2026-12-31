# The numbers of the NATS case. Run: python3 nats.py
lost, sent = 131_418, 930_005                    # one run of Jepsen's report
print(f"lost {lost:,} of {sent:,} messages = {lost / sent:.1%}".replace("%", " %"))
rate, interval = 463, 120                        # the web shop in the evening, and the default in seconds
print(f"the shop of this page, {rate} events a second: up to {rate * interval:,} confirmed events between two flushes")
