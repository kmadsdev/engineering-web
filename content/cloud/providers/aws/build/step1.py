"""Step 1: press the seal. Signature Version 4 with the standard library.
Run: python3 step1.py        python3 step1.py launch"""
import hashlib, hmac, sys
from urllib.parse import quote

def sha(data): return hashlib.sha256(data).hexdigest()
def mac(key, text): return hmac.new(key, text.encode(), hashlib.sha256).digest()

def canonical(method, path, headers, body):
    names = sorted(headers)
    lines = [f"{n}:{headers[n].strip()}" for n in names]
    return "\n".join([method, quote(path), "", *lines, "", ";".join(names), sha(body)])

def signing_key(secret, day, region, service):
    key = ("AWS4" + secret).encode()
    for word in (day, region, service, "aws4_request"):
        key = mac(key, word)
    return key

def sign(secret, method, path, headers, body, region, service):
    stamp = headers["x-amz-date"]
    scope = f"{stamp[:8]}/{region}/{service}/aws4_request"
    text = "\n".join(["AWS4-HMAC-SHA256", stamp, scope, sha(canonical(method, path, headers, body).encode())])
    return scope, text, mac(signing_key(secret, stamp[:8], region, service), text).hex()

SECRET = "wJalrXUtnFEMI/K7MDENG+bPxRfiCYEXAMPLEKEY"      # AWS publishes this one for tests
TEST = {"host": "example.amazonaws.com", "x-amz-date": "20150830T123600Z"}
EXPECTED = "5fa00fa31553b73ebf1942676e86291e8372ff2a2260956d9b8aae1d763fbf31"

LAUNCH = (b"Action=RunInstances&Version=2016-11-15&InstanceType=m6i.xlarge&ImageId=ami-0a1b2c3d4e5f60718"
          b"&MinCount=6&MaxCount=6&ClientToken=premiere-lamps-1")
HEADERS = {"content-type": "application/x-www-form-urlencoded; charset=utf-8",
           "host": "ec2.us-east-1.amazonaws.com", "x-amz-date": "20261215T170000Z"}

if __name__ == "__main__" and sys.argv[1:] == ["launch"]:
    scope, text, seal = sign(SECRET, "POST", "/", HEADERS, LAUNCH, "us-east-1", "ec2")
    print("POST / HTTP/1.1")
    for name, value in HEADERS.items(): print(f"{name}: {value}")
    print(f"authorization: AWS4-HMAC-SHA256\n    Credential=AKIDEXAMPLE/{scope},"
          f"\n    SignedHeaders={';'.join(sorted(HEADERS))},\n    Signature={seal}")
    print(f"content-length: {len(LAUNCH)}\n\n" + LAUNCH.decode().replace("&", "\n&"))
elif __name__ == "__main__":
    scope, text, seal = sign(SECRET, "GET", "/", TEST, b"", "us-east-1", "service")
    print("1 canonical request\n" + canonical("GET", "/", TEST, b""))
    print("\n2 string to sign\n" + text)
    print("\n3 signing key\n" + signing_key(SECRET, "20150830", "us-east-1", "service").hex())
    print("\n4 signature\n" + seal)
    assert seal == EXPECTED
    print("the same as in AWS's test suite")
