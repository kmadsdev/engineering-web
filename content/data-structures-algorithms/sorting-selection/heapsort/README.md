<!-- HP-04.37 | plan | S -->
# Heapsort
`HP-04.37` [Data Structures & Algorithms](../../README.md) › Algorithms › Sorting & Selection

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Heapsort needs no extra memory, has no bad input, and loses most races. The page goes from one swap across the whole array to the Linux kernel, which prefers its guarantee over speed.

**Needs**: [Heaps & Priority Queues](../../trees/heaps-priority-queues/README.md). **Leads to**: [Quicksort & Quickselect](../quicksort-quickselect/README.md), [Top-K Elements](../../coding-patterns/top-k-elements/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- In-Place Sorting -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>In-Place Sorting</h3></td>
    <td><code>PS-01</code></td><td>Heap & Sorted Regions</td><td>Two regions in one array, with the invariant between them</td></tr>
    <tr><td><code>PS-02</code></td><td>Redundant Sifting</td><td>The last leaf goes to the top only to fall again</td></tr>
    <tr><td><code>PS-03</code></td><td>Bottom-Up Heapsort</td><td>Walk to a leaf first, and save almost half of the compares</td></tr>
    <!-- Heapsort Performance -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Heapsort Performance</h3></td>
    <td><code>HE-04</code></td><td>Poor Cache Locality</td><td>Jumps that double, 20 levels, and a prefetcher that sees none of them</td></tr>
    <tr><td><code>HE-05</code></td><td>Heapsort vs Quicksort</td><td>From even at 32 KiB to several times slower in memory</td></tr>
    <tr><td><code>HE-06</code></td><td>Stability & Adaptivity</td><td>A sorted input takes as long as a random one</td></tr>
    <!-- Heapsort in Libraries -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Heapsort in Libraries</h3></td>
    <td><code>HL-07</code></td><td>Linux Kernel sort()</td><td>No recursion, no memory, no quadratic input</td></tr>
    <tr><td><code>HL-08</code></td><td>Introsort Fallback</td><td>What introsort and pdqsort buy with 20 lines of heapsort</td></tr>
    <tr><td><code>HL-09</code></td><td>Partial Sorting</td><td>Partial sorting when only the first 100 are needed</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-10</code></td><td>Sort Guarantees</td><td>Time, memory, stability and worst case of 5 sorts</td></tr>
    <tr><td><code>RF-11</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Swap**: The largest item leaves for the end of the array
- [L1] **Sift**: Down one path, a jump per level
- [L2] **Sort**: In place, n log n for every input
- [L3] **Safety net**: The algorithm behind introsort's emergency exit
- [L4] **Kernel**: A sort that must not allocate or surprise

## Reference input
1,000,000 random 8-byte integers, 8 MB, on REF-M

## Running example
The list 4, 10, 3, 5, 1 is sorted in place, swap by swap
