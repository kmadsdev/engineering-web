<!-- AD-07.75 | plan | S -->
# Write-Through
`AD-07.75` [System Design](../../README.md) › Scaling & Caching › Caching Strategies

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Every write passes through the cache on its way to the database, so the next read is warm and right. The page starts with one write that waits for both and ends with a cache full of rows that nobody will ever read.

**Needs**: [Read-Through](../read-through/README.md). **Leads to**: [Write-Behind](../write-behind/README.md), [Write-Around](../write-around/README.md), [Read-Your-Writes](../../../distributed-systems/consistency-models/read-your-writes/README.md), [Cache Invalidation](../../cache-operations/cache-invalidation/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Write Path -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Write Path</h3></td>
    <td><code>WP-01</code></td><td>Write Order & Crash States</td><td>Which crash leaves which lie</td></tr>
    <tr><td><code>WP-02</code></td><td>Double-Write Latency</td><td>0.3 ms on top of 4 ms, and at p99</td></tr>
    <tr><td><code>WP-03</code></td><td>Concurrent Writer Reordering</td><td>When the order in the cache isn't the order in the database</td></tr>
    <!-- Gains -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Gains</h3></td>
    <td><code>GA-04</code></td><td>Immediate Read-Back</td><td>Reading your own change without a trick</td></tr>
    <tr><td><code>GA-05</code></td><td>Cold Entries</td><td>How many written rows are read within an hour</td></tr>
    <!-- Limits -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Limits</h3></td>
    <td><code>LI-06</code></td><td>Out-of-Band Writes</td><td>The migration script that the cache never saw</td></tr>
    <tr><td><code>LI-07</code></td><td>TTL with Write-Through</td><td>Why a perfect write path still needs a clock</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-08</code></td><td>Code Lab</td><td>Kill the process between the two writes</td></tr>
    <tr><td><code>RF-09</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Write**: Two stores, one answer
- [L1] **Failure**: The first said yes, the second no
- [L2] **Read**: Always warm after a write
- [L3] **Entry**: Written once, never read
- [L4] **System**: Slower writes, simpler reads

## Reference store
Praça's user settings, 9,000 reads/s, 300 writes/s, 1 KB per user

## Running example
A user switches to dark mode and reloads the page 80 ms later
