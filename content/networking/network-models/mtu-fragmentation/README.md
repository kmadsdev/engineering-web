<!-- NW-11.05 | plan | M -->
# MTU & Fragmentation
`NW-11.05` [Networking](../../README.md) › Network Foundations › Network Models

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Every link has a largest packet, and nobody tells the sender which one is smallest along the path. The page goes from a 13-bit offset field to a VPN that opens every small website and freezes on every large one.

**Needs**: [Packet Encapsulation](../packet-encapsulation/README.md), [ICMP](../../ip-addressing/icmp/README.md). **Leads to**: [VPNs (IPsec, WireGuard)](../../other-protocols/vpns/README.md), [Software-Defined & Overlay Networks (VXLAN)](../../routing/software-defined-overlay-networks/README.md), [QUIC](../../udp-quic/quic/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- IP Fragmentation -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>IP Fragmentation</h3></td>
    <td><code>IF-01</code></td><td>Identification, Flags & Offset</td><td>How 4000 bytes become three fragments, with the header of each</td></tr>
    <tr><td><code>IF-02</code></td><td>Fragment Reassembly</td><td>What the receiver stores, for how long, and what one missing piece costs</td></tr>
    <tr><td><code>IF-03</code></td><td>IPv6 Fragment Header</td><td>Why routers no longer cut, and what the 8-byte fragment header is for</td></tr>
    <tr><td><code>IF-04</code></td><td>Fragments & ECMP</td><td>Why pieces without ports take another path and die at firewalls</td></tr>
    <!-- Path MTU -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Path MTU</h3></td>
    <td><code>PM-05</code></td><td>Path MTU Discovery</td><td>DF bit, ICMP type 3 code 4, and the next-hop MTU in bytes 6 and 7</td></tr>
    <tr><td><code>PM-06</code></td><td>PMTUD Black Holes</td><td>Handshake works, first full packet vanishes, and nothing is logged</td></tr>
    <tr><td><code>PM-07</code></td><td>Packetization Layer Path MTU Discovery</td><td>How TCP and QUIC test sizes with packets they can afford to lose</td></tr>
    <tr><td><code>PM-08</code></td><td>MSS Clamping</td><td>How a router lies in the SYN so that the ends never send too much</td></tr>
    <!-- Packet Sizes in Practice -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Packet Sizes in Practice</h3></td>
    <td><code>PS-09</code></td><td>1500-Byte Ethernet MTU</td><td>Where the number comes from and why it can't be raised on the internet</td></tr>
    <tr><td><code>PS-10</code></td><td>Jumbo Frames</td><td>Fewer packets per gigabyte, and the one switch that was forgotten</td></tr>
    <tr><td><code>PS-11</code></td><td>Tunnel MTU Calculation</td><td>The MTU inside VXLAN, WireGuard, PPPoE and GRE, computed</td></tr>
    <tr><td><code>PS-12</code></td><td>QUIC Minimum Datagram Size</td><td>A handshake size that must cross nearly every path</td></tr>
    <!-- Attacks & Diagnosis -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Attacks & Diagnosis</h3></td>
    <td><code>AT-13</code></td><td>Fragment Attacks</td><td>Teardrop, overlapping pieces and DNS poisoning through the second fragment</td></tr>
    <tr><td><code>AT-14</code></td><td>MTU Troubleshooting</td><td>ping with DF, tracepath and the capture that proves it</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-15</code></td><td>MTU Table</td><td>Link types and tunnels with their payload in bytes</td></tr>
    <tr><td><code>RF-16</code></td><td>Sources</td><td>RFC 791, 1191, 8200, 8201, 8899 and 8900</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Flag**: DF and MF, two bits next to a 13-bit offset
- [L1] **Fragment**: A piece whose offset counts in units of 8 bytes
- [L2] **Reassembly buffer**: Memory held for up to 30 s for pieces that may never come
- [L3] **Path**: The smallest MTU of 14 links decides
- [L4] **Middlebox**: A firewall that throws away the only error message
- [L5] **Data center**: 9000-byte frames that must be right on every port
- [L6] **Internet**: A de facto packet size of 1500 since 1980s Ethernet

## Reference path
Two hosts with 1500-byte MTU and a WireGuard tunnel of 1420 in the middle, one firewall that drops ICMP

## Running example
A 1500-byte packet with the DF bit meets the 1420-byte tunnel, first with ICMP working and then without
