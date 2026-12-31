<!-- HP-04.71 | plan | S -->
# Two Heaps
`HP-04.71` [Data Structures & Algorithms](../../README.md) › Problem Solving › Coding Patterns

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

One heap holds the smaller half with its largest on top, the other holds the larger half with its smallest on top. The page goes from two roots that face each other to the scheduler of Kubernetes, where one heap says what is urgent and the other when to try again.

**Needs**: [Heaps & Priority Queues](../../trees/heaps-priority-queues/README.md). **Leads to**: [Quantile Sketches (t-digest)](../../probabilistic-structures/quantile-sketches/README.md), [Top-K Elements](../top-k-elements/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Heap Balance -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Heap Balance</h3></td>
    <td><code>HB-01</code></td><td>Heap Invariants</td><td>Everything left is smaller, and the sizes match</td></tr>
    <tr><td><code>HB-02</code></td><td>Balanced Insertion</td><td>One path that keeps both promises without cases</td></tr>
    <tr><td><code>HB-03</code></td><td>Read & Write Cost</td><td>Compared with sorting again, and with a balanced tree</td></tr>
    <!-- Median & Budget Problems -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Median & Budget Problems</h3></td>
    <td><code>MB-04</code></td><td>Running Median</td><td>Five numbers, both heaps after each one</td></tr>
    <tr><td><code>MB-05</code></td><td>Sliding Window Median</td><td>Deleting from the middle, and the debt of lazy removal</td></tr>
    <tr><td><code>MB-06</code></td><td>Capital-Constrained Projects</td><td>One heap by price, one by profit, and capital that grows</td></tr>
    <!-- Schedulers & Order Books -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Schedulers & Order Books</h3></td>
    <td><code>SO-07</code></td><td>Kubernetes Scheduling Queue</td><td>Pods ready by priority, and waiting by retry time</td></tr>
    <tr><td><code>SO-08</code></td><td>Limit Order Book</td><td>An order book as two heaps that touch</td></tr>
    <!-- Two-Heap Limits -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Two-Heap Limits</h3></td>
    <td><code>TH-09</code></td><td>Arbitrary Percentiles</td><td>Why p99 needs another ratio, and p50 with p99 a third heap</td></tr>
    <tr><td><code>TH-10</code></td><td>Memory Growth</td><td>4 MB per million values, and when a sketch is the answer</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-11</code></td><td>Running Median Structures</td><td>Heaps, tree, skip list, sorted array and sketch, by time and memory</td></tr>
    <tr><td><code>RF-12</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Two roots**: The neighbors of the border
- [L1] **Balance**: Sizes that differ by at most one
- [L2] **Heap pair**: Two orders over one set of items
- [L3] **Stream**: An answer after every arrival
- [L4] **Scheduler**: Waiting by time, running by priority

## Reference stream
1,000,000 latencies of 4 bytes, median after every value, on REF-M

## Running example
The median after each of 5, 15, 1, 3, 8
