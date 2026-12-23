"""A toy cache that reads and answers the bytes of RESP2: GET, SET, DEL. No network. Run: python3 mini_cache.py"""
import io
notes = {}

def answer(raw):
    line = io.BytesIO(raw)                              # the bytes as they would arrive
    words = []
    for _ in range(int(line.readline()[1:])):           # *2 = two words follow
        size = int(line.readline()[1:])                 # $3 = the next word has 3 bytes
        words.append(line.read(size + 2)[:-2])          # the word, without its \r\n
    name, key, *more = words
    if name == b"SET":
        notes[key] = more[0]                            # EX and its seconds are ignored
        return b"+OK\r\n"
    if name == b"DEL": return b":%d\r\n" % (notes.pop(key, None) is not None)
    if key in notes: return b"$%d\r\n%s\r\n" % (len(notes[key]), notes[key])
    return b"$-1\r\n"

if __name__ == "__main__":
    get = b"*2\r\n$3\r\nGET\r\n$11\r\nprice:88121\r\n"
    store = b"*5\r\n$3\r\nSET\r\n$11\r\nprice:88121\r\n$2\r\n59\r\n$2\r\nEX\r\n$2\r\n60\r\n"
    delete = b"*2\r\n$3\r\nDEL\r\n$11\r\nprice:88121\r\n"
    for raw in (get, store, get, delete, delete):
        back = answer(raw)
        print(f"{len(raw):2} bytes in, {len(back)} back: {back}")
