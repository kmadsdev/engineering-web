"""What ticket-pdf costs. Prices of December 23, 2026, Northern Virginia, x86, no free tier. Run: python3 costs.py [part]"""
import sys

GBS, REQUEST = 0.0000166667, 0.20 / 1e6                         # Lambda, dollars per GB-second and per request
KEPT = 0.0000041667                                             # provisioned concurrency, per GB-second
VM = 0.192 * 730                                                # REF-VM, 4 vCPU, 16 GiB, a month
WEB_CPU, WEB_GBS, WEB_REQUEST = 0.0000276944, 0.0000036667, 0.30 / 1e6      # Web Functions, on Arm
READ, DRAW, STORE = 0.020, 0.110, 0.050                         # seconds at 1,024 MB, only DRAW computes
VCPU = 1024 / 1769                                              # what 1,024 MB buys
CPU = DRAW * VCPU                                               # vCPU-seconds of one PDF
MONTH = 730 * 3600

def one(seconds=READ + DRAW + STORE, gb=1.0): return seconds * gb * GBS + REQUEST
def function(calls, **how): return calls * one(**how)

def month():
    print("calls a month   function   one machine   two machines")
    for m in (1, 10, 43.8, 50, 87.6, 150):
        calls = m * 1e6
        print(f"{m:9.1f} M  {function(calls):10,.2f}  {VM:12,.2f}  {2*VM:13,.2f}")
    even = VM / one()
    print(f"equal at {even/1e6:.1f} M = {even/MONTH:.1f} calls/s, the machine is then {even/MONTH*CPU/4:.0%} busy")

def drawing():                                                  # the same function without any waiting
    even = VM / one(DRAW)
    print(f"if it only draws: equal at {even/1e6:.1f} M, the machine is then {even/MONTH*CPU/4:.0%} busy")

def peak():
    each = 4 / CPU
    n = -(-1200 // each)
    print(f"one machine draws {each:.1f} PDFs/s, 1,200/s need {n:.0f} machines = ${n*VM:,.2f} a month")
    print(f"216 sandboxes kept warm: ${216*MONTH*KEPT:,.2f} a month, for two hours ${216*7200*KEPT:.2f}")

def memory():
    print("memory     vCPU  drawing   whole call  $ per million   pure drawing, $ per million")
    for mb in (512, 1024, 1769, 3538):
        cpu = mb / 1769
        draw = CPU / min(cpu, 1)                                # one thread can't use more than one vCPU
        print(f"{mb:5,} MB  {cpu:5.2f}  {draw*1000:4.0f} ms  {(READ+draw+STORE)*1000:7.0f} ms"
              f"  {1e6*one(READ+draw+STORE, mb/1024):13.2f}  {1e6*one(draw, mb/1024):13.2f}")

def waiting():
    for seconds in (0.180, 0.430, 2.0):
        print(f"{seconds*1000:5.0f} ms a call: {50*seconds:5.1f} M GB-seconds, ${function(50e6, seconds=seconds):8,.2f} a month")

def web():
    cpu, requests = 50e6 * CPU * WEB_CPU, 50e6 * WEB_REQUEST
    for gb in (212 / 1024, 2):                                  # used by one sandbox that's always there
        memory = gb * MONTH * WEB_GBS
        print(f"CPU ${cpu:.2f} + {gb:.2f} GB in one sandbox ${memory:.2f} + requests ${requests:.2f} = ${cpu+memory+requests:.2f}")

assert round(function(50e6), 2) == 160.00 and round(VM, 2) == 140.16
assert round(one() * 1e6, 2) == 3.20 and round(CPU * 1000, 1) == 63.7
if __name__ == "__main__":
    parts = dict(month=month, drawing=drawing, peak=peak, memory=memory, waiting=waiting, web=web)
    for name in sys.argv[1:] or parts:
        parts[name]()
