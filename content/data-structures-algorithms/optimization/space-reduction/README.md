<!-- HP-04.79 | plan | M -->
# Space Reduction
`HP-04.79` [Data Structures & Algorithms](../../README.md) › Problem Solving › Optimization

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Memory is used by data, by structure and by habit, and the last two are usually larger. The page takes one billion user ids from a comfortable 48 GB down to about 4 bits each, one step at a time, with the price of every step.

**Needs**: [Time vs Space Trade-offs](../../asymptotic-analysis/time-vs-space-trade-offs/README.md), [Bit Manipulation](../../math-bits/bit-manipulation/README.md). **Leads to**: [Bloom Filters](../../probabilistic-structures/bloom-filters/README.md), [Columnar Compression](../../../data-engineering/warehouse-internals/columnar-compression/README.md), [Dynamic Programming](../../algorithm-paradigms/dynamic-programming/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Structural Overhead -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Structural Overhead</h3></td>
    <td><code>SO-01</code></td><td>Boxed Integers</td><td>48 bytes for 4, what a set of objects stores per id</td></tr>
    <tr><td><code>SO-02</code></td><td>Field Ordering & Padding</td><td>24 bytes become 16 without losing one</td></tr>
    <tr><td><code>SO-03</code></td><td>Compressed Pointers</td><td>32-bit references reach 32 GB with 8-byte alignment</td></tr>
    <tr><td><code>SO-04</code></td><td>Tagged Pointers</td><td>Three low zeros and up to 16 high ones, and who objects</td></tr>
    <!-- Compact Encodings -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Compact Encodings</h3></td>
    <td><code>CE-05</code></td><td>Bit Packing</td><td>1000 values at 13 bits, unpacked 8 at a time</td></tr>
    <tr><td><code>CE-06</code></td><td>Delta Encoding</td><td>Sorted ids as gaps, and the block of 128 that keeps access possible</td></tr>
    <tr><td><code>CE-07</code></td><td>Bitmaps</td><td>One bit per possible id, 512 MB for every id below 2³²</td></tr>
    <tr><td><code>CE-08</code></td><td>Elias-Fano Encoding</td><td>Near the minimum that no encoding can beat</td></tr>
    <!-- Working Memory -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Working Memory</h3></td>
    <td><code>WM-09</code></td><td>Rolling Arrays</td><td>Tables whose old rows nobody reads again</td></tr>
    <tr><td><code>WM-10</code></td><td>Checkpointing</td><td>√n saved states, twice the work</td></tr>
    <tr><td><code>WM-11</code></td><td>In-Place Algorithms</td><td>In-place methods, and the caller who still needed it</td></tr>
    <tr><td><code>WM-12</code></td><td>Streaming Algorithms</td><td>When an error of 1 % is allowed</td></tr>
    <!-- Succinct Data Structures -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Succinct Data Structures</h3></td>
    <td><code>SD-13</code></td><td>Succinct Trees</td><td>2 bits per node, brackets instead of pointers, and how to walk them</td></tr>
    <!-- Compaction Trade-offs -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Compaction Trade-offs</h3></td>
    <td><code>CT-14</code></td><td>Decoding Overhead</td><td>Decoding cost against saved misses, measured by access pattern</td></tr>
    <tr><td><code>CT-15</code></td><td>Update Cost</td><td>Every tight encoding hates a change in the middle</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-16</code></td><td>Set Representations</td><td>One billion ids, nine ways, with bytes, lookup, scan and update</td></tr>
    <tr><td><code>RF-17</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Bit**: A single fact, if nothing else is stored
- [L1] **Field**: Padding, pointers and headers around it
- [L2] **Array**: Values side by side at their real width
- [L3] **Encoding**: Gaps instead of values
- [L4] **Table row**: Old results that can be thrown away
- [L5] **Machine**: One server instead of ten

## Reference data
1,000,000,000 distinct user ids below 2³², on a machine with 64 GB

## Running example
The ids 1000, 1003, 1004 and 1010 as objects, integers, gaps and bits
