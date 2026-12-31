# Step 4: the promise, written down as checks. They call the four names and know no store.
import os, random, tempfile
from step1 import MemoryStore
from step2 import DiskStore
from step3 import HttpStore, Server

def need(true, words):
    if not true: raise AssertionError(words)

def missing(store, key):
    try: found = store.get(key)
    except KeyError: return
    raise AssertionError(f"get gave {found!r}, not a KeyError")

def same_bytes(s): s.put("avatar-42", b"\x00\xff"); need(s.get("avatar-42") == b"\x00\xff", "other bytes")
def missing_name(s): missing(s, "nobody")
def slash_in_name(s): s.put("avatar/42", b"Jo"); need(s.get("avatar/42") == b"Jo", "other bytes")
def dots_in_name(s): s.put("../42", b"Jo"); need(s.list() == ["../42"], f"list is {s.list()}")
def name_of_300(s): s.put("a" * 300, b"Jo"); need(s.list() == ["a" * 300], "not in the list")
def capital_letter(s):
    s.put("ana", b"1"); s.put("Ana", b"2")
    need(s.get("ana") == b"1", "Ana wrote over ana")
def empty_value(s): s.put("empty", b""); need(s.get("empty") == b"", f"get gave {s.get('empty')!r}")
def sorted_list(s):
    for key in "b10", "b9", "a", "c", "B": s.put(key, b"1")
    need(s.list() == ["B", "a", "b10", "b9", "c"], "another order")
def read_after_write(s):
    s.put("x", b"old"); s.get("x"); s.put("x", b"new")
    need(s.get("x") == b"new", f"get gave {s.get('x')!r}")
def delete_twice(s): s.put("x", b"1"); s.delete("x"); s.delete("x"); missing(s, "x")
def buffer_reused(s):
    buffer = bytearray(b"Jo"); s.put("x", buffer); buffer[0] = 0
    need(s.get("x") == b"Jo", "the store kept my buffer")
def random_calls(s, rounds=300):                 # any row of calls, compared with a plain dictionary
    dice, plain, keys = random.Random(42), {}, ["a", "A", "a/b", "é", "%2F", " ", "?", "..", "n" * 300]
    for i in range(rounds):
        key, what = dice.choice(keys), dice.choice(["put", "put", "get", "delete", "list"])
        if what == "put": plain[key] = dice.randbytes(dice.choice([0, 1, 50])); s.put(key, plain[key])
        elif what == "delete": plain.pop(key, None); s.delete(key)
        elif what == "list": need(s.list() == sorted(plain), f"call {i}: another list")
        elif key in plain: need(s.get(key) == plain[key], f"call {i}: other bytes")
        else: missing(s, key)

CHECKS = [same_bytes, missing_name, slash_in_name, dots_in_name, name_of_300, capital_letter, empty_value,
          sorted_list, read_after_write, delete_twice, buffer_reused, random_calls]

def run(check, make):                            # a fresh store for every check
    try: return make(check) or "ok"
    except AssertionError as wrong: return str(wrong)
    except Exception as crash: return type(crash).__name__

def report(checks, **makers):                    # one line per check, one column per store
    print((" " * 17 + "".join(f"{name:27}" for name in makers)).rstrip())
    failed = 0
    for check in checks:
        words = [run(check, make) for make in makers.values()]
        failed += sum(w != "ok" for w in words)
        print(f"{check.__name__:17}" + "".join(f"{w:27}" for w in words).rstrip())
    print(f"{len(checks) * len(makers)} runs, {failed} failed")

def in_memory(cls): return lambda check: check(cls())
def on_disk(cls):
    def make(check):
        with tempfile.TemporaryDirectory() as outer:
            os.mkdir(outer + "/blobs"); check(cls(outer + "/blobs"))
    return make
def over_http(cls, behind):                      # the server itself keeps its blobs in `behind`
    def make(check):
        with Server(behind()) as port: check(cls(port))
    return make

if __name__ == "__main__":
    report(CHECKS, MemoryStore=in_memory(MemoryStore), DiskStore=on_disk(DiskStore),
           HttpStore=over_http(HttpStore, MemoryStore))
