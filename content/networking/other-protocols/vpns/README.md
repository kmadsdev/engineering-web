<!-- NW-11.58 | plan | M -->
# VPNs (IPsec, WireGuard)
`NW-11.58` [Networking](../../README.md) › Network Protocols › Other Protocols

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A VPN is a virtual network card that encrypts what it sends. The page wraps one ping in WireGuard and in IPsec byte by byte, moves a laptop between networks, and ends with companies that stopped trusting the inside of the tunnel.

**Needs**: [Packet Encapsulation](../../network-models/packet-encapsulation/README.md), [MTU & Fragmentation](../../network-models/mtu-fragmentation/README.md), [Key Exchange (Diffie-Hellman)](../../../security/cryptographic-primitives/key-exchange/README.md). **Leads to**: [Hybrid Links (Direct Connect, Site-to-Site VPN)](../../../cloud/cloud-networking/hybrid-links/README.md), [Zero Trust Network Access (ZTNA)](../../../security/network-security/zero-trust-network-access/README.md), [Wide-Area Links (MPLS, SD-WAN)](../../routing/wide-area-links/README.md), [SSH](../ssh/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Tunnel Packet Format -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Tunnel Packet Format</h3></td>
    <td><code>TP-01</code></td><td>WireGuard Data Packet</td><td>Type, receiver, counter and tag by offset, 60 bytes in total</td></tr>
    <tr><td><code>TP-02</code></td><td>ESP Tunnel Mode</td><td>SPI, sequence, padding and tag, and the same ping in it</td></tr>
    <tr><td><code>TP-03</code></td><td>Traffic Metadata</td><td>Sizes, timing and endpoints after encryption</td></tr>
    <!-- Key Exchange -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Key Exchange</h3></td>
    <td><code>KE-04</code></td><td>WireGuard Handshake</td><td>WireGuard's handshake and what each step proves</td></tr>
    <tr><td><code>KE-05</code></td><td>IKEv2</td><td>Negotiation in two exchanges, and the price of choice</td></tr>
    <tr><td><code>KE-06</code></td><td>Rekeying</td><td>Rekeying without a gap in the traffic</td></tr>
    <!-- Tunnel Routing -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Tunnel Routing</h3></td>
    <td><code>TR-07</code></td><td>Cryptokey Routing</td><td>Allowed addresses as routing table and as filter</td></tr>
    <tr><td><code>TR-08</code></td><td>Full vs Split Tunnel</td><td>What goes through the office, and what the office pays for it</td></tr>
    <tr><td><code>TR-09</code></td><td>Routing Loop Prevention</td><td>Why the outer packet must not enter its own interface</td></tr>
    <tr><td><code>TR-10</code></td><td>VPN Roaming</td><td>Coffee shop to train without a reconnect</td></tr>
    <!-- Performance -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Performance</h3></td>
    <td><code>PE-11</code></td><td>Encryption Cost</td><td>Hardware AES against ChaCha20, one core and many</td></tr>
    <tr><td><code>PE-12</code></td><td>TCP over TCP</td><td>Two retransmission timers that fight each other</td></tr>
    <!-- Security Limits -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Security Limits</h3></td>
    <td><code>SL-13</code></td><td>VPN Leaks</td><td>DNS, IPv6 and DHCP option 121 past an active tunnel</td></tr>
    <tr><td><code>SL-14</code></td><td>Gateway Vulnerabilities</td><td>Why an appliance at the edge was so often the way in</td></tr>
    <tr><td><code>SL-15</code></td><td>Zero Trust Alternatives</td><td>What per-application access replaced, and where a VPN is still right</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-16</code></td><td>WireGuard, IPsec & OpenVPN</td><td>Lines of code, overhead, handshake, throughput and roaming</td></tr>
    <tr><td><code>RF-17</code></td><td>Sources</td><td>The WireGuard paper, RFC 4303, 7296, 8221 and kernel documentation</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Counter**: 8 bytes per packet that make replay useless
- [L1] **Packet**: A ping with 60 bytes of wrapping and 12 of padding
- [L2] **Handshake**: Two messages of 148 and 92 bytes
- [L3] **Interface**: A network card that exists only in software
- [L4] **Peer**: A public key and the addresses it may use
- [L5] **Company**: Laptops, sites and clouds behind one or two gateways
- [L6] **Internet**: Networks that slow, block or spy on tunnels

## Reference tunnel
Laptop 10.99.0.2 to office 10.20.0.0/16 through 203.0.113.7, UDP 51820, MTU 1420

## Running example
One 84-byte ping from the laptop to 10.20.7.200, in clear, in WireGuard and in ESP
