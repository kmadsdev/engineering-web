<!-- HP-05.152 | plan | S -->
# Multi-Threaded Merge Sort
`HP-05.152` [Low-Level Design](../../README.md) › LLD Practice Problems › Concurrency Problems

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Splitting is easy to parallelize, and the last merge isn't. The page goes from two sorted runs to a merge that is itself cut in pieces.

**Needs**: [Merge Sort](../../../data-structures-algorithms/sorting-selection/merge-sort/README.md), [Fork-Join & Work Stealing](../../execution-models/fork-join-work-stealing/README.md). **Leads to**: [External Sorting](../../../data-structures-algorithms/sorting-selection/external-sorting/README.md), [Concurrency vs Parallelism](../../concurrency-basics/concurrency-vs-parallelism/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Decomposition -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Decomposition</h3></td>
    <td><code>DE-01</code></td><td>Recursive Tasks</td><td>One thread per half, and the million threads of a naive version</td></tr>
    <tr><td><code>DE-02</code></td><td>Sequential Cutoff</td><td>Where to stop splitting, found by measuring</td></tr>
    <tr><td><code>DE-03</code></td><td>Shared Scratch Buffer</td><td>One array for all, and why the pieces never collide</td></tr>
    <!-- Speedup Limit -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Speedup Limit</h3></td>
    <td><code>SL-04</code></td><td>Serial Final Merge</td><td>A span of 2n, and the ceiling it puts on 10 cores</td></tr>
    <tr><td><code>SL-05</code></td><td>Parallel Merge</td><td>Cutting two runs at the same rank with binary search</td></tr>
    <tr><td><code>SL-06</code></td><td>Memory Bandwidth Ceiling</td><td>When cores wait for the bus</td></tr>
    <!-- Measurement -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Measurement</h3></td>
    <td><code>ME-07</code></td><td>Speedup Curve</td><td>1 to 10 threads with and without parallel merge</td></tr>
    <tr><td><code>ME-08</code></td><td>Performance and Efficiency Cores</td><td>Equal pieces on unequal cores</td></tr>
    <!-- Correctness -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Correctness</h3></td>
    <td><code>CO-09</code></td><td>Stability Under Parallelism</td><td>Which side wins a tie at a cut</td></tr>
    <tr><td><code>CO-10</code></td><td>Exceptions in Subtasks</td><td>A comparator that fails in thread 6</td></tr>
    <!-- Library Comparison -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Library Comparison</h3></td>
    <td><code>LC-11</code></td><td>Arrays.parallelSort</td><td>What the JDK does, and from which size</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-12</code></td><td>Complete Solution</td><td>C and Java, with output</td></tr>
    <tr><td><code>RF-13</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Compare and copy**: One step of a merge
- [L1] **Run**: A sorted piece that fits in a cache
- [L2] **Task**: A half that another thread may take
- [L3] **Merge tree**: 27 levels, of which the top ones hurt
- [L4] **Memory bus**: 400 MB that all cores read

## Reference array
100 million 4-byte integers, 400 MB, 1 to 10 threads

## Running example
The last merge of two runs of 50 million, done by one thread and then by eight
