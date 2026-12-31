# linux_row.py: the table new_state from Linux 6.18 (net/ipv4/tcp.c, include/net/tcp_states.h) as the 16 bytes that lie in memory.
NAMES = """(invalid) ESTABLISHED SYN_SENT SYN_RECV FIN_WAIT1 FIN_WAIT2 TIME_WAIT CLOSE CLOSE_WAIT LAST_ACK
           LISTEN CLOSING NEW_SYN_RECV BOUND_INACTIVE""".split()
FIN = 1 << NAMES.index("CLOSE")        # 0x80: the action "send a FIN", in the same byte as the next state
NEXT = {"(invalid)": "CLOSE", "ESTABLISHED": "FIN_WAIT1 FIN", "SYN_SENT": "CLOSE", "SYN_RECV": "FIN_WAIT1 FIN", "FIN_WAIT1": "FIN_WAIT1",
        "FIN_WAIT2": "FIN_WAIT2", "TIME_WAIT": "CLOSE", "CLOSE": "CLOSE", "CLOSE_WAIT": "LAST_ACK FIN", "LAST_ACK": "LAST_ACK",
        "LISTEN": "CLOSE", "CLOSING": "CLOSING", "NEW_SYN_RECV": "CLOSE"}
row = bytearray(16)                    # C fills what nobody names with 0
for state, cell in NEXT.items():
    new, *fin = cell.split()
    row[NAMES.index(state)] = NAMES.index(new) | (FIN if fin else 0)
assert row[1] == 0x84 and row[2] == 7
print("new_state =", row.hex(" "))
for state in ("ESTABLISHED", "SYN_SENT", "BOUND_INACTIVE"):
    byte = row[NAMES.index(state)]
    print(f"{state:14} byte {NAMES.index(state):2} = 0x{byte:02x}: next {NAMES[byte & 15]}{', send a FIN' if byte & FIN else ''}")
