<!-- AD-08.24 | plan | S -->
# Bounded Staleness
`AD-08.24` [Distributed Systems](../../README.md) › Replica Consistency › Consistency Models

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

"Eventually" gives a user nothing to rely on. "At most 5 s old" can be put into a contract, if someone measures the age and refuses the read when it's exceeded. The page goes from a heartbeat row with a timestamp to global databases that sell the bound as a setting.

**Needs**: [Replication Lag](../../replication-mechanics/replication-lag/README.md), [Clock Skew & NTP](../../time-order/clock-skew-ntp/README.md). **Leads to**: [Eventual Consistency](../../base/eventual-consistency/README.md), [Geo-Replication](../../replication-mechanics/geo-replication/README.md), [Cache Invalidation](../../../system-design/cache-operations/cache-invalidation/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Staleness Measures -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Staleness Measures</h3></td>
    <td><code>SM-01</code></td><td>Time & Version Bounds</td><td>5 s or 100 updates, and when each one lies</td></tr>
    <tr><td><code>SM-02</code></td><td>Heartbeat Table</td><td>How a follower knows its age when nobody writes</td></tr>
    <tr><td><code>SM-03</code></td><td>Clock Error in the Bound</td><td>Why 5 s measured by two clocks isn't 5 s</td></tr>
    <!-- Enforcement -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Enforcement</h3></td>
    <td><code>EF-04</code></td><td>Closed Timestamps</td><td>How a leader promises to write nothing older than T</td></tr>
    <tr><td><code>EF-05</code></td><td>Exceeded Staleness Bound</td><td>Wait, redirect or fail, and what each does to availability</td></tr>
    <tr><td><code>EF-06</code></td><td>Follower Reads</td><td>90 ms saved per read, and the queries that can accept it</td></tr>
    <tr><td><code>EF-07</code></td><td>Probabilistically Bounded Staleness (PBS)</td><td>What sampled replication delays say about a quorum that isn't strict</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-08</code></td><td>Settings by Database</td><td>Spanner, CockroachDB and Cosmos DB, with limits and syntax</td></tr>
    <tr><td><code>RF-09</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-10</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Heartbeat**: A row that says when the leader wrote it
- [L1] **Age**: Now minus the newest applied write
- [L2] **Read**: Served, delayed or sent elsewhere
- [L3] **Region**: Local reads in 1 ms instead of 90 ms
- [L4] **Contract**: A number that product and legal can use

## Reference reader
follower in Frankfurt, 90 ms from the leader in Virginia, bound of 5 s, heartbeat row every 1 s

## Running example
A price page in Frankfurt that may show an old price for 5 s and not one second more
