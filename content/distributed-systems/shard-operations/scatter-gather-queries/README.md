<!-- AD-08.68 | plan | S -->
# Scatter-Gather Queries
`AD-08.68` [Distributed Systems](../../README.md) › Sharding › Shard Operations

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Each shard answers in 5 ms and once in a hundred times in 200. Ask 16 of them, and one user in seven waits 200. The page computes that, merges sorted pieces, and shows why page 1,000 of a result is so much worse than page 1.

**Needs**: [Hash Partitioning](../../sharding-strategies/hash-partitioning/README.md), [Tail Latency (p95, p99)](../../../reliability-performance/performance-laws/tail-latency/README.md). **Leads to**: [Hedged Requests](../../../reliability-performance/resilience-patterns/hedged-requests/README.md), [Local vs Global Secondary Indexes](../local-vs-global-secondary-indexes/README.md), [API Composition](../../../system-design/microservice-patterns/api-composition/README.md), [Heaps & Priority Queues](../../../data-structures-algorithms/trees/heaps-priority-queues/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Fan-Out -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Fan-Out</h3></td>
    <td><code>FO-01</code></td><td>Tail Latency Amplification</td><td>1 - 0.99^16, and the same for 100 shards</td></tr>
    <tr><td><code>FO-02</code></td><td>Fan-Out Scaling Limit</td><td>Why such queries don't scale with servers</td></tr>
    <tr><td><code>FO-03</code></td><td>Top-K Merge</td><td>A heap over 16 lists, and what may be computed at the shards</td></tr>
    <tr><td><code>FO-04</code></td><td>Distributed Aggregates</td><td>Which numbers can be combined and which can't</td></tr>
    <tr><td><code>FO-05</code></td><td>Deep Pagination</td><td>320,000 rows moved to show 20, and the cursor that avoids it</td></tr>
    <!-- Mitigation -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Mitigation</h3></td>
    <td><code>MI-06</code></td><td>Shard Pruning</td><td>Bounds and routing hints that cut the list</td></tr>
    <tr><td><code>MI-07</code></td><td>Partial Results</td><td>Returning an incomplete result with an honest note</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-08</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-09</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Shard**: One answer, usually in 5 ms
- [L1] **Fan-out**: Sixteen chances to be slow
- [L2] **Merge**: Sixteen sorted lists and one heap
- [L3] **Query**: One slow page for every seventh user
- [L4] **Cluster**: Capacity that doesn't grow with more shards

## Reference query
16 shards, 5 ms p50 and 200 ms p99 each, top 20 orders by value, 100-byte rows

## Running example
The 20 largest orders of today, collected from 16 shards
