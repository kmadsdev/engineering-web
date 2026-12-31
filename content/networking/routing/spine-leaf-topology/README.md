<!-- NW-11.25 | plan | M -->
# Spine-Leaf Topology
`NW-11.25` [Networking](../../README.md) › Network Foundations › Routing

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A telephone engineer proved in 1953 that small switches can act like one large one. The page wires a fabric cable by cable, counts its oversubscription, and grows it from one rack to a building full of GPUs.

**Needs**: [Switches & VLANs](../../local-networks/switches-vlans/README.md), [Equal-Cost Multipath (ECMP)](../equal-cost-multipath/README.md). **Leads to**: [Switching Chips & Forwarding Tables](../../network-hardware/switching-chips-forwarding-tables/README.md), [North-South vs East-West Traffic](../../service-proxies/north-south-vs-east-west-traffic/README.md), [Collective Communication (All-Reduce, NCCL)](../../../machine-learning/framework-internals/collective-communication/README.md), [Network Automation (NETCONF, gNMI)](../../network-hardware/network-automation/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Clos Topology -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Clos Topology</h3></td>
    <td><code>CT-01</code></td><td>Clos Networks</td><td>Why the big core switch became the most expensive bottleneck</td></tr>
    <tr><td><code>CT-02</code></td><td>Cabling & Port Count</td><td>Ports, links and optics for 1536 servers, computed</td></tr>
    <tr><td><code>CT-03</code></td><td>Oversubscription</td><td>1200 in, 800 out, and what the ratio does to a shuffle</td></tr>
    <tr><td><code>CT-04</code></td><td>Switch Radix & Fabric Size</td><td>Servers from radix, for two and three tiers</td></tr>
    <!-- Fabric Traffic -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Fabric Traffic</h3></td>
    <td><code>FT-05</code></td><td>Leaf-to-Leaf Path</td><td>Three switches, 8 paths, and where the microseconds go</td></tr>
    <tr><td><code>FT-06</code></td><td>Incast</td><td>40 servers answer at once and overflow one port in under a millisecond</td></tr>
    <tr><td><code>FT-07</code></td><td>East-West Volume</td><td>Why most bytes never leave the building</td></tr>
    <!-- Fabric Operations -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Fabric Operations</h3></td>
    <td><code>FO-08</code></td><td>Routed Fabrics & EVPN</td><td>One AS number per switch, or one large Ethernet with EVPN</td></tr>
    <tr><td><code>FO-09</code></td><td>Spine Maintenance</td><td>One eighth of capacity gone, nobody notices, if the hash agrees</td></tr>
    <tr><td><code>FO-10</code></td><td>Failure Domains</td><td>What dies with a cable, a leaf, a power feed and a config push</td></tr>
    <tr><td><code>FO-11</code></td><td>Dual-Homed Racks</td><td>What a second switch costs, and what a rack without one loses</td></tr>
    <tr><td><code>FO-12</code></td><td>Cabling Verification</td><td>How a fabric finds the two swapped cables among 20,000</td></tr>
    <!-- Hyperscale Fabrics -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Hyperscale Fabrics</h3></td>
    <td><code>HF-13</code></td><td>Jupiter</td><td>Google's fabric from merchant chips to optical switches without a spine</td></tr>
    <tr><td><code>HF-14</code></td><td>Rail-Optimized GPU Fabrics</td><td>Eight NICs per server, eight leaves, no oversubscription</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-15</code></td><td>Sizing Calculator</td><td>A script from radix and ratio to servers, switches, optics and watts</td></tr>
    <tr><td><code>RF-16</code></td><td>Sources</td><td>Clos 1953, Al-Fares 2008, Jupiter 2015 and 2022, RFC 7938, Meta's fabric posts</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Port**: 25 Gbit/s to a server, 100 Gbit/s to a spine
- [L1] **Leaf**: One switch per rack, 48 ports down and 8 up
- [L2] **Spine**: One switch that touches every rack
- [L3] **Path**: 8 equal ones between any two racks
- [L4] **Pod**: A block that is bought, built and drained as one
- [L5] **Building**: A third tier that joins the pods
- [L6] **Campus**: Buildings close enough to train one model

## Reference fabric
32 leaves with 48 × 25 Gbit/s down and 8 × 100 Gbit/s up, 8 spines, 1536 servers, 1.5 to 1 oversubscribed

## Running example
Server 1 in rack 1 copies 100 GB to server 1536 in rack 32 while one spine is rebooted
