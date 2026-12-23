"""Step 1: one command as bytes, a dictionary, and the answer as bytes. No network yet."""

def pack(*words):                       # what a client sends: how many words, then each with its length
    out = b"*%d\r\n" % len(words)
    for w in words:
        w = w if isinstance(w, bytes) else str(w).encode()
        out += b"$%d\r\n%s\r\n" % (len(w), w)
    return out

def read(buf):                          # the first whole command in buf and its length in bytes
    end = buf.find(b"\r\n")
    if end < 0:
        return None                     # not even the first line is here yet
    words, pos = [], end + 2
    for _ in range(int(buf[1:end])):
        end = buf.find(b"\r\n", pos)
        if end < 0:
            return None
        start, size = end + 2, int(buf[pos + 1:end])
        pos = start + size + 2
        if len(buf) < pos:
            return None                 # the word is cut off: wait for more bytes
        words.append(bytes(buf[start:start + size]))
    return words, pos

class Store:
    def __init__(self):
        self.notes = {}

    def run(self, words):               # one command, start to end, nothing in between
        name, key = words[0].upper(), words[1] if len(words) > 1 else None
        if name == b"SET":
            self.notes[key] = words[2]
            return b"+OK\r\n"
        if name == b"GET":
            value = self.notes.get(key)
            return b"$-1\r\n" if value is None else b"$%d\r\n%s\r\n" % (len(value), value)
        if name == b"DEL":
            return b":%d\r\n" % (self.notes.pop(key, None) is not None)
        return b"-ERR unknown command\r\n"

if __name__ == "__main__":
    store = Store()
    for words in (("SET", "sku:88121", "red shoe 59"), ("GET", "sku:88121"), ("GET", "sku:88122")):
        sent = pack(*words)
        print(len(sent), "bytes", sent)
        print("       ->", store.run(read(sent)[0]))
    print("half a command:", read(pack("GET", "sku:88121")[:20]))
