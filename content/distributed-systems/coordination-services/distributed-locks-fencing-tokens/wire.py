# The bytes of a lock in Redis, and the transaction that guards a write in etcd. Built from the protocol descriptions,
# with the values of the page. Run: python3 wire.py
import base64, json


def redis(command):
    words = command.split()
    return b"*%d\r\n" % len(words) + b"".join(b"$%d\r\n%s\r\n" % (len(w), w.encode()) for w in words)


def show(command, *answers):
    raw = redis(command)
    print(f"> {command}\n  {repr(raw)[2:-1]}   {len(raw)} bytes")
    for raw_answer, meaning in answers:
        print(f"< {repr(raw_answer)[2:-1]:<8} {meaning}")


show("SET lock/file-42 a7f3 NX PX 10000", (b"+OK\r\n", "you have it, for 10,000 ms"), (b"$-1\r\n", "nothing: somebody else has it"))
show("SET lock/file-42 a7f3 IFEQ a7f3 PX 10000", (b"+OK\r\n", "extended"), (b"$-1\r\n", "it isn't yours anymore"))
show("DELEX lock/file-42 IFEQ a7f3", (b":1\r\n", "deleted"), (b":0\r\n", "not deleted, it wasn't yours"))
assert len(redis("DELEX lock/file-42 IFEQ a7f3")) == 4 + 11 + 19 + 10 + 10

text = lambda words: base64.b64encode(words.encode()).decode()
mine = "/lock/file-42/694d81a1"
print("\nPOST /v3/kv/txn")
print(json.dumps({"compare": [{"target": "CREATE", "key": text(mine), "createRevision": "33"}],
                  "success": [{"requestPut": {"key": text("/file-42"), "value": text("118 invoices")}}]}, indent=1))
for words in (mine, "/file-42", "118 invoices"):
    print(f"{text(words):<34} = {words}")
