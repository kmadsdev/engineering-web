<!-- HP-04.63 | plan | M -->
# Computational Geometry
`HP-04.63` [Data Structures & Algorithms](../../README.md) › Algorithms › Math & Bits

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Almost everything in the plane can be built from one question, whether three points turn left or right. The page goes from the sign of one small determinant to maps, chips and graphics cards, and shows how a rounding error in the last bit can destroy a whole shape.

**Needs**: [Floating Point (IEEE 754)](../../../languages-compilers/data-representation/floating-point/README.md). **Leads to**: [Sweep Line](../../coding-patterns/sweep-line/README.md), [Quadtrees & k-d Trees](../../trees/quadtrees-k-d-trees/README.md), [Geospatial Indexes (Geohash, R-Tree, H3)](../../../data-storage/index-types/geospatial-indexes/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Orientation Tests -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Orientation Tests</h3></td>
    <td><code>OT-01</code></td><td>Orientation Predicate</td><td>Two multiplications and a sign</td></tr>
    <tr><td><code>OT-02</code></td><td>Segment Intersection</td><td>Four turns, and the special case of touching ends</td></tr>
    <tr><td><code>OT-03</code></td><td>Shoelace Formula</td><td>Area from a walk around the border, and what a negative area means</td></tr>
    <!-- Numerical Robustness -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Numerical Robustness</h3></td>
    <td><code>NR-04</code></td><td>Floating-Point Orientation Errors</td><td>Points that are left and right at once, on a grid of results</td></tr>
    <tr><td><code>NR-05</code></td><td>Adaptive Precision Predicates</td><td>Filter first, exact later, Shewchuk's tests that cost little when clear</td></tr>
    <tr><td><code>NR-06</code></td><td>Integer Coordinates & Snapping</td><td>Millimeters in 64 bits, and shapes that change slightly</td></tr>
    <!-- Polygons & Hulls -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Polygons & Hulls</h3></td>
    <td><code>PH-07</code></td><td>Point in Polygon</td><td>Counting crossings, and the ray that hits a corner</td></tr>
    <tr><td><code>PH-08</code></td><td>Convex Hull</td><td>The rubber band, by one sort and a stack that only turns left</td></tr>
    <tr><td><code>PH-09</code></td><td>Voronoi & Delaunay Diagrams</td><td>The nearest shop for every place, and the triangles behind it</td></tr>
    <tr><td><code>PH-10</code></td><td>Polygon Union & Clipping</td><td>Why polygon union is the hardest routine in a map library</td></tr>
    <!-- Geofences, GPUs & Chips -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Geofences, GPUs & Chips</h3></td>
    <td><code>GG-11</code></td><td>Geofencing</td><td>Boxes first, then the corners, with the cost of each</td></tr>
    <tr><td><code>GG-12</code></td><td>Triangle Rasterization</td><td>Three turns per pixel, and the rule for shared edges</td></tr>
    <tr><td><code>GG-13</code></td><td>Design Rule Checking</td><td>Distances between billions of rectangles</td></tr>
    <!-- Spherical Geometry -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Spherical Geometry</h3></td>
    <td><code>SG-14</code></td><td>Planar Approximation Error</td><td>Error by distance, from a street to an ocean</td></tr>
    <tr><td><code>SG-15</code></td><td>Antimeridian Crossing</td><td>A box from 179 to -179 that covers the whole world</td></tr>
    <!-- Invalid Geometry -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Invalid Geometry</h3></td>
    <td><code>IG-16</code></td><td>Self-Intersecting Polygons</td><td>Invalid polygons, and what a spatial database does with them</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-17</code></td><td>Geometric Predicates</td><td>12 tests with cost and their degenerate cases</td></tr>
    <tr><td><code>RF-18</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Sign**: Left, right or exactly on the line
- [L1] **Rounding**: 53 bits that must decide about zero
- [L2] **Segment**: Two points and what lies between
- [L3] **Polygon**: A closed chain with an inside
- [L4] **Map**: Thousands of shapes that share borders
- [L5] **Service**: Zones, geofences and chips with billions of rectangles

## Reference shapes
A delivery zone with 12 corners and 1,000,000 addresses, coordinates in 8-byte floats

## Running example
Is the address (3, 2) inside a zone with 6 corners, and does the courier's route cross it
