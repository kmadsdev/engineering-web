<!-- NW-11.21 | plan | M -->
# Equal-Cost Multipath (ECMP)
`NW-11.21` [Networking](../../README.md) › Network Foundations › Routing

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

When 8 paths cost the same, a router hashes five fields and takes the remainder. The page computes that hash, counts the collisions, and ends with GPU clusters where one unlucky hash slows a training run for thousands of cards.

**Needs**: [Routing Tables](../routing-tables/README.md). **Leads to**: [Spine-Leaf Topology](../spine-leaf-topology/README.md), [Layer 4 vs Layer 7 Balancing](../../load-balancing/layer-4-vs-layer-7-balancing/README.md), [GPU Interconnects (NVLink, InfiniBand)](../../../hardware-silicon/buses-interconnects/gpu-interconnects/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Flow Hashing -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Flow Hashing</h3></td>
    <td><code>FH-01</code></td><td>Five-Tuple Hashing</td><td>The tuple, the CRC and the remainder, worked for one flow</td></tr>
    <tr><td><code>FH-02</code></td><td>Per-Flow vs Per-Packet Balancing</td><td>What TCP does when packet 7 overtakes packet 6</td></tr>
    <tr><td><code>FH-03</code></td><td>Hash Polarization</td><td>Why the second tier uses only half its links if it hashes the same way</td></tr>
    <!-- Load Imbalance -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Load Imbalance</h3></td>
    <td><code>LI-04</code></td><td>Hash Collisions</td><td>16 flows on 8 links, with the odds that no link gets more than 2</td></tr>
    <tr><td><code>LI-05</code></td><td>Elephant & Mouse Flows</td><td>Many small flows average out, four large ones don't</td></tr>
    <tr><td><code>LI-06</code></td><td>Tunnel Entropy</td><td>How VXLAN's source port saves the hash that the tunnel hid</td></tr>
    <!-- Topology Changes -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Topology Changes</h3></td>
    <td><code>TC-07</code></td><td>Resilient Hashing</td><td>How many flows move with a plain remainder and with resilient hashing</td></tr>
    <tr><td><code>TC-08</code></td><td>Weighted ECMP</td><td>Weighted groups, and what a missing cable does two tiers away</td></tr>
    <!-- Adaptive Load Balancing -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Adaptive Load Balancing</h3></td>
    <td><code>AL-09</code></td><td>Flowlet Switching</td><td>Moving a flow in a pause longer than the path difference</td></tr>
    <tr><td><code>AL-10</code></td><td>Packet Spraying</td><td>Why AI fabrics accept reordering and repair it in the NIC</td></tr>
    <tr><td><code>AL-11</code></td><td>Gray Failure Localization</td><td>One path of 64 drops 1 %, and 1.5 % of connections suffer</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-12</code></td><td>Code Lab</td><td>Simulate collisions and compare with the formula</td></tr>
    <tr><td><code>RF-13</code></td><td>Sources</td><td>RFC 2992, 6438, 7690, the CONGA and flowlet papers, and vendor hash documents</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Hash input**: 13 bytes of addresses, ports and protocol
- [L1] **Bucket**: One of 8 entries that point to a next hop
- [L2] **Flow**: A connection that must stay on one link to stay in order
- [L3] **Link**: Full while its neighbor is half empty
- [L4] **Fabric**: The same choice repeated at every tier
- [L5] **Cluster**: Thousands of GPUs that wait for the slowest flow

## Reference fabric
32 leaves, 8 spines, 100 Gbit/s uplinks, 48 hosts of 25 Gbit/s per leaf

## Running example
16 flows of 25 Gbit/s that leave one leaf over 8 uplinks, placed by a real hash
