"""Three cursors that companies print in their documentation, opened with one line of Python. Run: python3 cursors.py"""
import base64, datetime

for who, cursor in (("Slack", "dXNlcjpVMEc5V0ZYTlo="),
                    ("Zendesk", "MTU4MDc1Mzc5OC4wfHw0MzJ8"),
                    ("GitLab", "eyJuYW1lIjoiRmxpZ2h0anMiLCJpZCI6IjI2IiwiX2tkIjoibiJ9")):
    raw = base64.b64decode(cursor)
    print(f"{who:<8} {len(cursor)} characters hold {len(raw)} bytes")
    print(f"  bytes  {raw[:12].hex(' ')} ...")
    print(f"  text   {raw.decode()}")
print("1580753798 seconds after 1 January 1970:", datetime.datetime.fromtimestamp(1580753798, datetime.timezone.utc))
