# A photo of 100 sheets, and the phone changes its network at 422 ms: QUIC moves along, TCP starts again.
# Run: python3 moving.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "build"))
from step3 import run

TRIP, STEP, MOVE = 200, 5, 422                         # round trip, one packet every 5 ms, moment of the move
quiet = lambda text: None

def curves():
    stay, quic = run(None, quiet), run(MOVE, quiet)
    have = sum(t <= MOVE for t in quic.values())
    # TCP + TLS 1.3 notices at once and asks for the rest: three round trips until its first byte
    tcp = {k: t for k, t in quic.items() if t <= MOVE}
    tcp.update({k: MOVE + 3 * TRIP + STEP * i for i, k in enumerate(range(have + 1, 101))})
    return {"no move": stay, "QUIC moves along": quic, "TCP + TLS starts again": tcp}

if __name__ == "__main__":
    all_ = curves()
    for name, times in all_.items():
        first = min((t for t in times.values() if t > MOVE))
        print(f"{name:23} first sheet after the move at {first:5} ms, all 100 at {max(times.values()):5} ms")
    assert max(all_["TCP + TLS starts again"].values()) == 422 + 600 + 94 * 5 == 1492       # by hand
    assert max(all_["QUIC moves along"].values()) == 722 + 92 * 5 + 100 == 1282
