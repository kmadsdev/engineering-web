# Exercise 4: keep the bad clock and save the coupon. The stamp may never be older than what the writer has seen.
LIMIT = 500_000                                                                # microseconds a stamp may lie ahead of our clock

def stamp(clock, seen=0):
    if seen > clock + LIMIT: raise ValueError("this stamp is from the future")
    return max(clock, seen + 1)

noon = 12 * 3600 * 10**6
milk = stamp(noon + 100)                                                       # server A, 0.1 ms ahead
plain = stamp(noon + 30_000 - 50_400)                                          # server B, the old way
better = stamp(noon + 30_000 - 50_400, seen=milk)                              # the laptop sends milk's stamp along
print("coupon newer than milk, clock alone:       ", plain > milk)
print("coupon newer than milk, with what was seen:", better > milk, f"(by {better - milk} us)")
try: stamp(noon, seen=noon + 365 * 86_400 * 10**6)
except ValueError as error: print("a laptop sends a stamp of next year:       ", error)
