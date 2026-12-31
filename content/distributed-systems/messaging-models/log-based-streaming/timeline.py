# Click 5,000,000 of partition 12 and its four readers, with the set times of the page. Run: python3 timeline.py
RATE = 1e9 / 86_400 / 64                        # clicks per second in partition 12
WAY, WRITE, CHECK, COMMIT = 0.5, 2, 2, 5        # ms: one way through the network, writing with copies, fraud's check, saving a bookmark
MISSED, MOVE = 45_000, 1_500                    # ms until a silent member is taken out, and until the next one reads
H = 3_600_000
clock = lambda ms: "%02d:%02d:%05.2f" % (ms // H % 24, ms // 60_000 % 60, ms % 60_000 / 1000)
def say(ms, text, plus=None):
    print(clock(ms) if plus is None else "   + %4.1f ms" % plus, "|", text)

t0 = 5_000_000 / RATE * 1000
say(t0, "Monday. The web server sends the click")
t = WAY + WRITE
say(0, "the click has its number, 5,000,000. The next one will be 5,000,001", t)
t += WAY
say(0, "fraud has it and starts its check", t)
t += CHECK
say(0, "fraud is done and sends its bookmark: next is 5,000,001", t)
say(0, "fraud's bookmark is saved", t + COMMIT)
s = t0 + H                                      # search is one hour behind
say(s, "search gets 5,000,000 to 5,000,499")
s += 500 / (50_000 / 64) * 1000 + COMMIT        # the search cluster takes 50,000 clicks/s, a 64th of them from here
say(s, "search's bookmark is saved: next is 5,000,500")
r = 20 * H + 5_000_000 / 10_000 * 1000          # report starts at 20:00 with click 0 and does 10,000 a second
say(r, "report gets 5,000,000 to 5,000,499")
say(r + 50, "report has added them to its table, and dies before it saves its bookmark")
again = r + 50 + MISSED + MOVE
say(again, "the next report program finds the bookmark at 5,000,000 and gets the same 500")
say(again + 50, "bookmark apart from the table: 500 clicks count twice. In one transaction: once")
first = 4 * (2**30 // 1000)                     # four files of 1 GiB are gone by then, see sums.py
say(7 * H, "A week later. recommend is new and starts at the oldest click, %s" % format(first, ","))
say(7 * H + (5_000_000 - first) / 10_000 * 1000, "recommend gets click 5,000,000")
assert abs(r / H - 20 - 500 / 3600) < 1e-9 and first == 4_294_964
