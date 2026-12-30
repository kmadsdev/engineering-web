"""Exercise 3: the old name and the new one arrive together. Run: python3 ex3.py"""
def merge(stored_days, stored_version, sent, if_match):
    """delivery_time is the old name, delivery_days the new one. Which of them did the client change?"""
    if if_match not in (None, stored_version):       # somebody else was faster: a difference proves nothing now
        return 412, stored_days
    changed = {sent[name] for name in ("delivery_time", "delivery_days") if name in sent and sent[name] != stored_days}
    if len(changed) > 1:
        return 422, stored_days                      # both changed, to different values: ask, don't guess
    return 200, changed.pop() if changed else stored_days

print("stored: 3 days, version 7")
for sent, version in (({"delivery_time": 5, "delivery_days": 3}, 7),     # a program of 2016 changed the name it knows
                      ({"delivery_time": 3, "delivery_days": 5}, 7),     # a new program did the same
                      ({"delivery_days": 5}, 7),                         # only the new name
                      ({"delivery_time": 4, "delivery_days": 5}, 7),     # both, and they disagree
                      ({"delivery_time": 4, "delivery_days": 4}, 6),     # a copy from before the last change
                      ({"delivery_time": 5, "delivery_days": 3}, None)):  # a program of 2016 that never sent a version
    print(sent, "from version", version, "->", *merge(3, 7, sent, version))
assert merge(3, 7, {"delivery_time": 5, "delivery_days": 3}, 7) == (200, 5)
assert merge(3, 7, {"delivery_time": 4, "delivery_days": 4}, 6) == (412, 3)
