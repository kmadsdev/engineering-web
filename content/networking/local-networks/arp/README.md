<!-- NW-11.07 | plan | S -->
# ARP
`NW-11.07` [Networking](../../README.md) › Network Foundations › Local Networks

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

ARP is one shouted question and one quiet answer, 28 bytes each, with no proof of anything. The page follows the first ping of a machine and ends with failover systems that depend on the same missing security.

**Needs**: [Ethernet & MAC Addresses](../ethernet-mac-addresses/README.md). **Leads to**: [Switches & VLANs](../switches-vlans/README.md), [Gateway Redundancy (VRRP, HSRP)](../../network-hardware/gateway-redundancy/README.md), [DHCP](../dhcp/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Address Resolution -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Address Resolution</h3></td>
    <td><code>AR-01</code></td><td>ARP Packet Format</td><td>Who is asked, who asks, and why the sender's address is in the question</td></tr>
    <tr><td><code>AR-02</code></td><td>Next-Hop Selection</td><td>The mask decides whose MAC is requested, the printer's or the router's</td></tr>
    <tr><td><code>AR-03</code></td><td>Neighbor States in Linux</td><td>Reachable, stale, delay, probe and failed, with their timers</td></tr>
    <tr><td><code>AR-04</code></td><td>Neighbor Table Overflow</td><td>What a kernel does when a subnet has more hosts than cache slots</td></tr>
    <!-- Unsolicited ARP & Alternatives -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Unsolicited ARP & Alternatives</h3></td>
    <td><code>UA-05</code></td><td>Gratuitous ARP</td><td>How a standby takes over an address within milliseconds</td></tr>
    <tr><td><code>UA-06</code></td><td>ARP Spoofing</td><td>How one forged reply puts an attacker between laptop and gateway</td></tr>
    <tr><td><code>UA-07</code></td><td>ARP Suppression</td><td>How VXLAN switches and clouds answer without flooding</td></tr>
    <tr><td><code>UA-08</code></td><td>Neighbor Discovery in IPv6</td><td>Why the same job uses ICMPv6 and multicast instead</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-09</code></td><td>Commands & Glossary</td><td>ip neigh, arping, and terms with an everyday image</td></tr>
    <tr><td><code>RF-10</code></td><td>Sources</td><td>RFC 826, 4861, 5227 and kernel neighbor documentation</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Field**: A 2-byte opcode, 1 for a question and 2 for an answer
- [L1] **Message**: 28 bytes directly in a frame with EtherType 0x0806
- [L2] **Cache entry**: An address pair with a state and a timer
- [L3] **Subnet**: Everyone hears the question, one answers
- [L4] **Gateway**: One MAC address through which all other networks are reached
- [L5] **Cloud**: A hypervisor that answers for a million machines without broadcasting

## Reference LAN
10.20.0.0/24, laptop .10, printer .20, gateway .1, one switch, 50 hosts

## Running example
The first ping from 10.20.0.10 to 10.20.0.20 after boot, including the two frames before it
