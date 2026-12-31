<!-- HP-04.39 | plan | M -->
# External Sorting
`HP-04.39` [Data Structures & Algorithms](../../README.md) › Algorithms › Sorting & Selection

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

When data doesn't fit in memory, the number of compares stops mattering and the number of passes takes over. The page goes from one block on a drive to the sorts that build indexes and shuffle data between thousands of machines.

**Needs**: [Merge Sort](../merge-sort/README.md), [K-Way Merge](../../coding-patterns/k-way-merge/README.md). **Leads to**: [B+ Trees vs LSM Trees](../../../data-storage/engine-internals/b-plus-trees-vs-lsm-trees/README.md), [Join Algorithms](../../../data-storage/query-performance/join-algorithms/README.md), [Sequential vs Random I/O](../../../hardware-silicon/storage-hardware/sequential-vs-random-io/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Run Generation -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Run Generation</h3></td>
    <td><code>RG-01</code></td><td>Initial Runs</td><td>16 runs for 1 TB, and what limits each phase</td></tr>
    <tr><td><code>RG-02</code></td><td>Replacement Selection</td><td>Runs twice as long, and why modern machines gave it up</td></tr>
    <tr><td><code>RG-03</code></td><td>Key-Pointer Sort</td><td>Sorting 16 bytes instead of moving 100</td></tr>
    <!-- Merge Passes -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Merge Passes</h3></td>
    <td><code>MP-04</code></td><td>Number of Passes</td><td>The formula with memory, block and data size, solved for 1 TB</td></tr>
    <tr><td><code>MP-05</code></td><td>Merge Fan-In & Buffers</td><td>16 runs at 64 MB or 1000 runs at 1 MB, and the seeks between</td></tr>
    <tr><td><code>MP-06</code></td><td>Double Buffering</td><td>Two buffers per run keep the drive and the merge busy</td></tr>
    <tr><td><code>MP-07</code></td><td>Merge Order</td><td>Merging the smallest first saves the most bytes</td></tr>
    <!-- I/O Arithmetic -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>I/O Arithmetic</h3></td>
    <td><code>IO-08</code></td><td>Total I/O Volume</td><td>4 TB of traffic for 1 TB of data, 22 minutes at 3 GB/s</td></tr>
    <tr><td><code>IO-09</code></td><td>Run Compression</td><td>Shared key prefixes, and CPU traded for bandwidth</td></tr>
    <tr><td><code>IO-10</code></td><td>Two-Pass Limit</td><td>How much 64 GB can sort before a third pass, in petabytes</td></tr>
    <!-- Databases & Clusters -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Databases & Clusters</h3></td>
    <td><code>DC-11</code></td><td>Sort Spills</td><td>A query that got 10 times slower when it grew by 1 %</td></tr>
    <tr><td><code>DC-12</code></td><td>Bulk Index Build</td><td>Why a bulk load sorts first</td></tr>
    <tr><td><code>DC-13</code></td><td>Shuffle Phase</td><td>The step in big data jobs that is an external sort over a network</td></tr>
    <tr><td><code>DC-14</code></td><td>Sort Benchmarks</td><td>From 100 MB in 1985 to 100 TB in minutes</td></tr>
    <!-- Sort Job Failures -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Sort Job Failures</h3></td>
    <td><code>SJ-15</code></td><td>Temporary Space Exhaustion</td><td>Disk full at 60 % of the job, on space nobody planned</td></tr>
    <tr><td><code>SJ-16</code></td><td>Partition Skew</td><td>A range split that sends everything to one machine</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-17</code></td><td>Pass Calculation</td><td>Runs, fan-in and time for 5 data sizes and 3 drives</td></tr>
    <tr><td><code>RF-18</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Record**: 100 bytes, of which 10 are the key
- [L1] **Block**: The unit a drive moves, from 4 KiB to megabytes
- [L2] **Run**: 64 GB that were sorted in memory
- [L3] **Pass**: Everything read once and written once
- [L4] **Job**: 16 runs, one merge, 22 minutes of pure I/O
- [L5] **Cluster**: Every machine sends a slice to every other

## Reference job
1 TB of 100-byte records, 64 GB of memory, one drive at 3 GB/s

## Running example
Twelve numbers are sorted with memory for only three
