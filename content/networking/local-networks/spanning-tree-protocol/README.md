<!-- NW-11.11 | plan | S -->
# Spanning Tree Protocol
`NW-11.11` [Networking](../../README.md) › Network Foundations › Local Networks

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Ethernet frames have no hop limit, so one loop repeats a broadcast forever. The page reads the 35-byte message with which switches elect a root, and ends with networks that were redesigned to need no tree at all.

**Needs**: [Switches & VLANs](../switches-vlans/README.md). **Leads to**: [Spine-Leaf Topology](../../routing/spine-leaf-topology/README.md), [Equal-Cost Multipath (ECMP)](../../routing/equal-cost-multipath/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Loop Prevention -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Loop Prevention</h3></td>
    <td><code>LP-01</code></td><td>Broadcast Loops</td><td>Copies per second in a triangle, computed from frame size and speed</td></tr>
    <tr><td><code>LP-02</code></td><td>Root Bridge Election</td><td>How three switches compare 8 bytes and agree without a coordinator</td></tr>
    <tr><td><code>LP-03</code></td><td>BPDU Format</td><td>Root ID, cost, bridge ID, port and four timers</td></tr>
    <!-- Convergence -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Convergence</h3></td>
    <td><code>CO-04</code></td><td>Port States & Rapid STP</td><td>Listening and learning timers, then the proposal handshake of RSTP</td></tr>
    <tr><td><code>CO-05</code></td><td>Topology Change Notifications</td><td>Why one flapping access port empties every MAC table</td></tr>
    <!-- Production Networks -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Production Networks</h3></td>
    <td><code>PN-06</code></td><td>BPDU Guard & Root Guard</td><td>BPDU guard, root guard, and the desk switch that became root</td></tr>
    <tr><td><code>PN-07</code></td><td>Beth Israel Deaconess Outage, 2002</td><td>How a tree wider than 7 hops stopped a hospital's network</td></tr>
    <tr><td><code>PN-08</code></td><td>Loop-Free Alternatives (MLAG, TRILL, Routed Fabrics)</td><td>MLAG, TRILL and routed fabrics, and where a tree still runs</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-09</code></td><td>Timers & Path Costs</td><td>Hello, max age, forward delay and cost per link speed</td></tr>
    <tr><td><code>RF-10</code></td><td>Sources</td><td>IEEE 802.1D, 802.1w, Perlman 1985 and the hospital's case study</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Bridge ID**: 2 bytes of priority and 6 of MAC, the lowest wins
- [L1] **BPDU**: 35 bytes sent every 2 s to a multicast address
- [L2] **Port role**: Root, designated or blocked
- [L3] **Tree**: One path between any two switches, the rest is dark
- [L4] **Outage**: Up to 50 s until a blocked port may forward
- [L5] **Data center**: A fabric where every link carries traffic instead

## Reference loop
Three switches A, B and C in a triangle of 1 Gbit/s links, bridge priorities 4096, 32768, 32768

## Running example
The cable between A and B is cut, and the blocked port between B and C must open
