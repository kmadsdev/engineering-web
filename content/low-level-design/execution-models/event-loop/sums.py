# All sums that the page works out by hand. Run: python3 sums.py
stop, think, boards, long = 8, 420, 40, 240                # seconds of the scene
cycle = think + stop
print(f"Yevgenia: {boards} x {stop} s = {boards * stop} s of work in every {cycle} s, {boards * stop / cycle:.0%} busy")
print(f"hands after 2 and 4 minutes: {39 * 120 / cycle:.0f} and {39 * long / cycle:.0f}, and {22 * stop} s to serve the 22")
assert (boards * stop, cycle, round(39 * long / cycle), 22 * stop) == (320, 428, 22, 176)
assert long == 24 * 10 == 30 * stop                        # Ulises in pieces, and Basti's thirty moves

rate, work, block = 500, 0.001, 0.240                      # requests a second, seconds, seconds
free = 1 - rate * work
pile, drain = rate * block, rate * block * work / free
hit = rate * (block + drain)
print(f"import of 240 ms: {pile:.0f} moves pile up, {drain * 1000:.0f} ms to clear them, {hit:.0f} moves had to wait")
assert (round(pile), round(drain * 1000), round(hit)) == (120, 240, 240)
print(f"one import a minute: {hit / (rate * 60):.1%} of the moves, processor {rate * work:.0%} + {block / 60:.1%}")
assert round(hit / (rate * 60), 4) == 0.008
rounds = [240 * (rate * work) ** n for n in range(5)]      # each round serves what came in during the one before
samples = (60000 - sum(rounds)) / 11 + len(rounds)
print("long rounds after the import:", [round(r) for r in rounds], f"ms. Samples in that minute: {samples:.0f}, 5 of them long = {5 / samples:.2%}")
assert round(5 / samples, 4) == 0.0009
print(f"240 ms in the measure of the scene: {240 * stop / 60:.0f} minutes. Four minutes there: {long / stop:.0f} ms")
print(f"8 loops: {10000 / 8:.0f} connections and {rate / 8:.1f} moves a second each, 1 of 8 is blocked = {1 / 8:.1%}")
print(f"largest delay of setTimeout: {(2**31 - 1) / 86400000:.1f} days")
print("Netflix, ms per request after 0 to 6 hours:", [1 + 10 * hour for hour in range(7)], f"at 61 ms one loop answers {1000 / 61:.0f} a second")
print(f"NGINX: {250.57 / 8.08:.0f} times the requests, {7420 / 226.32:.0f} times shorter, 0.98 GB/s = {0.98 * 8.59:.1f} Gbit/s")
print(f"one frame at 60 a second: {1000 / 60:.1f} ms, frames lost in 240 ms: {240 / (1000 / 60):.0f}")
print(f"exercise 3: {0.053 / (1 - 0.8) * 1000:.0f} ms, {0.053 / (1 - 0.8) * 800:.0f} moves")
