# Step 2: count what the user has to know. Python reads the signatures, people add the rest.
import inspect

from step1 import WishCodec, WishDesk, WishFile, WishIndex, WishLog, WishRepository, WishService


def count(used, told=()):
    """used: what the user writes. told: rules that no signature shows, one sentence each."""
    names = values = order = optional = 0
    for thing in used:
        names += 1
        for part in inspect.signature(thing).parameters.values():
            if part.name == "self":
                continue
            if part.default is part.empty:
                values += 1
            else:
                optional += 1
        needed = [p for p in inspect.signature(thing).parameters.values()
                  if p.name != "self" and p.default is p.empty and p.kind is not p.KEYWORD_ONLY]
        order += len(needed) > 1          # two values without a name can be swapped
    return {"names": names, "values": values, "order": order, "told": len(told),
            "must know": names + values + order + len(told), "may know": optional}


SHALLOW = [WishFile, WishFile.flush, WishFile.close, WishCodec, WishLog, WishIndex, WishIndex.load,
           WishRepository, WishService, WishDesk, WishDesk.put, WishDesk.get]
SHALLOW_TOLD = ["load the index before the first get or put", "flush after each put", "close at the end",
                "always the same encoding", "a room without a wish is a KeyError",
                "no line end in a wish, no space in a room", "one program at a time"]


def show(name, result):
    print(f"{name:<10}", "  ".join(f"{key} {value:>2}" for key, value in result.items()))


if __name__ == "__main__":
    show("shallow", count(SHALLOW, SHALLOW_TOLD))

    def put(room, wish): pass
    def put_later(room, wish, by=None): pass
    def put_urgent(room, wish, by): pass
    def codec(encoding): pass
    def codec_decided(): pass
    def must(used, told=()): return count(used, told)["must know"]
    changes = [("one more value with a default", must([put_later]) - must([put]), 0),
               ("one more value without a default", must([put_urgent]) - must([put]), 1),
               ("a setting moves inside", must([codec_decided]) - must([codec]), -1),
               ("an exception no longer comes", must([put], []) - must([put], ["KeyError"]), -1)]
    for what, found, expected in changes:
        assert found == expected, what
        print(f"{found:+d}  {what}")
