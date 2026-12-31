# Step 1: four names on a sheet, one player, and a caller that knows only the sheet.
from abc import ABC, abstractmethod

class BlobStore(ABC):
    @abstractmethod
    def put(self, key, data): "Keep these bytes under this name."
    @abstractmethod
    def get(self, key): "Give me the bytes with this name."
    @abstractmethod
    def delete(self, key): "Forget this name."
    @abstractmethod
    def list(self): "Which names are there?"

class MemoryStore(BlobStore):
    def __init__(self): self.blobs = {}
    def put(self, key, data): self.blobs[key] = data
    def get(self, key): return self.blobs[key]
    def delete(self, key): self.blobs.pop(key, None)
    def list(self): return list(self.blobs)

def save_avatar(store, user, picture):          # the caller: no word about where the bytes go
    store.put(f"avatar-{user}", picture)
    return len(store.get(f"avatar-{user}"))

if __name__ == "__main__":
    print("MemoryStore:", save_avatar(MemoryStore(), 42, bytes(18_000)), "bytes came back")
    try:
        BlobStore()
    except TypeError:
        print("BlobStore: refused, a sheet can't play")
