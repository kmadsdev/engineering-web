# What one packet, one connection and one request cost a balancer on one core. Needs cc and openssl 3. Run: python3 cost.py
import os, re, shutil, subprocess, tempfile
here = os.path.dirname(os.path.abspath(__file__))
sdk = "/Library/Developer/CommandLineTools/SDKs/MacOSX26.5.sdk"       # some Macs have a newer one that the linker can't read
if os.path.exists(sdk): os.environ.setdefault("SDKROOT", sdk)
ssl = next(p for p in ("/opt/homebrew/bin/openssl", shutil.which("openssl")) if p and os.path.exists(p))
with tempfile.TemporaryDirectory() as d:
    subprocess.run(["cc", "-O2", os.path.join(here, "cost.c"), "-o", d + "/cost"], check=True)
    rule, table, small, large = map(float, subprocess.run([d + "/cost"], check=True, capture_output=True, text=True).stdout.split()[:4])
def speed(*what):
    return subprocess.run([ssl, "speed", "-seconds", "1", *what], check=True, capture_output=True, text=True).stdout
sign = float(re.search(r"\((?:nistp256|prime256v1)\)\s+\S+\s+\S+\s+([\d.]+)", speed("ecdsap256")).group(1))
dh = float(re.search(r"\(X25519\)\s+\S+\s+([\d.]+)", speed("ecdhx25519")).group(1))
gcm = float(re.search(r"(?m)^AES-128-GCM\s+([\d.]+)k", speed("-bytes", "16384", "-evp", "aes-128-gcm")).group(1)) * 1000
seal = 29_250 / gcm * 1e6
hand = 1e6 / sign + 2 * 1e6 / dh                      # one signature, one new key (counted like an exchange), one exchange
print(f"per packet      rule from the five numbers   {rule:>8.1f} ns")
print(f"                find 1 of 1,000,000 entries  {table:>8.1f} ns")
print(f"per connection  one signature (P-256)        {1e6 / sign:>8.1f} us")
print(f"                two key steps (X25519)       {2e6 / dh:>8.1f} us")
print(f"per request     pass on 1,000 bytes          {small / 1000:>8.1f} us")
print(f"                pass on 29,250 bytes         {large / 1000:>8.1f} us")
print(f"                seal 29,250 bytes (AES-GCM)  {seal:>8.1f} us, {gcm / 1e9:.1f} GB/s")
work = hand / 10 + (small + large) / 1000 + seal
print(f"one request with a tenth of a handshake: {work:.1f} us, so {1e6 / work:,.0f} per second and core at best")
print(f"as many packets by the table in that time: {work * 1000 / table:,.0f}")
