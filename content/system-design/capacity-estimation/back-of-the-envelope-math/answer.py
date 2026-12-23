"""One answer of Praça's feed, taken apart byte by byte. Run: python3 answer.py [post]
The texts in posts.txt are from "Alice's Adventures in Wonderland" (Project Gutenberg), everything else is made up."""
import gzip, hashlib, json, sys, pathlib
texts = (pathlib.Path(__file__).parent / "posts.txt").read_text(encoding="utf-8").splitlines()
secret = lambda *what: hashlib.sha256(repr(what).encode()).hexdigest()
picture = lambda name, width: f"https://img.praca.example/{secret(name)[:32]}/w{width}.jpg?e=1766430000&s={secret(name, width)[:32]}"

def post(i, text):
    author = 31_000_000 + int(secret("author", i)[:5], 16)
    return {"id": 9_120_000_000_000_000 + i * 7919, "type": "post", "created_at": f"2026-12-22T19:{59-i:02}:07.{i*37:03}Z",
            "author": {"id": author, "handle": f"reader_{author % 9973}", "display_name": f"Reader {i+1}", "verified": False,
                       "avatar_url": picture(("avatar", author), 96)},
            "text": text, "language": "en",
            "media": [{"kind": "image", "width": 1080, "height": 1350, "small_url": picture(("p", i, k), 360),
                       "large_url": picture(("p", i, k), 1080)} for k in range(1 + (i % 4 == 0))],
            "counts": {"likes": int(secret("l", i)[:3], 16), "comments": int(secret("c", i)[:2], 16), "shares": int(secret("s", i)[:1], 16)},
            "viewer": {"liked": False, "saved": False, "follows_author": True}, "rank_score": int(secret("r", i)[:6], 16) / 16**6}

def weigh(value, kind="", into=None):                     # the bytes of each kind in the compact JSON text
    size = lambda x: len(json.dumps(x, ensure_ascii=False).encode())
    if isinstance(value, dict):
        for name, inner in value.items():
            into["field names"] += size(name); into["brackets, colons, commas"] += 2     # ":" and "," or the bracket
            weigh(inner, name, into)
        into["brackets, colons, commas"] += 1
    elif isinstance(value, list):
        into["brackets, colons, commas"] += 1 + max(1, len(value))
        for inner in value: weigh(inner, kind, into)
    else:
        into["text that people wrote" if kind == "text" else "addresses of pictures" if kind.endswith("url")
             else "names, dates, language" if isinstance(value, str) else "numbers, true and false"] += size(value)
    return into

answer = {"posts": [post(i, t) for i, t in enumerate(texts)], "next": "c_" + secret("next")[:24]}
body = json.dumps(answer, ensure_ascii=False, separators=(",", ":")).encode()
if __name__ == "__main__":
    if sys.argv[1:]:
        print(json.dumps(answer["posts"][int(sys.argv[1])], ensure_ascii=False, indent=2)); sys.exit()
    parts = weigh(answer, into=dict.fromkeys(["text that people wrote", "addresses of pictures", "field names", "names, dates, language",
                                              "numbers, true and false", "brackets, colons, commas"], 0))
    for name, size in sorted(parts.items(), key=lambda p: -p[1]): print(f"{name:26} {size:>7,} bytes {size/len(body):>5.0%}")
    assert sum(parts.values()) == len(body)
    packed = len(gzip.compress(body, 6, mtime=0))
    print(f"{'20 posts together':26} {len(body):>7,} bytes, {len(body)/20:,.0f} per post")
    print(f"{'after gzip':26} {packed:>7,} bytes, {packed/len(body):.0%} of it")
