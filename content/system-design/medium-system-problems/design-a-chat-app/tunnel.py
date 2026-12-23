# The evening of "Bring a cake" in milliseconds: a tunnel and two crashes. Run: python3 tunnel.py
from datetime import datetime, timedelta
RADIO, CARRIER, LIS_FRA, OCEAN, HOP, COMMIT, PHONE = 20, 5, 19, 100, 1, 4, 5             # one way, ms, set on the page
UP = RADIO + LIS_FRA + HOP + OCEAN                # Ana's radio, Frankfurt, gateway fra-08, São Paulo
NEAR = RADIO + CARRIER                            # Rui's phone to its gateway, one way
TAKEOVER, ANA_AGAIN, ACK_LIMIT, RUI_AGAIN = 2000, 3000, 10_000, 4000                    # set
TO_ANA = OCEAN + COMMIT + HOP + LIS_FRA + RADIO     # a receipt: into Ana's mailbox in Frankfurt, then to her phone
RADIO_BACK = 101_544                              # 14:17:05.000
start, log = datetime(2026, 9, 21, 14, 15, 23, 456000), []
def at(ms, who, what): log.append((ms, who, what)); return ms

tap = at(0, "Ana", "taps Send, her phone makes the ID 3eb0c431")
stored = at(PHONE + UP + COMMIT, "shard", "has stored the message as 4712, and dies before the tick and before Rui's mailbox")
awake = at(stored + TAKEOVER, "shard", "the copy in the next zone takes over and finds 4712 on the list 'to hand out'")
boxed = at(awake + HOP + COMMIT, "mailbox", "row 882 is stored for Rui's phone")
rung = at(boxed + HOP, "sp-17", "writes to connection 71, no error. Rui is in the tunnel")
tick1 = at(PHONE + ANA_AGAIN + UP + HOP + UP, "Ana", "her second try was answered: 4712 again. First tick")
push = at(rung + ACK_LIMIT, "sp-17", "no ACK for 10 s: closes 71, asks for a push")
back = at(RADIO_BACK, "Rui", "the train leaves the tunnel, the phone opens a new connection")
hello = at(back + 7 * NEAR, "sp-31", "HELLO, I have everything up to 881")
shown = at(hello + 2 * HOP + NEAR + PHONE, "Rui", "message 4712 is stored and on the screen, ACK 882 leaves")
crash = at(shown + NEAR, "sp-31", "dies with the ACK in its hand")
hello2 = at(crash + NEAR + RUI_AGAIN + 7 * NEAR, "sp-32", "HELLO, I have everything up to 882")
gone = at(hello2 + HOP + COMMIT, "mailbox", "deletes row 882 and notes a receipt for Ana, in one commit")
tick2 = at(gone + TO_ANA, "Ana", "second tick")

calm = PHONE + UP + COMMIT + HOP + COMMIT + HOP + NEAR + PHONE                                 # everybody online, nobody dies
first, second = PHONE + UP + COMMIT + UP, calm + NEAR + HOP + COMMIT + TO_ANA
if __name__ == "__main__":
    assert (stored, calm, first, second) == (149, 185, 5 + 140 + 4 + 140, 185 + 25 + 1 + 4 + 144)
    assert 7 * NEAR == 175                        # TCP 50, TLS 1.3 50, WebSocket 50, then HELLO one way 25
    friends = 2 * (PHONE + RADIO + LIS_FRA) + HOP + COMMIT + HOP + COMMIT + HOP            # both in Lisbon
    assert (friends, friends + 2 * OCEAN) == (99, 299)
    answer, seen_by_rui = PHONE + NEAR + HOP + COMMIT + OCEAN + COMMIT + HOP + LIS_FRA + RADIO + PHONE, PHONE + NEAR + HOP + COMMIT + HOP + NEAR
    assert (answer, seen_by_rui) == (184, 61)                          # the other way: from Rui to Ana, and Rui's first tick
    print(f"calm evening: on Rui's screen after {calm} ms, first tick {first} ms, second tick {second} ms")
    for ms, who, what in log: print(f"{ms:8,}  {(start + timedelta(milliseconds=ms)).strftime('%H:%M:%S.%f')[:-3]}  {who:7} {what}")
    print(f"if sp-17 said \"delivered\" when its write succeeds, Ana would see two ticks {(shown - rung - HOP - COMMIT - TO_ANA) / 1000:.1f} s before Rui has the text")
