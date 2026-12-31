# Explains what capture.py recorded: python3 decode.py hello | data | record | answers | waldump | label
import json, os, struct, sys

d = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "t1.json")))
messages = [(who, bytes.fromhex(text)) for who, _, text in d["t1"]]
lsn = lambda n: f"{n >> 32:X}/{n & 0xffffffff:X}"
part = lambda raw, words: print(f"{raw.hex(' '):<48} {words}")

def hello():
    for who, text in d["hello"]:
        raw = bytes.fromhex(text); kind = raw[:1]
        if who == "F1" and kind == b"Q": print("F1:", raw[5:-1].decode())
        if who == "L" and kind == b"D":
            row, at = [], 7
            while at < len(raw):
                n, = struct.unpack(">i", raw[at:at + 4]); at += 4
                row.append("NULL" if n < 0 else raw[at:at + n].decode()); at += max(n, 0)
            print("L: ", " | ".join(row))
        if who == "L" and kind == b"W": print("L:  W (from here on, both sides send copy data)"); break

def data():
    who, m = messages[0]
    print(who, "sends", len(m), "bytes")
    part(m[:1], "d: copy data"); part(m[1:5], f"length {struct.unpack('>I', m[1:5])[0]}, without the letter")
    part(m[5:6], "w: a piece of the log")
    start, end, clock = struct.unpack(">QQq", m[6:30])
    part(m[6:14], f"it starts at {lsn(start)}"); part(m[14:22], f"L has flushed up to {lsn(end)}")
    part(m[22:30], "L's clock, in microseconds since 2000-01-01")
    print(f"{len(m) - 30} bytes of log, the same bytes as in L's file:")
    for i in range(30, len(m), 16): print("   ", lsn(start + i - 30), " ", m[i:i + 16].hex(" "))

def record():
    log = messages[0][1][30:]; r = log[:72]
    size, xid, before, info, kind, crc = struct.unpack("<IIQBBxxI", r[:24])
    part(r[:4], f"this record has {size} bytes"); part(r[4:8], f"transaction {xid}")
    part(r[8:16], f"the record before it starts at {lsn(before)}")
    part(r[16:18], f"what: HOT_UPDATE ({info:#x}) of Heap ({kind}), a changed row"); part(r[18:20], "unused")
    part(r[20:24], "checksum (CRC-32C) of the record")
    part(r[24:28], f"one page is changed, with {struct.unpack('<H', r[26:28])[0]} bytes of row data")
    part(r[28:40], "tablespace %d, database %d, table file %d" % struct.unpack("<III", r[28:40]))
    part(r[40:44], f"page {struct.unpack('<I', r[40:44])[0]} of that file"); part(r[44:46], f"{r[45]} bytes about the update follow the row data")
    same = struct.unpack("<HH", r[46:50])
    part(r[46:50], f"as in the old row: the first {same[0]} bytes and the last {same[1]}")
    part(r[50:56], "header of the new row, and a filling byte")
    new, = struct.unpack("<H", r[56:58]); part(r[56:58], f"the bytes that differ: {new} cents = {new / 100:.2f}")
    part(r[58:62], "the old row was ended by transaction %d" % struct.unpack("<I", r[58:62])); part(r[62:64], f"old row: slot {r[62]} of the page")
    part(r[64:66], "flags: parts of the old row are left out"); part(r[66:70], "nobody has ended the new row"); part(r[70:72], f"new row: slot {r[70]}")

def answers():
    sent, = struct.unpack(">q", messages[0][1][22:30])
    print(f"{'after':>8}  {'written':<11}{'flushed':<11}{'replayed':<11}")
    for who, m in messages[1:]:
        if m[5:6] == b"r":
            w, f, a, clock, _ = struct.unpack(">QQQqB", m[6:39])
            print(f"{clock - sent:>5} us  {lsn(w):<11}{lsn(f):<11}{lsn(a):<11}")
    print("the last one, byte by byte:"); m = messages[-1][1]
    for a, b, words in ((0, 1, "d: copy data"), (1, 5, "length 38"), (5, 6, "r: status of a follower"), (6, 14, "written"), (14, 22, "flushed"),
                        (22, 30, "replayed"), (30, 38, "F1's clock"), (38, 39, "0: no answer needed")): part(m[a:b], words)

{"hello": hello, "data": data, "record": record, "answers": answers,
 "waldump": lambda: print(d["waldump"].strip()), "label": lambda: print(d["label"].strip())}[sys.argv[1] if sys.argv[1:] else "data"]()
