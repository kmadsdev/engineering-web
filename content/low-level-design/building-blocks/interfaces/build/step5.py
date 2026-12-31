# Step 5: the same three players after the rehearsal. The checks of step 4 didn't change.
import hashlib, http.client, json, os, tempfile
from step1 import BlobStore
from step3 import LARGEST, HttpStore as FirstHttpStore
from step4 import CHECKS, in_memory, on_disk, over_http, report

def checked(key, data=b""):                      # one door for all stores: what isn't promised is refused
    if not isinstance(key, str): raise TypeError("a name is a string")
    if not 1 <= len(key.encode()) <= 1024: raise ValueError("a name has 1 to 1,024 bytes")
    data = bytes(memoryview(data))               # a copy, and no number or text gets through
    if len(data) > LARGEST: raise ValueError(f"at most {LARGEST:,} bytes")
    return data

class MemoryStore(BlobStore):
    def __init__(self): self.blobs = {}
    def put(self, key, data): self.blobs[key] = checked(key, data)
    def get(self, key): checked(key); return self.blobs[key]
    def delete(self, key): checked(key); self.blobs.pop(key, None)
    def list(self): return sorted(self.blobs)

class DiskStore(BlobStore):                      # the file is named by a fingerprint, the key stands inside
    def __init__(self, folder): self.folder = folder
    def path(self, key): return os.path.join(self.folder, hashlib.sha256(key.encode()).hexdigest())
    def put(self, key, data):
        data, name = checked(key, data), key.encode()
        with tempfile.NamedTemporaryFile(dir=self.folder, suffix=".tmp", delete=False) as f:
            f.write(len(name).to_bytes(2, "big") + name + data)
        os.replace(f.name, self.path(key))       # readers see the old blob or the new one, never half
    def read(self, path):
        with open(path, "rb") as f: raw = f.read()
        end = 2 + int.from_bytes(raw[:2], "big")
        return raw[2:end].decode(), raw[end:]
    def get(self, key):
        checked(key)
        try: return self.read(self.path(key))[1]
        except FileNotFoundError: raise KeyError(key) from None
    def delete(self, key):
        checked(key)
        try: os.remove(self.path(key))
        except FileNotFoundError: pass
    def list(self):
        files = [f for f in os.listdir(self.folder) if not f.endswith(".tmp")]
        return sorted(self.read(os.path.join(self.folder, f))[0] for f in files)

class HttpStore(FirstHttpStore):                 # no memory of its own, and every status has its meaning
    def ask(self, method, key, data=None):
        try: status, body = self.call(method, key, data)
        except (http.client.HTTPException, OSError) as broken:       # hung up, silent or cut: maybe it was done
            raise ConnectionError(repr(broken)) from broken
        if status == 404: raise KeyError(key)
        if status in (400, 413): raise ValueError(f"the server refused {method}: {status}")
        if status not in (200, 204): raise ConnectionError(f"status {status}")
        return body
    def put(self, key, data): self.ask("PUT", key, checked(key, data))
    def get(self, key): checked(key); return self.ask("GET", key)
    def delete(self, key): checked(key); self.ask("DELETE", key)
    def list(self): return json.loads(self.ask("GET", ""))

STORES = dict(MemoryStore=in_memory(MemoryStore), DiskStore=on_disk(DiskStore),
              HttpStore=over_http(HttpStore, MemoryStore))

if __name__ == "__main__":
    report(CHECKS, **STORES)
