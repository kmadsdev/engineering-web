<!-- HP-04.64 | plan | S -->
# Two Pointers
`HP-04.64` [Data Structures & Algorithms](../../README.md) › Problem Solving › Coding Patterns

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Comparing all pairs is a walk over a square, and sorted input lets you walk along its edge instead. The page goes from one compare that rules out many pairs to the merge at the heart of search engines and database joins.

**Needs**: [Arrays & Dynamic Arrays](../../linear-structures/arrays-dynamic-arrays/README.md), [Loop Invariants](../../working-method/loop-invariants/README.md). **Leads to**: [Sliding Window](../sliding-window/README.md), [K-Way Merge](../k-way-merge/README.md), [Join Algorithms](../../../data-storage/query-performance/join-algorithms/README.md), [Inverted Indexes](../../../data-storage/index-types/inverted-indexes/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Correctness -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Correctness</h3></td>
    <td><code>CO-01</code></td><td>Staircase Search</td><td>Each step removes a full row or column from the square of pairs</td></tr>
    <tr><td><code>CO-02</code></td><td>Two-Pointer Invariant</td><td>Three lines, no answer lies outside the pointers, and why it stays true</td></tr>
    <tr><td><code>CO-03</code></td><td>Monotonicity Requirement</td><td>Sorted order, or any quantity that only moves one way</td></tr>
    <!-- Merge Performance -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Merge Performance</h3></td>
    <td><code>MP-04</code></td><td>Branch Mispredictions</td><td>Two million steps, a coin toss each, outweigh the compares</td></tr>
    <tr><td><code>MP-05</code></td><td>Branchless Merge</td><td>Moving both pointers by the result of a compare</td></tr>
    <tr><td><code>MP-06</code></td><td>Galloping Search</td><td>When one list is tiny, jumping wins from about 1 to 50</td></tr>
    <!-- Pair, Triple & Partition Problems -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Pair, Triple & Partition Problems</h3></td>
    <td><code>PT-07</code></td><td>Sorted Two Sum</td><td>The pair that sums to 100, with code, trace and proof on seven prices</td></tr>
    <tr><td><code>PT-08</code></td><td>3Sum</td><td>Fixing one, walking two, and skipping duplicates</td></tr>
    <tr><td><code>PT-09</code></td><td>In-Place Partition</td><td>Reader and writer in one array, as in removing deleted rows</td></tr>
    <!-- Joins, Search & Compaction -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Joins, Search & Compaction</h3></td>
    <td><code>JS-10</code></td><td>Posting List Intersection</td><td>Documents that contain both words, with skips</td></tr>
    <tr><td><code>JS-11</code></td><td>Merge Join</td><td>Two sorted tables, and the duplicates that force a step back</td></tr>
    <tr><td><code>JS-12</code></td><td>Two-Finger Compaction</td><td>Two fingers that move live objects into holes</td></tr>
    <!-- Invalid Inputs -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Invalid Inputs</h3></td>
    <td><code>II-13</code></td><td>Unsorted Input</td><td>Unsorted lists and negative numbers look the same and give wrong answers</td></tr>
    <!-- Reference -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-14</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Compare**: One result decides which end moves
- [L1] **Discarded row**: All pairs that can't work any more
- [L2] **Two streams**: Memory read in order, which the prefetcher loves
- [L3] **Merge**: n + m steps instead of n × m
- [L4] **Query engine**: Lists of documents and rows, joined by walking

## Reference input
Two sorted lists of 1,000,000 4-byte ids, 4 MB each, on REF-M

## Running example
Two prices that sum to 100 in the list 5, 12, 28, 41, 59, 72, 90
