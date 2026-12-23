<!-- AD-07.10 | plan | M -->
# Cache & Memory Sizing
`AD-07.10` [System Design](../../README.md) › Design Process › Capacity Estimation

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A cache is bought by the gigabyte and paid back in misses that never reach the database. The page starts at the 90 bytes of overhead around one small key and ends with the curve that tells a company to stop buying memory.

**Needs**: [Access Patterns & Read/Write Ratio](../../requirements/access-patterns-read-write-ratio/README.md), [Back-of-the-Envelope Math](../back-of-the-envelope-math/README.md). **Leads to**: [Eviction Policies (LRU, LFU, TTL)](../../cache-operations/eviction-policies/README.md), [Distributed Caches (Redis, Memcached)](../../cache-operations/distributed-caches/README.md), [Compact Memory Encodings](../../../data-storage/in-memory-engines/compact-memory-encodings/README.md), [Buffer Pool](../../../data-storage/engine-internals/buffer-pool/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Memory per Key -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Memory per Key</h3></td>
    <td><code>MP-01</code></td><td>Key & Value Overhead</td><td>Why small values waste most of the memory</td></tr>
    <tr><td><code>MP-02</code></td><td>Allocator Fragmentation</td><td>Size classes, fragmentation and resident memory</td></tr>
    <tr><td><code>MP-03</code></td><td>Usable Memory</td><td>Forks, buffers and why 32 GB holds about 24 GB</td></tr>
    <!-- Hit Ratio per Gigabyte -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Hit Ratio per Gigabyte</h3></td>
    <td><code>HR-04</code></td><td>Miss Ratio Curve</td><td>Reuse distance and how to measure it from a trace</td></tr>
    <tr><td><code>HR-05</code></td><td>Zipf Hit Ratios</td><td>Which hit ratio the top 1 %, 10 % and 50 % of products give</td></tr>
    <tr><td><code>HR-06</code></td><td>Miss Rate & Database Load</td><td>Why one point of hit ratio doubles the database load</td></tr>
    <tr><td><code>HR-07</code></td><td>Average Access Time</td><td>Hits, misses and the ratio where the cache stops helping</td></tr>
    <!-- Sizing Decisions -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Sizing Decisions</h3></td>
    <td><code>SD-08</code></td><td>Sizing by Database Capacity</td><td>Start at what the database survives</td></tr>
    <tr><td><code>SD-09</code></td><td>Node Loss Headroom</td><td>What three nodes at 90 % do when one dies</td></tr>
    <tr><td><code>SD-10</code></td><td>Cache Warm-Up Time</td><td>How long an empty 72 GB cache needs to become useful</td></tr>
    <tr><td><code>SD-11</code></td><td>Scan Pollution</td><td>How one export job emptied a working set</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-12</code></td><td>Code Lab</td><td>Compute a miss curve from a synthetic trace</td></tr>
    <tr><td><code>RF-13</code></td><td>Formulas</td><td>Hit ratio, load and cost with worked numbers</td></tr>
    <tr><td><code>RF-14</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Key**: Payload plus pointers, headers and rounding
- [L1] **Node**: Memory you can fill and memory you must leave free
- [L2] **Working set**: What is read again within an hour
- [L3] **Hit curve**: Each doubling buys less
- [L4] **Database**: The load that arrives when the cache is empty
- [L5] **Budget**: Dollars per avoided query

## Reference cache
Maré's product cache, 24 M entries of 3 KB (2 M products, 12 price regions), 3 nodes of 32 GB

## Running example
The 3 KB of one product, from the key's overhead to the misses that the last 8 GB prevent
