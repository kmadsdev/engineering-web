<!-- HP-04.17 | plan | M -->
# Collision Handling
`HP-04.17` [Data Structures & Algorithms](../../README.md) › Data Structures › Hash-Based Structures

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

With 1.2 million slots and a million keys, thousands of keys still land on taken places. The page follows one colliding key through chains, runs, displaced neighbors and two-choice nests, and derives how long each search gets.

**Needs**: [Hash Functions](../hash-functions/README.md), [Hash Maps & Sets](../hash-maps-sets/README.md). **Leads to**: [Load Factor & Rehashing](../load-factor-rehashing/README.md), [Combinatorics](../../math-bits/combinatorics/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Collision Probability -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Collision Probability</h3></td>
    <td><code>CP-01</code></td><td>Birthday Problem</td><td>At 1,178 of a million slots, a collision is already even money</td></tr>
    <tr><td><code>CP-02</code></td><td>Longest Chain</td><td>About ln n / ln ln n, and why the maximum matters more than the mean</td></tr>
    <!-- Separate Chaining -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Separate Chaining</h3></td>
    <td><code>SC-03</code></td><td>Bucket Lists</td><td>One extra miss per link, and no limit on the load</td></tr>
    <tr><td><code>SC-04</code></td><td>Treeified Buckets</td><td>Why Java pays 48 bytes per node to survive hostile keys</td></tr>
    <!-- Open Addressing -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Open Addressing</h3></td>
    <td><code>OA-05</code></td><td>Linear Probing</td><td>At 87.5 % full, 4.5 looks for a hit and 32.5 for a miss</td></tr>
    <tr><td><code>OA-06</code></td><td>Primary Clustering</td><td>Knuth's 1963 proof, and why a run of 10 grows faster than a run of 1</td></tr>
    <tr><td><code>OA-07</code></td><td>Quadratic Probing</td><td>Triangular steps visit every slot of a power of two</td></tr>
    <tr><td><code>OA-08</code></td><td>Robin Hood Hashing</td><td>Taking from the rich makes the longest search short</td></tr>
    <tr><td><code>OA-09</code></td><td>Backward-Shift Deletion</td><td>Moving the run back instead of leaving tombstones</td></tr>
    <!-- Constant-Time Lookup Schemes -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Constant-Time Lookup Schemes</h3></td>
    <td><code>CT-10</code></td><td>Cuckoo Hashing</td><td>Two homes per key, evictions, and the 50 % limit that buckets of 4 lift to 95 %</td></tr>
    <tr><td><code>CT-11</code></td><td>Hopscotch Hashing</td><td>Every key stays within 32 slots of home</td></tr>
    <tr><td><code>CT-12</code></td><td>Switch Chip Lookup Tables</td><td>Cuckoo in hardware, one packet per clock</td></tr>
    <!-- Probing in Practice -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Probing in Practice</h3></td>
    <td><code>PP-13</code></td><td>Quadratic Reinsertion Bug</td><td>Rust's table, read in table order and inserted into a smaller one</td></tr>
    <tr><td><code>PP-14</code></td><td>Weak Hashes & Clustering</td><td>Sequential ids that built one giant run under linear probing</td></tr>
    <tr><td><code>PP-15</code></td><td>Elastic & Funnel Hashing</td><td>The 2025 result that overturned Yao's conjecture of 1985</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-16</code></td><td>Expected Probe Counts</td><td>Formulas and values for 6 schemes at 5 load factors</td></tr>
    <tr><td><code>RF-17</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Slot**: Taken, empty or marked as deleted
- [L1] **Probe**: One more look, in the same line or in a new one
- [L2] **Run**: Neighbors that grew together
- [L3] **Table**: An average that hides a long tail
- [L4] **Adversary**: Keys chosen to share one slot
- [L5] **Hardware**: Network chips that must answer in a fixed number of reads

## Reference table
16 slots and 12 keys by hand, then 2²⁰ slots at 50 %, 75 % and 87.5 % full

## Running example
Key 42 finds its home slot taken, in five different schemes
