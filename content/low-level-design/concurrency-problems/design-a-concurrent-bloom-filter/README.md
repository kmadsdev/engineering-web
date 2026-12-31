<!-- HP-05.151 | plan | S -->
# Design a Concurrent Bloom Filter
`HP-05.151` [Low-Level Design](../../README.md) › LLD Practice Problems › Concurrency Problems

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Bits that go from 0 to 1 and never back forgive nearly every race. The page goes from one atomic OR to filters that many machines fill and one machine merges.

**Needs**: [Bloom Filters](../../../data-structures-algorithms/probabilistic-structures/bloom-filters/README.md), [Atomics & Memory Barriers](../../synchronization-primitives/atomics-memory-barriers/README.md). **Leads to**: [Compare-and-Swap (CAS)](../../synchronization-primitives/compare-and-swap/README.md), [Design a Concurrent HashMap](../design-a-concurrent-hashmap/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Concurrent Bits -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Concurrent Bits</h3></td>
    <td><code>CB-01</code></td><td>Lost Bit Update</td><td>How a plain OR forgets a key, and why that's the one forbidden error</td></tr>
    <tr><td><code>CB-02</code></td><td>Atomic Fetch-Or</td><td>One instruction, no loop</td></tr>
    <tr><td><code>CB-03</code></td><td>Test Before Set</td><td>Skipping the write when the bit is there already</td></tr>
    <tr><td><code>CB-04</code></td><td>Monotonic State</td><td>Why order doesn't matter for bits that only rise</td></tr>
    <!-- Guarantees -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Guarantees</h3></td>
    <td><code>GU-05</code></td><td>Partial Insert Visibility</td><td>A reader who sees 4 of 7 bits</td></tr>
    <tr><td><code>GU-06</code></td><td>Publication After Insert</td><td>When "added" may be told to others</td></tr>
    <tr><td><code>GU-07</code></td><td>First-Insert Detection</td><td>Two threads that both believe they were first</td></tr>
    <!-- Performance -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Performance</h3></td>
    <td><code>PE-08</code></td><td>Cache-Line Blocking</td><td>1 miss instead of 7, and the extra false positives</td></tr>
    <tr><td><code>PE-09</code></td><td>Contention Estimate</td><td>Why 10 threads hardly meet in 15 million words</td></tr>
    <!-- Operations -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Operations</h3></td>
    <td><code>OP-10</code></td><td>Filter Rotation</td><td>Replacing a full filter while threads use it</td></tr>
    <tr><td><code>OP-11</code></td><td>Counting and Deletion</td><td>What clearing a bit does to the easy proof</td></tr>
    <tr><td><code>OP-12</code></td><td>Merge by OR</td><td>Filters from 50 machines</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-13</code></td><td>Complete Solution</td><td>Java and C, with a lost-bit test and measured false positives</td></tr>
    <tr><td><code>RF-14</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Bit**: Set once, never cleared
- [L1] **Word**: 64 bits that one instruction can change
- [L2] **Key**: 7 bits in 7 places
- [L3] **Filter**: 114 MiB shared by all threads
- [L4] **Fleet**: Filters combined with OR

## Reference filter
100 million keys, 1 % false positives, 7 hashes, 958,505,838 bits or about 114 MiB

## Running example
Threads A and B add two keys whose bits fall into the same 64-bit word
