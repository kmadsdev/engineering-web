<!-- HP-04.38 | plan | M -->
# Counting, Radix & Bucket Sort
`HP-04.38` [Data Structures & Algorithms](../../README.md) › Algorithms › Sorting & Selection

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

If the key is a small number, it already says where it belongs. The page goes from one counter to the sorts in GPUs and databases that move billions of keys per second, and shows when the memory system takes the advantage back.

**Needs**: [Prefix Sums](../../coding-patterns/prefix-sums/README.md), [Big O, Omega & Theta](../../asymptotic-analysis/big-o-omega-theta/README.md). **Leads to**: [Suffix Arrays & Suffix Trees](../../text-algorithms/suffix-arrays-suffix-trees/README.md), [Join Algorithms](../../../data-storage/query-performance/join-algorithms/README.md), [Quicksort & Quickselect](../quicksort-quickselect/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Digit Sorting -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Digit Sorting</h3></td>
    <td><code>DS-01</code></td><td>Counting Sort</td><td>Two passes and a prefix sum, and why the second pass is stable</td></tr>
    <tr><td><code>DS-02</code></td><td>LSD Radix Sort</td><td>Why sorting by the unimportant digit first works at all</td></tr>
    <tr><td><code>DS-03</code></td><td>MSD Radix Sort</td><td>Most digit first, recursion into buckets, and stopping early</td></tr>
    <tr><td><code>DS-04</code></td><td>Key Normalization</td><td>Flipping bits so that signed numbers and floats sort like bytes</td></tr>
    <!-- Memory Effects -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Memory Effects</h3></td>
    <td><code>ME-05</code></td><td>Digit Size & TLB Misses</td><td>256 open streams, and why 11-bit digits save a pass and lose to the TLB</td></tr>
    <tr><td><code>ME-06</code></td><td>Write Combining</td><td>Filling a cache line per bucket before sending it</td></tr>
    <tr><td><code>ME-07</code></td><td>Digit Histograms</td><td>Counting all 4 digits at once, and skipping a constant one</td></tr>
    <tr><td><code>ME-08</code></td><td>In-Place Radix Sort</td><td>American flag and ska_sort without the second array</td></tr>
    <!-- Bucket Distribution -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Bucket Distribution</h3></td>
    <td><code>BD-09</code></td><td>Bucket Sort</td><td>n buckets, and the expected square of their size</td></tr>
    <tr><td><code>BD-10</code></td><td>Key Skew</td><td>Skewed data, and splitters taken from a sample</td></tr>
    <!-- Radix vs Comparison Sorts -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Radix vs Comparison Sorts</h3></td>
    <td><code>RV-11</code></td><td>Break-Even Point</td><td>Key width against log n, solved for 32 and 64 bits</td></tr>
    <tr><td><code>RV-12</code></td><td>String Sorting</td><td>Multikey quicksort and burstsort for long shared prefixes</td></tr>
    <!-- Parallel Radix Sort -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Parallel Radix Sort</h3></td>
    <td><code>PR-13</code></td><td>GPU Radix Sort</td><td>Thousands of threads, and one shared prefix sum</td></tr>
    <tr><td><code>PR-14</code></td><td>Radix Partitioning</td><td>Splitting 100 million rows so that each part fits in L2</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-15</code></td><td>Bytes Moved per Pass</td><td>For 4 key widths and 3 digit sizes</td></tr>
    <tr><td><code>RF-16</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Digit**: 8 bits of a key, used as an index
- [L1] **Counter**: 256 of them fit in L1
- [L2] **Prefix sum**: Counts become starting positions
- [L3] **Pass**: Read once, write to 256 places
- [L4] **Sort**: 4 passes for 32-bit keys, whatever n is
- [L5] **Engine**: Joins, GPUs and suffix arrays sort this way

## Reference input
100,000,000 keys of 4 bytes with 4-byte values, 800 MB, on REF-M

## Running example
The numbers 170, 45, 75, 90, 802, 24, 2 and 66 are sorted digit by digit
