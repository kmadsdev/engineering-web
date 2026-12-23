<!-- AD-07.98 | plan | M -->
# Design a Proximity Service (Yelp)
`AD-07.98` [System Design](../../README.md) › System Design Practice Problems › Medium System Problems

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

What only this problem teaches is space, two dimensions that must become one key. The page starts with two restaurants 30 m apart on two sides of a cell border and ends with a map where Manhattan and the Sahara need different cells.

**Needs**: [Geospatial Indexes (Geohash, R-Tree, H3)](../../../data-storage/index-types/geospatial-indexes/README.md). **Leads to**: [Quadtrees & k-d Trees](../../../data-structures-algorithms/trees/quadtrees-k-d-trees/README.md), [Location Streams](../../../internet-platforms/dispatch-logistics/location-streams/README.md), [Design Maps & Navigation (Google Maps)](../../hard-system-problems/design-maps-navigation/README.md), [Hot Partitions](../../../distributed-systems/shard-operations/hot-partitions/README.md), [Rider & Driver Matching](../../../internet-platforms/dispatch-logistics/rider-driver-matching/README.md), [Design a Dating App (Tinder)](../design-a-dating-app/README.md).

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
    <td><code>LE-01</code></td><td>Search & Update Rates</td><td>Why the index can live in memory</td></tr>
    <tr><td><code>LE-02</code></td><td>Index Memory</td><td>200 M places on one machine</td></tr>
    <!-- Spatial Keys -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Spatial Keys</h3></td>
    <td><code>SK-03</code></td><td>Latitude & Longitude Indexes</td><td>Why latitude and longitude alone read a stripe around the world</td></tr>
    <tr><td><code>SK-04</code></td><td>Grid Cell Choice</td><td>Squares, strings or hexagons, judged by this search and not in general</td></tr>
    <tr><td><code>SK-05</code></td><td>Cell Boundary Problem</td><td>Two neighbors with nothing in common in their names</td></tr>
    <tr><td><code>SK-06</code></td><td>Adaptive Cell Size</td><td>Splitting cells by what's in them</td></tr>
    <!-- Search -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Search</h3></td>
    <td><code>SE-07</code></td><td>Radius Search Path</td><td>Cells, candidates, distance, filter, rank, with counts</td></tr>
    <tr><td><code>SE-08</code></td><td>Radius Expansion & Early Stop</td><td>Growing the circle, and stopping early</td></tr>
    <tr><td><code>SE-09</code></td><td>Distance, Rating & Opening Hours</td><td>Three wishes in one order</td></tr>
    <tr><td><code>SE-10</code></td><td>Incremental Search while Moving</td><td>Reusing the answer of 50 m ago</td></tr>
    <!-- Architecture -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Architecture</h3></td>
    <td><code>AR-11</code></td><td>Place & Cell Tables, API & Diagram</td><td>Place, cell and review records with real values</td></tr>
    <tr><td><code>AR-12</code></td><td>Index Update Path</td><td>From an edit to every copy of the index</td></tr>
    <tr><td><code>AR-13</code></td><td>Sharding by Region vs Place ID</td><td>What a city does to a machine, and what a search does to all</td></tr>
    <!-- Failures & Scale -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Failures & Scale</h3></td>
    <td><code>FS-14</code></td><td>Foursquare Outage, October 2010</td><td>How uneven check-ins filled one shard and took 11 hours</td></tr>
    <tr><td><code>FS-15</code></td><td>Outdated Opening Hours</td><td>Data that is wrong for reasons no system sees</td></tr>
    <tr><td><code>FS-16</code></td><td>Cost per Million Searches</td><td>Memory, processors and map tiles</td></tr>
    <tr><td><code>FS-17</code></td><td>Moving Objects</td><td>Things that move, and why this index is then the wrong one</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-18</code></td><td>Code Lab</td><td>1 M places, one search, three kinds of index</td></tr>
    <tr><td><code>RF-19</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Coordinate**: Two numbers, about 1 m precise
- [L1] **Cell**: A string of 6 characters, about 1.2 km by 0.6 km
- [L2] **Search**: Nine cells, 300 candidates, 20 answers
- [L3] **City**: 100,000 places in 10 km
- [L4] **Index**: 200 M places in a few gigabytes
- [L5] **Planet**: Mostly sea

## Reference service
200 M places, 500 M searches per day, radius of 0.5 to 20 km, places change 1 % per day

## Running example
Coffee within 500 m of a corner in Lisbon, at 08:40, with the best one just across a cell border
