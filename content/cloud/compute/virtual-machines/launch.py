"""The clock of one launch, and of the same launch with a prepared image.
Run: python3 launch.py          All durations are set values of the page."""
import base64, sys

STEPS = [  # who, what, seconds, minute 0 to 20 in the hotel is second 0 to 60 here
    ("control plane", "checks, picks a host, answers 'pending'", 1),
    ("control plane", "sends the order to the host", 1),
    ("host card", "connects network card and disk", 3),
    ("hypervisor", "gives memory and vCPUs, state 'running'", 1),
    ("guest", "boots kernel and services", 9),
    ("guest", "works through the user data", 30),
    ("guest", "starts the checkout program", 6),
    ("load balancer", "two good checks, then the first order", 9),
]
PREPARED = {"works through the user data": 2}

def clock(change={}):
    t, rows = 0, []
    for who, what, s in STEPS:
        s = change.get(what, s)
        rows.append((t, t + s, who, what))
        t += s
    return rows

USER_DATA = """#!/bin/bash
dnf install -y java-21-amazon-corretto-headless
aws s3 cp s3://marola-releases/checkout.jar /opt/
systemctl enable --now checkout
"""

def request():
    raw = USER_DATA.encode()
    print(f"UserData={base64.b64encode(raw).decode()[:64]}...")
    print(f"{len(raw)} bytes, {len(base64.b64encode(raw))} as Base64, limit {16 * 1024} before Base64")

def main():
    print("seconds   hotel minute  who            what")
    for a, b, who, what in clock():
        print(f"{a:>3} - {b:<3} {b / 3:>9.1f}     {who:<14} {what}")
    full, short = clock()[-1][1], clock(PREPARED)[-1][1]
    print(f"script at boot {full} s, prepared image {short} s")
    print(f"provider {clock()[3][1]} s, your side {full - clock()[3][1]} s = {(full - 6) / full:.0%}")
    peak = 31.7                                     # orders per second at Marola's peak
    print(f"orders that arrive while one machine starts: {full * peak:.0f} or {short * peak:.0f}")
    assert full == 1 + 1 + 3 + 1 + 9 + 30 + 6 + 9 == 60 and short == 32

if __name__ == "__main__":
    request() if sys.argv[1:] == ["request"] else main()
