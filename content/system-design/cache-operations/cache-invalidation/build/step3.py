"""A cache with tags: one purge makes every copy with this tag invalid."""

class TagCache:
    def __init__(self):
        self.copies, self.number = {}, {}        # key -> (value, tag numbers), tag -> its number

    def numbers(self, tags):
        return {t: self.number.get(t, 0) for t in tags}

    def get(self, key):
        value, noted = self.copies.get(key, (None, None))
        if noted is None or noted != self.numbers(noted):
            return None                          # nothing there, or a tag has moved on
        return value

    def put(self, key, value, noted):            # noted: the numbers from BEFORE the database was asked
        self.copies[key] = (value, noted)

    def purge(self, tag):
        self.number[tag] = self.number.get(tag, 0) + 1

def fill(cache, prices, list_tag):
    for n in range(37):                          # 37 fragments that show the red shoe
        cache.put(f"fragment:{n}", f"red shoe {prices[88121]}", cache.numbers(["product:88121"]))
    cheap = sorted(p for p in prices if prices[p] < 50)
    cache.put("list:under-50", cheap, cache.numbers([f"product:{p}" for p in cheap] + list_tag))

def change(list_tag):
    prices, cache = {88121: 59, 88200: 45}, TagCache()
    fill(cache, prices, list_tag)
    prices[88121] = 49
    for tag in ["product:88121"] + list_tag: cache.purge(tag)
    old = sum(cache.get(f"fragment:{n}") is not None for n in range(37))
    print(f"list tagged with {'its products and ' + list_tag[0] if list_tag else 'its products':32} "
          f"old fragments: {old}   list under 50: {cache.get('list:under-50')}")

if __name__ == "__main__":
    change([])
    change(["list:shoes"])
