<!-- HP-04.65 | plan | M -->
# Sliding Window
`HP-04.65` [Data Structures & Algorithms](../../README.md) › Problem Solving › Coding Patterns

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

When a window moves by one, almost everything inside stays the same, so only the edges need work. The page goes from one addition and one subtraction to the congestion control that estimates the bandwidth of a connection from its last few round trips.

**Needs**: [Two Pointers](../two-pointers/README.md), [Queues & Deques](../../linear-structures/queues-deques/README.md). **Leads to**: [Prefix Sums](../prefix-sums/README.md), [Monotonic Stack](../monotonic-stack/README.md), [Quantile Sketches (t-digest)](../../probabilistic-structures/quantile-sketches/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Window Maintenance -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Window Maintenance</h3></td>
    <td><code>WM-01</code></td><td>Running Sum</td><td>One add and one subtract, and floats that drift after a million steps</td></tr>
    <tr><td><code>WM-02</code></td><td>Window Monotonicity</td><td>Why a window may only grow at the right and shrink at the left</td></tr>
    <tr><td><code>WM-03</code></td><td>Linear-Time Proof</td><td>Two nested loops, yet each item enters once and leaves once</td></tr>
    <!-- Non-Invertible Aggregates -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Non-Invertible Aggregates</h3></td>
    <td><code>NI-04</code></td><td>Monotonic Deque</td><td>Dropping every item that is older and smaller, as it can never win again</td></tr>
    <tr><td><code>NI-05</code></td><td>Two-Stack Window</td><td>A window for any operation with brackets, even without an inverse</td></tr>
    <tr><td><code>NI-06</code></td><td>Block Prefix & Suffix Maxima</td><td>Prefix and suffix maxima, with no branch at all</td></tr>
    <!-- Substring Window Problems -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Substring Window Problems</h3></td>
    <td><code>SW-07</code></td><td>Longest Substring without Repeats</td><td>A table of last positions lets the left edge jump</td></tr>
    <tr><td><code>SW-08</code></td><td>Minimum Window Substring</td><td>Counting what's still missing</td></tr>
    <tr><td><code>SW-09</code></td><td>At Most K Distinct</td><td>Counts per value, and why "exactly K" is the difference of two windows</td></tr>
    <!-- Time-Based Windows -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Time-Based Windows</h3></td>
    <td><code>TB-10</code></td><td>Sliding-Window Rate Limiting</td><td>A log of timestamps, two counters, and the burst at the border</td></tr>
    <tr><td><code>TB-11</code></td><td>Late Events</td><td>When a window may close, in three lines</td></tr>
    <!-- TCP Bandwidth Estimation -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>TCP Bandwidth Estimation</h3></td>
    <td><code>TC-12</code></td><td>BBR Windowed Max Filter</td><td>The best bandwidth of ten round trips, with 3 samples instead of a deque</td></tr>
    <!-- Window Pitfalls -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Window Pitfalls</h3></td>
    <td><code>WP-13</code></td><td>Negative Values</td><td>A sum that isn't monotone, and prefix sums as the way out</td></tr>
    <tr><td><code>WP-14</code></td><td>Irreversible Subtraction</td><td>Overflow, infinity and one NaN that stays forever</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-15</code></td><td>Window Algorithm Selection</td><td>Operation, inverse, memory and worst step</td></tr>
    <tr><td><code>RF-16</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Edge**: One item enters, one item leaves
- [L1] **Aggregate**: A sum can forget, a maximum can't
- [L2] **Window**: Fixed length, or as long as a rule holds
- [L3] **Stream**: Time instead of positions, gaps and late items
- [L4] **Kernel**: A bandwidth estimate for every connection

## Reference stream
1,000,000 request latencies as 4-byte integers, windows of 3 and of 1000 items, on REF-M

## Running example
The numbers 4, 2, 12, 3, 8, 1, 5 with the sum and the maximum of every 3 neighbors
