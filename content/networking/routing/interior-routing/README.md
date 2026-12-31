<!-- NW-11.19 | plan | M -->
# Interior Routing (OSPF)
`NW-11.19` [Networking](../../README.md) › Network Foundations › Routing

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

OSPF floods small facts about links until all routers hold the same graph, then each computes its own shortest paths. The page goes from a hello packet to a single wrong link weight that helped take down a national phone network.

**Needs**: [Routing Tables](../routing-tables/README.md), [Shortest Paths (Dijkstra, Bellman-Ford, A*)](../../../data-structures-algorithms/graph-algorithms/shortest-paths/README.md). **Leads to**: [Equal-Cost Multipath (ECMP)](../equal-cost-multipath/README.md), [Wide-Area Links (MPLS, SD-WAN)](../wide-area-links/README.md), [BGP & Autonomous Systems](../bgp-autonomous-systems/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Link-State Database -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Link-State Database</h3></td>
    <td><code>LS-01</code></td><td>Neighbor Adjacencies</td><td>Seven neighbor states, and the MTU mismatch that sticks in one of them</td></tr>
    <tr><td><code>LS-02</code></td><td>Link-State Advertisements</td><td>Header of 20 bytes, sequence number, age and link list</td></tr>
    <tr><td><code>LS-03</code></td><td>Reliable Flooding</td><td>How a change crosses the network without TCP and without looping</td></tr>
    <tr><td><code>LS-04</code></td><td>Designated Routers</td><td>Why ten routers on one Ethernet don't form 45 adjacencies</td></tr>
    <!-- Shortest Path Calculation -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Shortest Path Calculation</h3></td>
    <td><code>SP-05</code></td><td>Dijkstra's Algorithm in OSPF</td><td>The tree from R1, computed by hand and then after the cut</td></tr>
    <tr><td><code>SP-06</code></td><td>Areas & Summaries</td><td>What a border hides, and why area 0 must stay in one piece</td></tr>
    <tr><td><code>SP-07</code></td><td>Link Cost Engineering</td><td>Moving traffic by changing one number, and the links it overloads</td></tr>
    <!-- Convergence -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Convergence</h3></td>
    <td><code>CO-08</code></td><td>Convergence Timeline</td><td>Detect, flood, compute, install, with milliseconds for each</td></tr>
    <tr><td><code>CO-09</code></td><td>Micro-Loops</td><td>Two routers that update at different moments and pass a packet back and forth</td></tr>
    <tr><td><code>CO-10</code></td><td>Loop-Free Alternates</td><td>Loop-free alternates that act before the network agrees</td></tr>
    <!-- In Production -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>In Production</h3></td>
    <td><code>PR-11</code></td><td>IS-IS, OSPF or BGP</td><td>What carriers, companies and data centers chose, and why</td></tr>
    <tr><td><code>PR-12</code></td><td>T-Mobile US Outage, June 2020</td><td>A wrong link weight, a failed link and 12 hours of lost calls</td></tr>
    <tr><td><code>PR-13</code></td><td>Router Draining</td><td>Maximum metric first, then the screwdriver</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-14</code></td><td>Packet & LSA Types</td><td>Protocol 89, five packets, the advertisement types that matter</td></tr>
    <tr><td><code>RF-15</code></td><td>Sources</td><td>RFC 2328, 5340, 5286, the FCC report of 2020 and convergence studies</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Cost**: 16 bits per link, usually derived from its speed
- [L1] **Hello**: A packet every 10 s that says who else was heard
- [L2] **Advertisement**: One router's links, with a sequence number and an age
- [L3] **Database**: The same graph in every router
- [L4] **Tree**: Shortest paths from one root, recomputed after each change
- [L5] **Area**: A border behind which details are hidden
- [L6] **Backbone**: Hundreds of routers that must never disagree for long

## Reference area
6 routers R1 to R6, 8 links with costs 1 to 10, area 0, hello 10 s, dead 40 s, BFD at 3 × 50 ms

## Running example
The link R2 to R4 is cut, and traffic moves to R3 while a call is running
