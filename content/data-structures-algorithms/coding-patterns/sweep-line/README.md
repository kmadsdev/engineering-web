<!-- HP-04.75 | plan | M -->
# Sweep Line
`HP-04.75` [Data Structures & Algorithms](../../README.md) › Problem Solving › Coding Patterns

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Move a line across the plane and note only the moments when something changes. The page goes from one start event and one end event to maps with millions of borders and the checks that every chip must pass before it's made.

**Needs**: [Merge Intervals](../merge-intervals/README.md), [Self-Balancing Trees (AVL, Red-Black)](../../trees/self-balancing-trees/README.md). **Leads to**: [Computational Geometry](../../math-bits/computational-geometry/README.md), [Segment & Fenwick Trees](../../trees/segment-fenwick-trees/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Event Model -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Event Model</h3></td>
    <td><code>EM-01</code></td><td>Event Points</td><td>Nothing happens between events, the invariant that allows jumping</td></tr>
    <tr><td><code>EM-02</code></td><td>Event Tie-Breaking</td><td>End before start, and how the rule changes 3 rooms into 4</td></tr>
    <tr><td><code>EM-03</code></td><td>Active Set</td><td>Counter, heap, tree or segment tree</td></tr>
    <!-- Event Processing Cost -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Event Processing Cost</h3></td>
    <td><code>EP-04</code></td><td>Event Sorting</td><td>A sort of 16 MB, then a scan, and radix sort as the shortcut</td></tr>
    <!-- Interval & Rectangle Problems -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Interval & Rectangle Problems</h3></td>
    <td><code>IR-05</code></td><td>Maximum Overlap</td><td>The busiest moment, cars needed at the peak, and which minute it was</td></tr>
    <tr><td><code>IR-06</code></td><td>Skyline Problem</td><td>A heap of heights with buildings that ended long ago</td></tr>
    <tr><td><code>IR-07</code></td><td>Rectangle Union Area</td><td>Counting overlap once with a tree over the heights</td></tr>
    <!-- Intersection Detection -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Intersection Detection</h3></td>
    <td><code>ID-08</code></td><td>Bentley-Ottmann Algorithm</td><td>Only neighbors can meet, k crossings in (n + k) log n</td></tr>
    <tr><td><code>ID-09</code></td><td>Dynamic Events</td><td>Crossings found on the way, and rounding that reorders them</td></tr>
    <tr><td><code>ID-10</code></td><td>Sweep and Prune</td><td>A million boxes sorted on one axis, and what games do per frame</td></tr>
    <!-- Maps, Chips & Sessions -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Maps, Chips & Sessions</h3></td>
    <td><code>MC-11</code></td><td>Map Overlay</td><td>Land use with flood zones, and slivers along shared borders</td></tr>
    <tr><td><code>MC-12</code></td><td>Design Rule Checking</td><td>Minimum distances between billions of shapes</td></tr>
    <tr><td><code>MC-13</code></td><td>Concurrent Session Counts</td><td>Sessions in SQL with a running sum</td></tr>
    <!-- Sweep Line Limits -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Sweep Line Limits</h3></td>
    <td><code>SL-14</code></td><td>Large Active Sets</td><td>Long rides make the set as big as the input</td></tr>
    <tr><td><code>SL-15</code></td><td>Higher Dimensions</td><td>What replaces the line, and why trees take over</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-16</code></td><td>Sweep Line Problem Catalog</td><td>8 problems with event order, structure and cost</td></tr>
    <tr><td><code>RF-17</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Event**: A time and a +1 or -1
- [L1] **Tie**: Two events at one moment, and a rule for who goes first
- [L2] **Active set**: Only what the line touches now
- [L3] **Sweep**: Sorted events, each handled once
- [L4] **Plane**: Shapes against shapes without testing all pairs
- [L5] **Industry**: Maps, chips and window systems

## Reference input
1,000,000 rides with start and end time, and 100,000 rectangles, on REF-M

## Running example
Five rides, 10 events, and the moment when the most cars were needed
