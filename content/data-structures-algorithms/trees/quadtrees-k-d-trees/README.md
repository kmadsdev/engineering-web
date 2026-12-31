<!-- HP-04.25 | plan | M -->
# Quadtrees & k-d Trees
`HP-04.25` [Data Structures & Algorithms](../../README.md) › Data Structures › Trees

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Sorting needs one line, and space has two or more. The page goes from one cut through a set of points to galaxies, game worlds and search engines, and to the number of dimensions where the whole idea stops working.

**Needs**: [Binary Search Trees](../binary-search-trees/README.md), [Quicksort & Quickselect](../../sorting-selection/quicksort-quickselect/README.md). **Leads to**: [Geospatial Indexes (Geohash, R-Tree, H3)](../../../data-storage/index-types/geospatial-indexes/README.md), [Vector Indexes (HNSW, IVF)](../../../data-storage/index-types/vector-indexes/README.md), [Computational Geometry](../../math-bits/computational-geometry/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Space Partitioning -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Space Partitioning</h3></td>
    <td><code>SP-01</code></td><td>Quadtree vs k-d Tree</td><td>Four fixed squares are simple, two halves at the median are balanced</td></tr>
    <tr><td><code>SP-02</code></td><td>Median Construction</td><td>n log n with selection, and a tree without pointers</td></tr>
    <tr><td><code>SP-03</code></td><td>Leaf Bucket Size</td><td>Why scanning a small bucket beats going deeper</td></tr>
    <tr><td><code>SP-04</code></td><td>Morton Order</td><td>Morton order makes a quadtree out of a sorted array</td></tr>
    <!-- Spatial Queries -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Spatial Queries</h3></td>
    <td><code>SQ-05</code></td><td>Nearest-Neighbor Search</td><td>Descend, then check whether the circle crosses the cut</td></tr>
    <tr><td><code>SQ-06</code></td><td>Range Search</td><td>The bound for ranges in 2 dimensions, and its proof idea</td></tr>
    <tr><td><code>SQ-07</code></td><td>Curse of Dimensionality</td><td>In 20 dimensions the nearest and farthest are almost equally far</td></tr>
    <!-- Dynamic & Extended Objects -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Dynamic & Extended Objects</h3></td>
    <td><code>DE-08</code></td><td>Rebuild vs Update</td><td>A million taxis update every 4 s, and rebuilding is cheaper</td></tr>
    <tr><td><code>DE-09</code></td><td>Uniform Grids</td><td>When points are spread evenly, two divisions beat every tree</td></tr>
    <tr><td><code>DE-10</code></td><td>Bounding Volume Hierarchies</td><td>Boxes inside boxes, for shapes with a size instead of points</td></tr>
    <!-- Simulation, Search & Graphics -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Simulation, Search & Graphics</h3></td>
    <td><code>SS-11</code></td><td>Barnes-Hut Simulation</td><td>Treating a far cluster as one star turns n² into n log n</td></tr>
    <tr><td><code>SS-12</code></td><td>Collision Detection</td><td>Broad phase first, exact geometry for the survivors</td></tr>
    <tr><td><code>SS-13</code></td><td>Lucene BKD Trees</td><td>How a search engine indexes numbers and places</td></tr>
    <tr><td><code>SS-14</code></td><td>Ray Tracing Acceleration</td><td>Why graphics chips have hardware for walking boxes</td></tr>
    <!-- Degenerate Cases -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Degenerate Cases</h3></td>
    <td><code>DC-15</code></td><td>Coincident Points</td><td>The recursion that never ends when 9 taxis share a spot</td></tr>
    <tr><td><code>DC-16</code></td><td>Spherical Coordinates</td><td>Longitude 180, the poles and where the map services take over</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-17</code></td><td>Spatial Structure Comparison</td><td>Build, query, update and best dimension of 6 designs</td></tr>
    <tr><td><code>RF-18</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Compare**: One coordinate against one cut
- [L1] **Cell**: A rectangle that holds a few points
- [L2] **Tree**: Cuts at fixed places or at the median
- [L3] **Query**: Go down, then prove the other side is too far
- [L4] **Dimension**: At 20 of them almost nothing can be skipped
- [L5] **World**: Maps, physics engines and ray tracing

## Reference set
1,000,000 taxis as pairs of 4-byte floats, 8 MB, on REF-M

## Running example
The nearest of 8 taxis to one passenger, with every discarded branch marked
