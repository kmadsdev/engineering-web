"""Four ways to make an ETag, tried on real files. Run: python3 etags.py"""
import gzip, hashlib, os, tempfile

OLD, NEW = b'{"sku":"TEAPOT-03","unit_price":6500}', b'{"sku":"TEAPOT-03","unit_price":5900}'
sha = lambda data: hashlib.sha256(data).hexdigest()[:16]
WAYS = {
    "inode, time and size": lambda path, clock: "%x-%x-%x" % (os.stat(path).st_ino, os.stat(path).st_mtime_ns // 1000, os.stat(path).st_size),
    "time and size":        lambda path, clock: "%x-%x" % (int(os.stat(path).st_mtime), os.stat(path).st_size),
    "hash of the gzip":     lambda path, clock: sha(gzip.compress(open(path, "rb").read(), mtime=clock)),
    "hash of the content":  lambda path, clock: sha(open(path, "rb").read()),
}

def write(path, data, when):
    with open(path, "wb") as f:
        f.write(data)
    os.utime(path, (when, when))

with tempfile.TemporaryDirectory() as one, tempfile.TemporaryDirectory() as two:
    a, b = os.path.join(one, "teapot.json"), os.path.join(two, "teapot.json")
    print("%-22s %-18s %-18s %s" % ("ETag made from", "two servers", "deployed again", "changed in the same second"))
    for name, tag in WAYS.items():
        write(a, OLD, 1000); write(b, OLD, 1000)
        servers = tag(a, 5) == tag(b, 6)            # equal files, equal times, compressed a second apart
        before = tag(a, 5)
        write(a, OLD, 2000)                         # the same bytes, copied again by a release
        deploy = before == tag(a, 7)
        before = tag(a, 7)
        write(a, NEW, 2000.4)                       # other bytes of the same length, 0.4 s later
        change = before != tag(a, 8)
        print("%-22s %-18s %-18s %s" % (name, "same" if servers else "DIFFERENT", "same" if deploy else "DIFFERENT",
                                        "different" if change else "THE SAME"))
