<!-- AD-07.80 | plan | M -->
# Eviction Policies (LRU, LFU, TTL)
`AD-07.80` [System Design](../../README.md) › Scaling & Caching › Cache Operations

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A full cache answers one question a million times a day, who has to go. The page starts with two pointers in a list and a lock around them and ends with FIFO queues that beat LRU in the traces of large companies.

**Needs**: [Cache & Memory Sizing](../../capacity-estimation/cache-memory-sizing/README.md). **Leads to**: [Design an LRU Cache](../../../low-level-design/medium-problems/design-an-lru-cache/README.md), [Count-Min Sketch](../../../data-structures-algorithms/probabilistic-structures/count-min-sketch/README.md), [Page Cache](../../../operating-systems-virtualization/input-output/page-cache/README.md), [Buffer Pool](../../../data-storage/engine-internals/buffer-pool/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Policies -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Policies</h3></td>
    <td><code>PO-01</code></td><td>Belady's Optimal Policy</td><td>Belady's rule, which needs to know the future</td></tr>
    <tr><td><code>PO-02</code></td><td>LRU</td><td>A list, two pointers, and a lock on every read</td></tr>
    <tr><td><code>PO-03</code></td><td>LFU</td><td>Counting to 255 with 8 bits, and forgetting</td></tr>
    <tr><td><code>PO-04</code></td><td>FIFO & Second Chance (CLOCK)</td><td>A second chance for almost no work</td></tr>
    <!-- Adversarial Workloads -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Adversarial Workloads</h3></td>
    <td><code>AW-05</code></td><td>Sequential Scan</td><td>How a scan empties a pure LRU</td></tr>
    <tr><td><code>AW-06</code></td><td>Stale Popularity</td><td>Why pure LFU never lets go</td></tr>
    <tr><td><code>AW-07</code></td><td>Cyclic Access</td><td>The case where LRU gets 0 %</td></tr>
    <!-- Production Policies -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Production Policies</h3></td>
    <td><code>PP-08</code></td><td>Approximated LRU & LFU (Redis)</td><td>What Redis does instead of a list</td></tr>
    <tr><td><code>PP-09</code></td><td>Slabs & Segments (Memcached)</td><td>What Memcached evicts, and why size matters</td></tr>
    <tr><td><code>PP-10</code></td><td>Admission Policy (W-TinyLFU)</td><td>W-TinyLFU asks whether the newcomer deserves a place</td></tr>
    <tr><td><code>PP-11</code></td><td>S3-FIFO & SIEVE</td><td>S3-FIFO, SIEVE, and what their traces show</td></tr>
    <!-- Expiration -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Expiration</h3></td>
    <td><code>EX-12</code></td><td>Expiration vs Eviction</td><td>Wrong by age against unlucky by space</td></tr>
    <tr><td><code>EX-13</code></td><td>Lazy & Active Expiry</td><td>On access, by sampling, and memory held by the dead</td></tr>
    <tr><td><code>EX-14</code></td><td>TTL Jitter</td><td>Adding randomness to an expiry</td></tr>
    <!-- Decisions -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Decisions</h3></td>
    <td><code>DE-15</code></td><td>Trace-Driven Comparison</td><td>Hit ratio and time per read in one table</td></tr>
    <tr><td><code>DE-16</code></td><td>noeviction Write Errors</td><td>What <code>noeviction</code> does to a full cache</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-17</code></td><td>Code Lab</td><td>LRU, LFU, FIFO, SIEVE on the same Zipf trace, with a scan</td></tr>
    <tr><td><code>RF-18</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Entry**: A few bits that say how useful it was
- [L1] **List**: Two pointers to move on every read
- [L2] **Lock**: Why reading becomes writing
- [L3] **Policy**: A guess about the future from the past
- [L4] **Trace**: The only judge
- [L5] **Fleet**: A point of hit ratio in machines

## Reference trace
100 M requests to Maré's cache, 40 M different keys, memory for 10 % of them

## Running example
Key `sku:88121`, read twice at noon and then threatened by an export of 5 M other keys
