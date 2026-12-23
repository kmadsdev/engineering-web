"""Step 4, break it: a space in the wrong place. The file is "premiere plan.pdf", the wire carries "%20".
Run: python3 step4.py"""
from urllib.parse import quote, quote_plus
from step1 import mac, sha, signing_key, SECRET, TEST

def seal(written_path):
    lines = ["GET", written_path, "", *(f"{n}:{v}" for n, v in TEST.items()), "", "host;x-amz-date", sha(b"")]
    text = "\n".join(["AWS4-HMAC-SHA256", TEST["x-amz-date"], "20150830/us-east-1/service/aws4_request",
                      sha("\n".join(lines).encode())])
    return mac(signing_key(SECRET, "20150830", "us-east-1", "service"), text).hex()

# AWS's own test: the path "/example space/", encoded once
assert seal(quote("/example space/")) == "652487583200325589f1fba4c7e578f72c47cb61beeca81406b39ddec1366741"

wire = quote("/premiere plan.pdf")                      # what the server receives
s3, others = seal(wire), seal(quote(wire))              # S3 seals it as it came, the others encode it once more
word = lambda ok: "fits" if ok else "refused"
print(f"on the wire: {wire}\n\n{'what the program sealed':28}{'S3':10}other services")
for path in ("/premiere plan.pdf", quote_plus("/premiere plan.pdf", "/"), wire, quote(wire)):
    print(f"{path:28}{word(seal(path) == s3):10}{word(seal(path) == others)}")
