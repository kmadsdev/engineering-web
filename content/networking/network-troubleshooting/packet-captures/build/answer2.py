# Exercise 2: piece 20 is missing in the client's file. Did the network lose it, or did the notebook?
from step3 import *

with tempfile.TemporaryDirectory() as folder:
    server, client = map(read, both(folder, download()))
place = S0 + 1 + SIZE * 19
client = [r for r in client if parse(r[1])["seq"] != place or not parse(r[1])["length"]]   # tcpdump on the client was too slow
compare(server, client)
sent = {parse(f)["seq"]: parse(f)["length"] for _, f, _ in server if parse(f)["source"] == 80}
came = {parse(f)["seq"] for _, f, _ in client}
confirmed = max(parse(f)["ack"] for _, f, _ in client if parse(f)["source"] != 80)
for seq in sorted(sent.keys() - came):
    if sent[seq] and seq + sent[seq] <= confirmed:
        print(f"piece {(seq - S0 - 1) // SIZE + 1}: the client confirmed it, so it came. The notebook missed it.")
