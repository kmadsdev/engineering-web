# Ports reserved per machine: 1,000 machines behind one cloud NAT, 10 of them busy, all to one destination.
# Run: python3 fleet.py
PORTS = 64512                                                   # per address and protocol
QUIET, BUSY = 990, 10
QUIET_NEEDS, RATE, HOLD = 10, 5, 120.3                          # ports; new connections/s; 0.3 s of work + 120 s of rest

need = RATE * HOLD
print(f"a busy machine needs {RATE} x {HOLD} = {need:.0f} ports, a quiet one {QUIET_NEEDS}")
print(f"all together {QUIET * QUIET_NEEDS + BUSY * need:,.0f} of {PORTS:,}")
print("reserved each   addresses needed   busy: refused   ports in use, of all reserved")
for reserved in 64, 128, 256, 512, 1024:
    addresses = -(-(QUIET + BUSY) // (PORTS // reserved))
    used = QUIET * min(QUIET_NEEDS, reserved) + BUSY * min(need, reserved)
    refused = max(0, 1 - reserved / need)
    print(f"{reserved:13,} {addresses:18} {100 * refused:13.0f} % {100 * used / (reserved * (QUIET + BUSY)):15.1f} %")
assert round(100 * (1 - 64 / 601.5)) == 89
for rest in 120, 150, 30, 60:
    rate = 64 / (rest + 0.3)
    print(f"64 ports, rest {rest:3} s: 64 / {rest + 0.3} = {rate:.2f} new connections a second, {100 * (1 - rate / RATE):.0f} % refused")
