# Step 1: a key becomes a slot by a rule that never changes, and the slot has a node by a list that may.
def crc16(data):                            # the hash of Redis Cluster, bit by bit
    crc = 0
    for byte in data:
        crc ^= byte << 8
        for _ in range(8):
            crc = (crc << 1 ^ (0x1021 if crc & 0x8000 else 0)) & 0xFFFF
    return crc

def slot(key):
    return crc16(key.encode()) % 16384

def even_list(nodes, slots=16384):          # {node: its slots}, all nearly the same number
    edge = [round(i * slots / nodes) for i in range(nodes + 1)]
    return {i + 1: list(range(edge[i], edge[i + 1])) for i in range(nodes)}

def node_of(s, the_list):
    return next(node for node, slots in the_list.items() if s in slots)

SIX = even_list(6)
if __name__ == "__main__":
    assert crc16(b"123456789") == 0x31C3    # the check value in the specification
    for node, slots in SIX.items():
        print(f"node {node}: slots {slots[0]:5} to {slots[-1]:5}, that's {len(slots)}")
    for key in "cart:42", "cart:43", "cart:44":
        print(f"{key} -> crc16 {crc16(key.encode()):5} -> slot {slot(key):5} -> node {node_of(slot(key), SIX)}")
