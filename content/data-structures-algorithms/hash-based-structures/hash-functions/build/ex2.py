# Exercise 2: one hash for two fields. Run: python3 ex2.py
from fnv import fnv1a, finish

def h(text):
    return finish(fnv1a(text.encode("utf-8")))

def with_lengths(*fields):              # the length in front says where each field ends
    raws = [field.encode("utf-8") for field in fields]
    return finish(fnv1a(b"".join(len(raw).to_bytes(4, "little") + raw for raw in raws)))

print("add the hashes     ", h("Rose") + h("Mary") == h("Mary") + h("Rose"))
print("glue the texts     ", h("Ann" + "abel") == h("Anna" + "bel"))
print("xor, equal fields  ", h("Otto") ^ h("Otto") == h("Anna") ^ h("Anna"))
print("lengths in front   ", with_lengths("Rose", "Mary") == with_lengths("Mary", "Rose"),
      with_lengths("Ann", "abel") == with_lengths("Anna", "bel"), with_lengths("Otto", "Otto") == with_lengths("Anna", "Anna"))
