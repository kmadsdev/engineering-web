<!-- NW-11.23 | plan | M -->
# Wide-Area Links (MPLS, SD-WAN)
`NW-11.23` [Networking](../../README.md) › Network Foundations › Routing

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A 20-bit label in front of a packet decides its road before any router reads the address. The page swaps labels across a carrier, then shows why many companies replaced that carrier with two internet lines and software.

**Needs**: [Routing Tables](../routing-tables/README.md), [Interior Routing (OSPF)](../interior-routing/README.md). **Leads to**: [Quality of Service (QoS)](../quality-of-service/README.md), [VPNs (IPsec, WireGuard)](../../other-protocols/vpns/README.md), [Hybrid Links (Direct Connect, Site-to-Site VPN)](../../../cloud/cloud-networking/hybrid-links/README.md), [Secure Access Service Edge (SASE)](../../../security/network-security/secure-access-service-edge/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Label Switching -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Label Switching</h3></td>
    <td><code>LS-01</code></td><td>MPLS Label Format</td><td>Label, class, bottom-of-stack and TTL in 4 bytes</td></tr>
    <tr><td><code>LS-02</code></td><td>Push, Swap & Pop</td><td>One payment packet across five routers with its label at each</td></tr>
    <tr><td><code>LS-03</code></td><td>Label Distribution</td><td>LDP, RSVP-TE and BGP, and what each one knows about the path</td></tr>
    <tr><td><code>LS-04</code></td><td>MPLS Layer 3 VPNs</td><td>How one core carries thousands of overlapping private networks</td></tr>
    <!-- Traffic Engineering -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Traffic Engineering</h3></td>
    <td><code>TE-05</code></td><td>Bandwidth-Aware Path Placement</td><td>Why shortest paths leave half the ocean cables empty</td></tr>
    <tr><td><code>TE-06</code></td><td>Fast Reroute</td><td>A second label prepared before the fiber is cut</td></tr>
    <tr><td><code>TE-07</code></td><td>Segment Routing</td><td>The path written into the packet, so that the core forgets it</td></tr>
    <!-- SD-WAN -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>SD-WAN</h3></td>
    <td><code>SW-08</code></td><td>Path Measurement</td><td>Loss, delay and jitter per tunnel, and the threshold that moves a call</td></tr>
    <tr><td><code>SW-09</code></td><td>Application-Aware Routing</td><td>One branch, two lines, and the rules that sort them</td></tr>
    <tr><td><code>SW-10</code></td><td>Packet Duplication</td><td>Sending a call twice over two bad lines</td></tr>
    <tr><td><code>SW-11</code></td><td>Private Circuit Guarantees</td><td>Guarantees on the private circuit against odds on the internet</td></tr>
    <!-- Cost & Failure -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Cost & Failure</h3></td>
    <td><code>CF-12</code></td><td>MPLS vs Internet Cost</td><td>Mbit/s per month under both designs, with the appliances</td></tr>
    <tr><td><code>CF-13</code></td><td>Label Path Black Holes</td><td>A broken label path that drops customers while every ping answers</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-14</code></td><td>Glossary</td><td>LER, LSR, FEC, pseudowire, underlay, SASE</td></tr>
    <tr><td><code>RF-15</code></td><td>Sources</td><td>RFC 3031, 3032, 4364, 4379, 8402, and the SWAN and B4 papers</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Label**: 20 bits, valid on one link only
- [L1] **Shim**: 4 bytes between Ethernet and IP, stacked if needed
- [L2] **Label switch**: One exact lookup, swap, send
- [L3] **Path**: A tunnel across a carrier, with a reserved detour
- [L4] **Branch router**: A box that measures two lines and picks one per application
- [L5] **Company**: One private network rented from many carriers
- [L6] **Backbone**: Links of 100 Gbit/s and more, filled by a program

## Reference company
80 branches, 2 data centers, MPLS at 50 Mbit/s or 2 internet lines of 500 Mbit/s per branch

## Running example
A card payment and a software update leave the same branch at the same second
