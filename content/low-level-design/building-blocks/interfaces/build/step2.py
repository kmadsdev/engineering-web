# Step 2: a second player, on the disk. The caller is the one of step 1, unchanged.
import os, tempfile
from step1 import BlobStore, MemoryStore, save_avatar

class DiskStore(BlobStore):
    def __init__(self, folder): self.folder = folder
    def path(self, key): return os.path.join(self.folder, key)
    def put(self, key, data):
        with open(self.path(key), "wb") as f: f.write(data)
    def get(self, key):
        with open(self.path(key), "rb") as f: return f.read()
    def delete(self, key): os.remove(self.path(key))
    def list(self): return os.listdir(self.folder)

if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        for store in MemoryStore(), DiskStore(folder):
            print(f"{type(store).__name__}:", save_avatar(store, 42, bytes(18_000)), "bytes came back")
