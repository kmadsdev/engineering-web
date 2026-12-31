# Exercise 3: where may the tunnel lead? Run: python3 answer3.py
import ipaddress

INSIDE = [ipaddress.ip_network(n) for n in ("0.0.0.0/8", "10.0.0.0/8", "100.64.0.0/10", "127.0.0.0/8", "169.254.0.0/16",
          "172.16.0.0/12", "192.168.0.0/16", "224.0.0.0/3", "::/127", "64:ff9b::/96", "fc00::/7", "fe80::/10", "ff00::/8")]

def may_go(address, port):                          # asked with the address that the proxy connects to, not with the name
    a = ipaddress.ip_address(address)
    a = getattr(a, "ipv4_mapped", None) or a        # ::ffff:10.30.0.17 is 10.30.0.17
    return port == 443 and not any(a in n for n in INSIDE if n.version == a.version)

if __name__ == "__main__":
    for address, port in (("198.51.100.80", 443), ("198.51.100.80", 25), ("10.30.0.17", 443), ("127.0.0.1", 443),
                          ("169.254.169.254", 443), ("::ffff:10.30.0.17", 443), ("2001:db8:80::80", 443)):
        print(f"{address:18} {port:3}  {'yes' if may_go(address, port) else 'no'}")
