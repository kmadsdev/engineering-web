<!-- AD-08.60 | plan | S -->
# Rendezvous Hashing
`AD-08.60` [Distributed Systems](../../README.md) › Sharding › Sharding Strategies

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

For each server, hash its name together with the key and take the highest score. There is no ring to store, no points to tune, and every client with the same list gets the same answer. The page scores one key against five servers, removes the winner, and says when the simple loop is too slow.

**Needs**: [Hash Functions](../../../data-structures-algorithms/hash-based-structures/hash-functions/README.md). **Leads to**: [Consistent Hashing](../consistent-hashing/README.md), [Task Placement & Bin Packing](../../cluster-scheduling/task-placement-bin-packing/README.md), [Shuffle Sharding](../../../reliability-performance/resilience-patterns/shuffle-sharding/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Algorithm -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Algorithm</h3></td>
    <td><code>AL-01</code></td><td>Highest Random Weight</td><td>The whole algorithm, with real hash values</td></tr>
    <tr><td><code>AL-02</code></td><td>Node Removal</td><td>Why only its keys move, and why they spread over all the others</td></tr>
    <tr><td><code>AL-03</code></td><td>Replica Selection</td><td>How the same scores name the copies</td></tr>
    <tr><td><code>AL-04</code></td><td>Weighted Rendezvous</td><td>A logarithm that makes weights exact</td></tr>
    <!-- Costs -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Costs</h3></td>
    <td><code>CO-05</code></td><td>Lookup Cost</td><td>Nanoseconds for 5, 100 and 10,000 servers</td></tr>
    <tr><td><code>CO-06</code></td><td>Hierarchical Rendezvous</td><td>How groups turn 10,000 hashes into a few dozen</td></tr>
    <tr><td><code>CO-07</code></td><td>Rendezvous vs Ring Hashing</td><td>Memory, balance and speed, compared</td></tr>
    <!-- Reference -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-08</code></td><td>Rendezvous Hashing Users</td><td>Storage, caches and routers with their hash</td></tr>
    <tr><td><code>RF-09</code></td><td>Code Lab</td><td>Ten lines, with keys counted before and after a loss</td></tr>
    <tr><td><code>RF-10</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-11</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Pair**: One key and one server in one hash
- [L1] **Score**: A number that both sides can compute
- [L2] **Winner**: The highest score, and the second as a spare
- [L3] **Pool**: Equal shares without any points
- [L4] **Fleet**: A tree of contests for thousands of servers

## Reference pool
5 cache servers S1 to S5, one 64-bit hash per pair, about 5 ns each

## Running example
Photo 42 is scored on five servers, S3 wins, and then S3 dies
