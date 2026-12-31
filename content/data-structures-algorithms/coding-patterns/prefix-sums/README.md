<!-- HP-04.67 | plan | M -->
# Prefix Sums
`HP-04.67` [Data Structures & Algorithms](../../README.md) › Problem Solving › Coding Patterns

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Write down the running total once, and the sum of any stretch is the difference of two entries. The page goes from one add with a stubborn dependency to face detection, graphics cards and every rate you see on a monitoring dashboard.

**Needs**: [Arrays & Dynamic Arrays](../../linear-structures/arrays-dynamic-arrays/README.md). **Leads to**: [Segment & Fenwick Trees](../../trees/segment-fenwick-trees/README.md), [Counting, Radix & Bucket Sort](../../sorting-selection/counting-radix-bucket-sort/README.md), [Sliding Window](../sliding-window/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Cumulative Sums -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Cumulative Sums</h3></td>
    <td><code>CS-01</code></td><td>Leading Zero Entry</td><td>The entry that removes every special case at the left edge</td></tr>
    <tr><td><code>CS-02</code></td><td>Range Sum Query</td><td>1000 questions on a million values, with and without totals</td></tr>
    <tr><td><code>CS-03</code></td><td>Difference Array</td><td>Adding to a range by writing 2 numbers, summing at the end</td></tr>
    <tr><td><code>CS-04</code></td><td>Invertible Operations</td><td>Works for sums, xor and products, fails for maximum</td></tr>
    <!-- Vectorized & Parallel Scan -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Vectorized & Parallel Scan</h3></td>
    <td><code>VP-05</code></td><td>Loop-Carried Dependency</td><td>Why the simple loop can't use wide registers</td></tr>
    <tr><td><code>VP-06</code></td><td>SIMD Prefix Sum</td><td>Shift and add inside the register, and the gain that memory takes back</td></tr>
    <tr><td><code>VP-07</code></td><td>Two-Pass Parallel Scan</td><td>Sum the blocks, then fix them, so 2 cores win nothing</td></tr>
    <!-- Subarray & Rectangle Problems -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Subarray & Rectangle Problems</h3></td>
    <td><code>SR-08</code></td><td>Subarray Sum Equals K</td><td>A hash map of earlier totals, negative numbers welcome</td></tr>
    <tr><td><code>SR-09</code></td><td>2D Prefix Sums</td><td>Any rectangle in a photo from four corners, and a blur whose radius is free</td></tr>
    <tr><td><code>SR-10</code></td><td>Contiguous Array Balance</td><td>Equal zeros and ones, by turning a balance into a repeated total</td></tr>
    <!-- Images, Offsets & Counters -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Images, Offsets & Counters</h3></td>
    <td><code>IO-11</code></td><td>Viola-Jones Face Detection</td><td>2001, thousands of box sums per window</td></tr>
    <tr><td><code>IO-12</code></td><td>Offset Arrays</td><td>From counts to positions in sorting, graphs and column files</td></tr>
    <tr><td><code>IO-13</code></td><td>Monotonic Counters</td><td>A rate is a difference, and a restart makes it negative</td></tr>
    <!-- Prefix Sum Limits -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Prefix Sum Limits</h3></td>
    <td><code>PS-14</code></td><td>Sum Overflow</td><td>When 32 bits end, and why wrapped totals can still subtract correctly</td></tr>
    <tr><td><code>PS-15</code></td><td>Floating-Point Cancellation</td><td>10⁸ + 1 in 4 bytes, and what the difference returns</td></tr>
    <tr><td><code>PS-16</code></td><td>Point Update Cost</td><td>One update rewrites half the array</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-17</code></td><td>Prefix Sum Variants</td><td>Build, query and memory for 1, 2 and 3 dimensions and differences</td></tr>
    <tr><td><code>RF-18</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Addition**: Each one waits for the one before
- [L1] **Array of totals**: n + 1 entries, the first is zero
- [L2] **Difference**: Two loads, one subtraction
- [L3] **Two dimensions**: Four corners give any rectangle
- [L4] **Parallel scan**: A building block of graphics cards
- [L5] **Monitoring**: Counters that only grow, read as differences

## Reference array
1,000,000 sales of 4 bytes with 8-byte totals, and a photo of 12 million pixels, on REF-M

## Running example
Sales of 7 days, 3, 1, 4, 1, 5, 9, 2, and the total from Tuesday to Friday
