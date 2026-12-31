"""One message as Amazon SQS hands it out for the second time. The fields are those of the API reference, the values are ours. Run: python3 message.py"""
import hashlib, json
body = json.dumps({"event": "order 7001 placed", "product": "kettle", "pieces": 1}, separators=(",", ":"))
sent = 1_786_114_800_000                                     # Friday, August 7, 2026, 15:00:00 UTC, in ms since 1970
message = {"MessageId": "219f8380-5770-4cc2-8c3e-5c715e145f5e", "ReceiptHandle": "AQEBaZ+j5qUo...", "MD5OfBody": hashlib.md5(body.encode()).hexdigest(),
           "Body": body, "Attributes": {"SentTimestamp": str(sent), "ApproximateFirstReceiveTimestamp": str(sent + 12), "ApproximateReceiveCount": "2"}}
print(json.dumps(message, indent=2))
