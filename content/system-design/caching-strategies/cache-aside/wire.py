"""The bytes of a cache-aside read and write, built by the rules of RESP2 (Redis, Valkey) and of memcached's meta commands.
Nothing is sent, there is no server. Run: python3 wire.py"""
CRLF = "\r\n"
def command(*words): return f"*{len(words)}{CRLF}" + "".join(f"${len(w)}{CRLF}{w}{CRLF}" for w in words)
def show(who, raw, meaning): print(f"{who:6} {len(raw):3} bytes  {raw.replace(CRLF, '␍␊'):62} {meaning}")

if __name__ == "__main__":
    key = "price:88121"
    print("RESP2")
    show("client", command("GET", key), "ask for the price")
    show("server", "$-1" + CRLF, "no such key: a miss")
    show("client", command("SET", key, "59", "EX", "60"), "store 59 for 60 s")
    show("server", "+OK" + CRLF, "stored")
    show("client", command("GET", key), "the next reader")
    show("server", "$2" + CRLF + "59" + CRLF, "a hit, 2 bytes long")
    show("client", command("DEL", key), "after a price change")
    show("server", ":1" + CRLF, "one key removed")
    print("memcached meta commands")
    show("client", f"mg {key} v c N30" + CRLF, "value and token, please")
    show("server", "VA 0 c7001 W" + CRLF + CRLF, "miss, you won token 7001")
    show("client", f"md {key}" + CRLF, "the writer deletes")
    show("server", "HD" + CRLF, "deleted, the token with it")
    show("client", f"ms {key} 2 C7001 T60" + CRLF + "59" + CRLF, "store 59, if 7001 still holds")
    show("server", "NF" + CRLF, "no such item: refused")
    print("memcached, a note that is marked instead of deleted")
    show("client", f"md {key} I T30" + CRLF, "the writer marks 59 as stale, for 30 s")
    show("server", "HD" + CRLF, "marked, the token changes to 7002")
    show("client", f"mg {key} v c N30" + CRLF, "the first reader")
    show("server", "VA 2 c7002 X W" + CRLF + "59" + CRLF, "stale (X), you reload (W)")
    show("client", f"mg {key} v c N30" + CRLF, "the second reader")
    show("server", "VA 2 c7002 Z X" + CRLF + "59" + CRLF, "somebody reloads (Z), stale (X)")
    show("client", f"ms {key} 2 C7001 T60" + CRLF + "59" + CRLF, "a late store with the old token")
    show("server", "EX" + CRLF, "another token by now: refused")
    get = command("GET", key).encode()
    for i in range(0, len(get), 16):
        print(f"{i:04x}  {get[i:i + 16].hex(' '):47}  {''.join(chr(b) if 32 <= b < 127 else '.' for b in get[i:i + 16])}")
