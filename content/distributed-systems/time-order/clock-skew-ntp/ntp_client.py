# Reads the 48 bytes of an NTP answer. Run: python3 ntp_client.py               two answers recorded on December 22, 2026
#                                          python3 ntp_client.py broken        a server on this computer that answers wrongly
#                                          python3 ntp_client.py pool.ntp.org  asks this server now. No clock is ever set
import socket, struct, sys, threading, time
ERA = 2_208_988_800                                   # seconds from 1900 (NTP) to 1970 (Unix)
RECORDED = {                                          # the bytes, and T4 - T3 in ms: when the answer arrived, by our clock
    "time.google.com": ("240100ec 00000000 00000005 474f4f47 eed5767e 05204d6b eed5767d fcc01605"
                        "eed5767e 05204d6c eed5767e 05204d6e", 29.474),
    "time.apple.com":  ("240106eb 00000000 000000b6 47505373 eed5767b e115c3e3 eed5767e 0d9524bf"
                        "eed5767e 0e94a13b eed5767e 0e95a9c6", 3.382)}

def ns(seconds, fraction):                            # a first bit of 0 means: counted again from February 7, 2036
    return (seconds + 2**32 * (seconds < 2**31) - ERA) * 10**9 + (fraction * 10**9 >> 32)

def stranger(raw, sent):                              # not the answer to our question: throw it away and go on waiting
    return len(raw) < 48 or raw[0] & 7 != 4 or raw[24:32] != sent[40:48]

def refusal(raw):                                     # an answer to our question, but no time that may be used
    leap, stratum, (rdelay, rdisp) = raw[0] >> 6, raw[1], struct.unpack("!II", raw[4:12])
    if stratum == 0: return f"it sends no time but the message {raw[12:16].decode('ascii', 'replace')}"
    if leap == 3 or stratum > 15: return "it has no time itself"
    if raw[40:48] == bytes(8) or raw[40:48] < raw[32:40]: return "its T3 is missing or lies before T2"
    if (rdelay / 2 + rdisp) / 65536 >= 1: return "by its own word it may be wrong by 1 s or more"

def ask(host, port=123, wait=3.0):                    # gives the 48 bytes and T4, or raises OSError with the reason
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
        s.connect((host, port))                       # from now on only packets from this address come in
        t1, begin = time.time_ns(), time.monotonic_ns()
        sent = struct.pack("!B39xII", 0x23, t1 // 10**9 + ERA & 0xFFFFFFFF, (t1 % 10**9 << 32) // 10**9)   # version 4, mode 3
        s.send(sent)
        while (left := wait - (time.monotonic_ns() - begin) / 1e9) > 0:
            s.settimeout(left)
            try: raw = s.recv(512)
            except socket.timeout: break
            t4 = t1 + time.monotonic_ns() - begin     # a duration comes from the clock that nobody sets
            if stranger(raw, sent): continue
            if reason := refusal(raw): raise OSError(reason)
            if numbers(raw, t4)[4] < 0: raise OSError("it says it kept the question longer than we waited")
            return raw[:48], t4
    raise OSError(f"no usable answer within {wait:g} s")

def numbers(raw, t4):
    t1, t2, t3 = (ns(*struct.unpack("!II", raw[i:i+8])) for i in (24, 32, 40))
    return t1, t2, t3, ((t2 - t1) + (t3 - t4)) / 2e6, ((t4 - t1) - (t3 - t2)) / 1e6      # offset and delay in ms

def show(host, raw, t4):
    head, stratum, poll, precision, rdelay, rdisp, refid = struct.unpack("!BBbbII4s", raw[:16])
    t1, t2, t3, offset, delay = numbers(raw, t4)
    print(f"{host}: leap {head >> 6}, version {head >> 3 & 7}, mode {head & 7}, stratum {stratum}, precision 2^{precision} s, from {refid.decode('ascii', 'replace')!r}")
    for i in range(0, 48, 16): print(f"  {i:2d}  {raw[i:i+16].hex(' ', 4)}")
    print(f"  T2 - T1 = {(t2 - t1)/1e6:.3f} ms, T3 - T4 = {(t3 - t4)/1e6:.3f} ms, inside the server {(t3 - t2)/1e3:.0f} us")
    print(f"  offset {offset:+.3f} ms, delay {delay:.3f} ms, root delay {rdelay/65.536:.3f} ms, root dispersion {rdisp/65.536:.3f} ms")
    print(f"  root distance {(delay + rdelay/65.536)/2 + rdisp/65.536:.3f} ms")

def broken():
    def answer(request, first=0x24, stratum=2, dispersion=33, ref=b"TOWN", back=0, origin=None, t3=None, kept=0):
        s, f = struct.unpack("!II", request[40:48])
        now = struct.pack("!II", s - back, f)         # this server's clock agrees with ours, unless back is set
        if kept: t3 = struct.pack("!II", s + kept, f)
        return struct.pack("!BBbbII4s8s", first, stratum, 6, -20, 131, dispersion, ref, now) + (origin or request[40:48]) + now + (now if t3 is None else t3)
    years = 378_691_200                               # 4,383 days, as on November 19, 2012
    cases = [("a good answer",            lambda q: [answer(q)],                           "used"),
             ("no answer at all",         lambda q: [],                                    "no usable answer"),
             ("only 20 bytes",            lambda q: [answer(q)[:20]],                      "no usable answer"),
             ("our question sent back",   lambda q: [q],                                   "no usable answer"),
             ("another T1, then good",    lambda q: [answer(q, origin=b"forged!!"), answer(q)], "used"),
             ("stratum 0, code RATE",     lambda q: [answer(q, stratum=0, ref=b"RATE")],   "it sends no time"),
             ("leap 3, stratum 16",       lambda q: [answer(q, first=0xE4, stratum=16)],   "it has no time"),
             ("T3 is zero",               lambda q: [answer(q, t3=bytes(8))],              "its T3 is missing"),
             ("kept it 1 s, it says",     lambda q: [answer(q, kept=1)],                   "it says it kept"),
             ("root dispersion 5 s",      lambda q: [answer(q, dispersion=5 * 65536)],     "by its own word"),
             ("12 years back, well-formed", lambda q: [answer(q, back=years)],             "used")]
    for name, reply, expected in cases:
        server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM); server.bind(("127.0.0.1", 0))
        def run():
            question, client = server.recvfrom(512)
            for packet in reply(question): server.sendto(packet, client)
        thread = threading.Thread(target=run, daemon=True); thread.start()
        try: result = f"used, offset {round(numbers(*ask('127.0.0.1', server.getsockname()[1], 0.5))[3] / 1000):,} s"
        except OSError as error: result = str(error)
        thread.join(); server.close()
        print(f"{name:27s} {result}")
        assert result.startswith(expected)

if __name__ == "__main__":
    if sys.argv[1:] == ["broken"]: broken()
    elif sys.argv[1:]:
        for host in sys.argv[1:]:
            try: show(host, *ask(host))
            except OSError as error: print(f"{host}: {error}")
    else:
        for host, (text, back) in RECORDED.items():
            raw = bytes.fromhex(text)
            show(host, raw, ns(*struct.unpack("!2I", raw[40:])) + round(back * 1e6))
