# Signs the read of venue-17.json with Signature Version 4, after proving itself on AWS's own example.
# Run: python3 sigv4.py. The whole request: python3 sigv4.py request. The cost of a signature: python3 sigv4.py bench
import hashlib, hmac, sys, time
sha = lambda text: hashlib.sha256(text.encode()).hexdigest()
mac = lambda key, text: hmac.new(key, text.encode(), hashlib.sha256).digest()
SECRET = "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"              # the example secret of AWS's documentation

def canonical(path, headers):
    names = sorted(headers)
    return "\n".join(["GET", path, ""] + [f"{n}:{headers[n]}" for n in names] + ["", ";".join(names), sha("")])
def to_sign(text, stamp, region):
    return "\n".join(["AWS4-HMAC-SHA256", stamp, f"{stamp[:8]}/{region}/s3/aws4_request", sha(text)])
def signing_key(secret, day, region, service="s3"):
    key = ("AWS4" + secret).encode()
    for part in (day, region, service, "aws4_request"): key = mac(key, part)
    return key
def sign(path, headers, stamp, region="us-east-1", secret=SECRET):
    return mac(signing_key(secret, stamp[:8], region), to_sign(canonical(path, headers), stamp, region)).hex()

# AWS prints this request and its signature in the S3 API reference
AWS = {"host": "examplebucket.s3.amazonaws.com", "range": "bytes=0-9", "x-amz-content-sha256": sha(""), "x-amz-date": "20130524T000000Z"}
assert sign("/test.txt", AWS, "20130524T000000Z") == "f0e8bdb87c964420e857bd35b5d6ed310bd44f0170aba48dd91039c6036bdb41"

STAMP = "20261118T090512Z"
READ = {"host": "marola-seatmaps.s3.us-east-1.amazonaws.com", "x-amz-content-sha256": sha(""), "x-amz-date": STAMP,
        "x-amz-security-token": "IQoJb3JpZ2luX2VjEXAMPLE"}
if sys.argv[1:] == ["bench"]:
    def cost(work, n=20000):
        best = 9
        for _ in range(5):
            t = time.perf_counter()
            for _ in range(n): work()
            best = min(best, (time.perf_counter() - t) / n)
        return best * 1e6
    text, key = to_sign(canonical("/venue-17.json", READ), STAMP, "us-east-1"), signing_key(SECRET, STAMP[:8], "us-east-1")
    print(f"derive the signing key, 4 HMACs   {cost(lambda: signing_key(SECRET, STAMP[:8], 'us-east-1')):6.1f} µs")
    print(f"sign one request with a ready key {cost(lambda: mac(key, to_sign(canonical('/venue-17.json', READ), STAMP, 'us-east-1'))):6.1f} µs")
    raise SystemExit
if sys.argv[1:] == ["request"]:
    print("GET /venue-17.json HTTP/1.1")
    for name, value in READ.items(): print(f"{name}: {value}")
    print(f"authorization: AWS4-HMAC-SHA256\n    Credential=ASIAIOSFODNN7EXAMPLE/{STAMP[:8]}/us-east-1/s3/aws4_request,\n"
          f"    SignedHeaders={';'.join(sorted(READ))},\n    Signature={sign('/venue-17.json', READ, STAMP)}")
    raise SystemExit
print("--- canonical request\n" + canonical("/venue-17.json", READ))
print("--- string to sign\n" + to_sign(canonical("/venue-17.json", READ), STAMP, "us-east-1"))
print("--- signature")
print("venue-17.json              ", sign("/venue-17.json", READ, STAMP))
print("venue-18.json              ", sign("/venue-18.json", READ, STAMP))
print("signed for another region  ", sign("/venue-17.json", READ, STAMP, "eu-west-1"))
