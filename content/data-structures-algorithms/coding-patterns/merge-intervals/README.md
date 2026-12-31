<!-- HP-04.68 | plan | S -->
# Merge Intervals
`HP-04.68` [Data Structures & Algorithms](../../README.md) › Problem Solving › Coding Patterns

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Once ranges are sorted by their start, only the last merged one can still touch the next. The page goes from one compare of two ends to the kernel code that reassembles network streams, and to the packets that abused it.

**Needs**: [Greedy Algorithms](../../algorithm-paradigms/greedy-algorithms/README.md). **Leads to**: [Sweep Line](../sweep-line/README.md), [Segment & Fenwick Trees](../../trees/segment-fenwick-trees/README.md), [Retransmission](../../../networking/tcp/retransmission/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Overlap Rules -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Overlap Rules</h3></td>
    <td><code>OR-01</code></td><td>Interval Overlap Test</td><td>Six ways two ranges can lie, and the two compares that cover all of them</td></tr>
    <tr><td><code>OR-02</code></td><td>Half-Open Intervals</td><td>Why [9, 10) and [10, 11) save you from every plus one</td></tr>
    <tr><td><code>OR-03</code></td><td>Merge Invariant</td><td>Only the last merged range matters, and why that needs the sort</td></tr>
    <!-- Merge Cost -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Merge Cost</h3></td>
    <td><code>MC-04</code></td><td>Sorting Cost</td><td>20 million compares, then one pass over 8 MB</td></tr>
    <!-- Calendar Problems -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Calendar Problems</h3></td>
    <td><code>CP-05</code></td><td>Free/Busy Times</td><td>Merging a day, then reading the gaps for five people</td></tr>
    <tr><td><code>CP-06</code></td><td>Interval Insertion</td><td>Two binary searches and one move</td></tr>
    <tr><td><code>CP-07</code></td><td>Interval Subtraction</td><td>One booking that becomes two</td></tr>
    <!-- Kernel & Network Ranges -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Kernel & Network Ranges</h3></td>
    <td><code>KN-08</code></td><td>TCP Out-of-Order Queue</td><td>Ranges of bytes kept, merged with neighbors, and reported as holes</td></tr>
    <tr><td><code>KN-09</code></td><td>Virtual Memory Area Merging</td><td>Why the kernel joins mappings with equal rights</td></tr>
    <tr><td><code>KN-10</code></td><td>CIDR Aggregation</td><td>256 addresses in one line, and overlaps that hide a firewall rule</td></tr>
    <!-- Interval Vulnerabilities -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Interval Vulnerabilities</h3></td>
    <td><code>IV-11</code></td><td>SegmentSmack</td><td>Tiny out-of-order pieces that made a 2018 kernel search endlessly</td></tr>
    <tr><td><code>IV-12</code></td><td>Time Zones & Daylight Saving</td><td>A meeting that crosses midnight and ends before it starts</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-13</code></td><td>Interval Storage Options</td><td>List, tree or bitmap, by insert, merge and query cost</td></tr>
    <tr><td><code>RF-14</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Border**: Does 11:00 belong to both meetings or to one
- [L1] **Pair**: Two ranges overlap if each starts before the other ends
- [L2] **Sorted list**: Only the last result can still grow
- [L3] **Live set**: Ranges that arrive one at a time and in any order
- [L4] **Network stream**: Pieces of bytes that must become whole again

## Reference input
1,000,000 bookings as pairs of 4-byte seconds, 8 MB, on REF-M

## Running example
Meetings 9-10:30, 10-11, 11-12, 14-15 and 14:30-16 become the busy times of a day
