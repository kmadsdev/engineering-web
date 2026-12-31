# A million numbers through 0, 1, 3 and 6 generators in a row, one by one and in bundles.
# Run: python3 layers.py     (about 6 seconds, takes the newest Python that it finds)
import sys
from time import perf_counter

import newest

N = 1_000_000
SOURCE = bytes(i % 250 for i in range(N))
PLUS_ONE = bytes((i + 1) % 256 for i in range(256))
LAYERS = (0, 1, 3, 6)


def one_by_one(source):
    for x in source:
        yield x + 1


def pass_on(source):
    for x in source:
        yield x


def in_bundles(source):
    for bundle in source:
        yield [x + 1 for x in bundle]


def in_one_call(source):
    for bundle in source:
        yield bundle.translate(PLUS_ONE)


def bundles(source, size):
    for start in range(0, len(source), size):
        yield source[start:start + size]


def run_single(layers, layer=one_by_one):
    walk = iter(SOURCE)
    for _ in range(layers):
        walk = layer(walk)
    return sum(walk)


def run_bundled(layers, size, layer=in_bundles):
    walk = bundles(SOURCE, size)
    for _ in range(layers):
        walk = layer(walk)
    return sum(sum(bundle) for bundle in walk)


def main():
    kinds = {"pass on": (run_single, pass_on), "add 1": (run_single, one_by_one),
             "add 1, bundles": (run_bundled, 1000, in_bundles), "add 1, one call": (run_bundled, 1000, in_one_call)}
    rows = {(kind, k): (work, k, *more) for kind, (work, *more) in kinds.items() for k in LAYERS}
    best = dict.fromkeys(rows, 1e9)
    for _ in range(7):
        for key, (work, layers, *more) in rows.items():
            start = perf_counter()
            result = work(layers, *more)
            best[key] = min(best[key], perf_counter() - start)
            assert result == sum(SOURCE) + (0 if key[0] == "pass on" else layers * N)
    ns = {key: seconds * 1e9 / N for key, seconds in best.items()}
    print(f"Python {sys.version.split()[0]}, nanoseconds per number, best of 7 rounds")
    print("generators in a row", *(f"{kind:>16}" for kind in kinds))
    for k in LAYERS:
        print(f"{k:19}", *(f"{ns[kind, k]:16.1f}" for kind in kinds))
    print("each further one   ", *(f"{(ns[kind, 6] - ns[kind, 1]) / 5:16.1f}" for kind in kinds))


newest.restart()
main()
