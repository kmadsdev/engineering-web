<!-- AD-07.107 | plan | M -->
# Design Maps & Navigation (Google Maps)
`AD-07.107` [System Design](../../README.md) › System Design Practice Problems › Hard System Problems

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

What only this problem teaches is preparation, days of computing so that a question takes a millisecond, and then traffic that spoils it. The page starts with one road segment of 80 m and its speed right now and ends with a million drivers whose routes change the traffic they were computed from.

**Needs**: [Shortest Paths (Dijkstra, Bellman-Ford, A*)](../../../data-structures-algorithms/graph-algorithms/shortest-paths/README.md). **Leads to**: [Arrival Time Prediction](../../../internet-platforms/dispatch-logistics/arrival-time-prediction/README.md), [Route Optimization](../../../internet-platforms/dispatch-logistics/route-optimization/README.md), [Location Streams](../../../internet-platforms/dispatch-logistics/location-streams/README.md), [Precomputation & Lookup Tables](../../../data-structures-algorithms/optimization/precomputation-lookup-tables/README.md), [Design a Proximity Service (Yelp)](../../medium-system-problems/design-a-proximity-service/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Load Estimates -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Load Estimates</h3></td>
    <td><code>LE-01</code></td><td>Map Tile Counts</td><td>Four times more per zoom level, 4.4 trillion at level 21</td></tr>
    <tr><td><code>LE-02</code></td><td>Position Update Rate</td><td>Phones on the road times one point every 5 s</td></tr>
    <!-- Map Display -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Map Display</h3></td>
    <td><code>MD-03</code></td><td>Vector Tiles</td><td>Shapes instead of pictures, and drawing on the phone</td></tr>
    <tr><td><code>MD-04</code></td><td>Tile Pyramid & Caching</td><td>Which levels exist in advance and which are made on demand</td></tr>
    <!-- Routing -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Routing</h3></td>
    <td><code>RO-05</code></td><td>Road Graph</td><td>Nodes, segments, turns and forbidden turns as bytes</td></tr>
    <tr><td><code>RO-06</code></td><td>Dijkstra & A* on a Continent</td><td>How many nodes the exact search visits</td></tr>
    <tr><td><code>RO-07</code></td><td>Contraction Hierarchies</td><td>Shortcuts that cut the search to a few hundred nodes</td></tr>
    <tr><td><code>RO-08</code></td><td>Live Weights & Customizable Routing</td><td>Prepared shape, changing speeds</td></tr>
    <tr><td><code>RO-09</code></td><td>Alternative Routes</td><td>Different enough to be worth showing</td></tr>
    <!-- Traffic & Arrival Time -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Traffic & Arrival Time</h3></td>
    <td><code>TA-10</code></td><td>Map Matching</td><td>Turning a noisy point into a position on a road</td></tr>
    <tr><td><code>TA-11</code></td><td>Segment Speed Estimation</td><td>From a few slow phones to a red line</td></tr>
    <tr><td><code>TA-12</code></td><td>Arrival Time</td><td>Summing segments, or a model, and what the route needs from it</td></tr>
    <tr><td><code>TA-13</code></td><td>Rerouting</td><td>When a better way is worth a new instruction</td></tr>
    <!-- Architecture -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Architecture</h3></td>
    <td><code>AR-14</code></td><td>Route Request Path</td><td>From two points to spoken turns, with times</td></tr>
    <tr><td><code>AR-15</code></td><td>Navigation API & Segment Records</td><td>Calls and rows with real values</td></tr>
    <tr><td><code>AR-16</code></td><td>Offline Packs</td><td>A country in 400 MB, without a server</td></tr>
    <tr><td><code>AR-17</code></td><td>Navigation Diagram</td><td>Tiles, routing, positions, traffic, map edits</td></tr>
    <!-- Failures & Scale -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Failures & Scale</h3></td>
    <td><code>FS-18</code></td><td>Google Maps Hacks, 2020</td><td>99 phones in a handcart and a traffic jam that never was</td></tr>
    <tr><td><code>FS-19</code></td><td>Route Feedback Loops</td><td>A village street that became a detour for thousands</td></tr>
    <tr><td><code>FS-20</code></td><td>Cost per Route & per Tile</td><td>What preparation costs and what it saves</td></tr>
    <tr><td><code>FS-21</code></td><td>Billion-Phone Traffic Ingestion</td><td>What changes at 100 times the positions</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-22</code></td><td>Code Lab</td><td>Dijkstra against contraction hierarchies on a small road graph</td></tr>
    <tr><td><code>RF-23</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Segment**: 80 m, two directions, a speed
- [L1] **Crossing**: A turn that costs more than the road
- [L2] **Tile**: A square of the world in 20 KB
- [L3] **Route**: 40,000 segments chosen among billions
- [L4] **Jam**: Seen by phones that move slowly
- [L5] **Continent**: Shortcuts computed in advance
- [L6] **City**: Drivers who all get the same advice

## Reference map
500 M road nodes, 1.2 B segments, 50 M trips per day, positions every 5 s, 21 zoom levels

## Running example
Lisbon to Berlin at 07:40 on a Friday, 2,800 km, with an accident near Paris nine hours later
