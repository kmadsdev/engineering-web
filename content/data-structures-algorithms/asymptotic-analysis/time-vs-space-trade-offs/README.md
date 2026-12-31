<!-- HP-04.03 | plan | S -->
# Time vs Space Trade-offs
`HP-04.03` [Data Structures & Algorithms](../../README.md) › Complexity › Asymptotic Analysis

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Memory can hold answers so that nobody computes them twice, and computing can replace storage. The page starts with one table entry against one multiplication and ends with databases and phone apps that choose a point on that curve.

**Needs**: [Big O, Omega & Theta](../big-o-omega-theta/README.md). **Leads to**: [Precomputation & Lookup Tables](../../optimization/precomputation-lookup-tables/README.md), [Space Reduction](../../optimization/space-reduction/README.md), [Bloom Filters](../../probabilistic-structures/bloom-filters/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Table Lookup vs Computation -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Table Lookup vs Computation</h3></td>
    <td><code>TL-01</code></td><td>Load vs Recompute</td><td>Four cycles against one popcnt instruction, and against 100 ns from DRAM</td></tr>
    <tr><td><code>TL-02</code></td><td>Lookup Table Size</td><td>256 bytes fit in L1, 64 KiB don't, and the bigger table loses</td></tr>
    <!-- Trade-off Curve -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Trade-off Curve</h3></td>
    <td><code>TO-03</code></td><td>Time-Memory Trade-off Attack</td><td>Hellman's 1980 way to break a cipher in N^(2/3) time and N^(2/3) memory</td></tr>
    <tr><td><code>TO-04</code></td><td>Index Memory Cost</td><td>Bytes per key against misses per lookup for 5 structures</td></tr>
    <tr><td><code>TO-05</code></td><td>Compression vs Bandwidth</td><td>Spending CPU to move fewer bytes can shorten the total time</td></tr>
    <tr><td><code>TO-06</code></td><td>Approximate Answers</td><td>Giving up exactness is a third axis, where 1 % error saves most of the memory</td></tr>
    <!-- Memory Economics -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Memory Economics</h3></td>
    <td><code>ME-07</code></td><td>Five-Minute Rule</td><td>Gray's break-even between buying RAM and reading again</td></tr>
    <tr><td><code>ME-08</code></td><td>Hidden Memory Costs</td><td>Page faults, allocator overhead and garbage collection</td></tr>
    <tr><td><code>ME-09</code></td><td>Fleet-Wide Memory Savings</td><td>1 GB saved per host, times 10,000 hosts</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-10</code></td><td>Cost per Operation</td><td>Bytes, cycles and misses of every trade on this page</td></tr>
    <tr><td><code>RF-11</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Instruction**: Compute again in one to a few cycles
- [L1] **Table entry**: Load an old answer in 4 cycles, if it's in L1
- [L2] **Cache level**: Every table evicts something else
- [L3] **Data structure**: An index is a copy that makes one question cheap
- [L4] **System**: RAM, SSD and CPU each have a price per month

## Reference function
popcount of 64-bit words with a table of 0, 256 and 65,536 bytes on REF-M

## Running example
Counting set bits in 1 GiB with three table sizes and with one instruction
