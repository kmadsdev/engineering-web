# How full is the fullest shard when the largest shop grows? Run: python3 growth.py
# The other shops are taken as perfectly even here: with share s and 16 shards, s + (1 - s) / 16.
def fullest(s, parts=1, shards=16):
    return s / parts + (1 - s) / shards


if __name__ == "__main__":
    print("largest shop   its orders   fullest, 1 part   4 parts   16 parts   100 shards, 1 part")
    for s in (0.005, 0.01, 0.02, 0.04, 0.08, 0.16):
        print(f"{s:10.1%}{s * 1000:11.0f} M" + "".join(f"{fullest(s, p) * 2000:9.0f} GB  " for p in (1, 4, 16))
              + f"{fullest(s, 1, 100) * 2000:10.0f} GB = {fullest(s, 1, 100) * 100:.1f} x the mean")
    assert abs(fullest(0.04) - 0.10) < 1e-9        # by hand: 4 % + 96 % / 16 = 10 % = 200 GB
