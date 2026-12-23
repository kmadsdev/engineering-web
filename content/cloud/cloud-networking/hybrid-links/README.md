<!-- NW-13.25 | plan | M -->
# Hybrid Links (Direct Connect, Site-to-Site VPN)
`NW-13.25` [Cloud](../../README.md) › Cloud Services › Cloud Networking

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A private link is a physical fiber in a building where your router and the provider's router stand in different cages. The page starts at the light level on that fiber and at the IPsec tunnel that replaces it for less money, and ends at the day one excavator shows whether the second path was really a second path.

**Needs**: [VPNs (IPsec, WireGuard)](../../../networking/other-protocols/vpns/README.md), [BGP & Autonomous Systems](../../../networking/routing/bgp-autonomous-systems/README.md), [MTU & Fragmentation](../../../networking/network-models/mtu-fragmentation/README.md). **Leads to**: [VPC Peering & Transit Gateways](../vpc-peering-transit-gateways/README.md), [Public, Private, Hybrid & Multi-Cloud](../../cloud-models/public-private-hybrid-multi-cloud/README.md), [Wide-Area Links (MPLS, SD-WAN)](../../../networking/routing/wide-area-links/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Dedicated Connections -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Dedicated Connections</h3></td>
    <td><code>DC-01</code></td><td>Cross-Connects & Demarcation</td><td>Who owns each meter between Hamburg and the region</td></tr>
    <tr><td><code>DC-02</code></td><td>Provisioning Steps (LOA-CFA)</td><td>Order, letter of authority, cross-connect, light, BGP</td></tr>
    <tr><td><code>DC-03</code></td><td>Public, Private & Transit Virtual Interfaces</td><td>What public, private and transit mean for routes</td></tr>
    <!-- Site-to-Site VPN -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Site-to-Site VPN</h3></td>
    <td><code>ST-04</code></td><td>VPN Tunnel Throughput</td><td>Why one flow can't go faster, and how several tunnels share</td></tr>
    <tr><td><code>ST-05</code></td><td>IPsec Overhead & MTU</td><td>How tunnel headers stop large packets and leave small ones alive</td></tr>
    <!-- BGP over Hybrid Links -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>BGP over Hybrid Links</h3></td>
    <td><code>BO-06</code></td><td>BGP Path Selection</td><td>Prefix length, AS path and local preference in the provider's order</td></tr>
    <tr><td><code>BO-07</code></td><td>Advertised Prefix Limits</td><td>What happens when the warehouse announces too much</td></tr>
    <tr><td><code>BO-08</code></td><td>Link Failure Detection (BFD)</td><td>How fast a dead link is noticed with BGP timers and with BFD</td></tr>
    <!-- Link Redundancy -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Link Redundancy</h3></td>
    <td><code>LR-09</code></td><td>Path Diversity</td><td>Questions that uncover a common point of failure</td></tr>
    <tr><td><code>LR-10</code></td><td>Failover to a Smaller Link</td><td>Which traffic is dropped first when 10 Gbit/s fail over to 1.25</td></tr>
    <tr><td><code>LR-11</code></td><td>MACsec & Link Encryption</td><td>What a dedicated fiber protects against and what it doesn't</td></tr>
    <!-- Hybrid Link Cost -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Hybrid Link Cost</h3></td>
    <td><code>HL-12</code></td><td>Direct Connect vs VPN Break-Even</td><td>From how many TB per month Hamburg's fiber beats the VPN</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-13</code></td><td>Link Diagnostic Commands</td><td>A command list in the order that finds faults fastest</td></tr>
    <tr><td><code>RF-14</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-15</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Light**: A receive level in dBm, the first thing to check
- [L1] **Cross-connect**: A yellow cable between two cages, ordered by paper
- [L2] **VLAN and session**: One BGP neighbor per virtual interface
- [L3] **Tunnel**: About 1.25 Gbit/s of encrypted packets per flow
- [L4] **Path pair**: Two ways that share nothing, if someone checked
- [L5] **Contract**: Weeks of delivery, years of term

## Reference link
Hamburg warehouse, 10 Gbit/s dedicated link plus 2 VPN tunnels, 85 TB per month, 7 ms

## Running example
One stock update from a scanner in Hamburg to the inventory service in REF-R1
