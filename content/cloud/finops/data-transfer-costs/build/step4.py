# Step 4: which bytes shrink? A seat map of 20,000 seats, and any files you name: python3 step4.py photo.jpg
import json, pathlib, random, sys, zlib
random.seed(36)
seats = [{"id": i, "row": i // 50, "seat": i % 50 + 1, "x": random.randrange(10_000), "y": random.randrange(10_000),
          "price": random.choice([45, 60, 90]), "free": random.random() < .4} for i in range(20_000)]
files = {"seat map, JSON": json.dumps(seats).encode()}
files.update((pathlib.Path(name).name, pathlib.Path(name).read_bytes()) for name in sys.argv[1:])

if __name__ == "__main__":
    for name, data in files.items():
        small = zlib.compress(data, 6)                  # the method inside gzip
        again = zlib.compress(small, 6)
        print(f"{name}: {len(data):,} bytes, packed {len(small):,} ({len(data) / len(small):.2f} times smaller), packed twice {len(again):,}")
