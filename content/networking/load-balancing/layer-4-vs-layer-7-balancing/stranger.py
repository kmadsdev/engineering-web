# A download runs over proxy 4 when that proxy is told to leave. Where does the client's next packet go?
# Times and addresses as in walk.py, 10 ms from the change to the next packet are set. Run: python3 stranger.py
from remap import PROXIES, five_tuple, maglev
from walk import FAR, NEAR, NODE, PROXY
f = five_tuple("192.0.2.10", 51000)
table = maglev([p for p in PROXIES if p != PROXY])
OTHER = table[f % len(table)]                           # who has this row, now that proxy 4 is off the list
NEXT = 10

def steps(second_chance):
    t = NEXT
    rows = [(0, "all nodes", f"proxy {PROXY} is leaving and gets no new connections"),
            (t, f"node {NODE}", f"next packet of the download. By the new table: proxy {OTHER}")]
    t += NEAR
    if not second_chance:
        return rows + [(t, f"proxy {OTHER}", "no SYN, and not mine: RST"), (t + FAR, "client", "the download breaks off")]
    return rows + [(t, f"proxy {OTHER}", f"no SYN, and not mine: on to proxy {PROXY}, says the note"),
                   (t + NEAR, f"proxy {PROXY}", "mine: here is the next piece"), (t + NEAR + FAR, "client", "the download goes on")]

if __name__ == "__main__":
    for title, chance in (("rule alone", False), ("with a second chance", True)):
        print(title)
        for t, who, what in steps(chance): print(f"{t:>9.2f} ms  {who:<9}  {what}")
