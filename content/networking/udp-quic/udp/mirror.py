# Bytes out per byte in, and what an attack of 1.35 Tbit/s needs. Run: python3 mirror.py
ATTACK, PACKETS = 1.35e12, 126.9e6                          # GitHub, 28 February 2018
LIST = [("memcached", 10_000, 51_000), ("NTP", 556.9, 556.9), ("CLDAP", 56, 70), ("DNS", 28, 54), ("SSDP", 30.8, 30.8), ("this page's question", 52 / 36, 52 / 36)]


def speed(bits):
    return f"{bits / 1e9:.1f} Gbit/s" if bits >= 1e9 else f"{bits / 1e6:.0f} Mbit/s"


if __name__ == "__main__":
    print("service                      factor   forged questions needed")
    for name, low, high in LIST:
        span = f"{low:g} to {high:g}" if low != high else f"{low:.4g}"
        need = speed(ATTACK / low) + (f" to {speed(ATTACK / high)}" if low != high else "")
        print(f"{name:22}{span:>14}   {need}")
    print(f"bytes per packet at GitHub: {ATTACK / 8 / PACKETS:.0f}")
    full, rest = divmod(768_000, 1400)                      # one answer of memcached, in packets of 1,400 bytes
    wire = 768_000 + (full + (rest > 0)) * 66               # 38 Ethernet + 20 IP + 8 UDP around each
    print(f"on the wire: {full + (rest > 0)} packets, {wire} bytes for 84, factor {wire / 84:.0f} instead of {768_000 // 15}")
