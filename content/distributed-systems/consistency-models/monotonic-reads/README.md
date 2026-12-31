<!-- AD-08.23 | plan | S -->
# Monotonic Reads
`AD-08.23` [Distributed Systems](../../README.md) › Replica Consistency › Consistency Models

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

The first read hits a follower 50 ms behind, the second one that is 4 s behind, and a comment that was there disappears. The page shows that time travel for one reader, and the few bytes of state that prevent it.

**Needs**: [Replication Lag](../../replication-mechanics/replication-lag/README.md). **Leads to**: [Read-Your-Writes](../read-your-writes/README.md), [Bounded Staleness](../bounded-staleness/README.md), [Load Balancer Health Checks](../../../networking/load-balancing/load-balancer-health-checks/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Anomaly -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Anomaly</h3></td>
    <td><code>AN-01</code></td><td>Backward Reads</td><td>Two reads, two followers and 4 s between them</td></tr>
    <tr><td><code>AN-02</code></td><td>Anomaly Probability</td><td>The chance per refresh with 3 random followers, computed</td></tr>
    <tr><td><code>AN-03</code></td><td>Legal & Illegal Histories</td><td>Two short histories that differ in one read</td></tr>
    <!-- Implementation -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Implementation</h3></td>
    <td><code>IM-04</code></td><td>Sticky Replicas</td><td>Hashing the user to a copy, and the jump when that copy dies</td></tr>
    <tr><td><code>IM-05</code></td><td>Session High-Water Mark</td><td>What the client stores and what the server compares</td></tr>
    <tr><td><code>IM-06</code></td><td>Pagination Across Replicas</td><td>Why page 2 repeats or skips rows without a fixed snapshot</td></tr>
    <tr><td><code>IM-07</code></td><td>Unbounded Staleness</td><td>A reader who sees yesterday forever, legally</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-08</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-09</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Read**: One value from one copy
- [L1] **Pair of reads**: The second must not be older than the first
- [L2] **Session**: The highest position this reader has seen
- [L3] **Pool**: Followers with different ages
- [L4] **Product**: A balance that jumps back and forth

## Reference read pool
3 followers behind by 50 ms, 200 ms and 4 s, chosen at random for each request

## Running example
Bruno sees that transfer T1 arrived, refreshes, and it's gone
