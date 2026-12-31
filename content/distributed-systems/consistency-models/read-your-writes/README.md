<!-- AD-08.22 | plan | S -->
# Read-Your-Writes
`AD-08.22` [Distributed Systems](../../README.md) › Replica Consistency › Consistency Models

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A user saves a new address, the page reloads from a follower 200 ms behind, and the old address is back. The user saves again. The page fixes that one reload with a log position, a sticky route or a timer, and prices each.

**Needs**: [Replication Lag](../../replication-mechanics/replication-lag/README.md). **Leads to**: [Monotonic Reads](../monotonic-reads/README.md), [Causal Consistency](../causal-consistency/README.md), [Single-Leader Replication](../../replication-topologies/single-leader-replication/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Anomaly -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Anomaly</h3></td>
    <td><code>AN-01</code></td><td>Stale Read After Write</td><td>Which copy answered, and why it was honest</td></tr>
    <tr><td><code>AN-02</code></td><td>Session Scope</td><td>Why this guarantee is far cheaper than linearizability</td></tr>
    <!-- Implementation -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Implementation</h3></td>
    <td><code>IM-03</code></td><td>Log Position Tokens (LSN, GTID)</td><td>An LSN or GTID in a cookie, and a follower that waits for it</td></tr>
    <tr><td><code>IM-04</code></td><td>Leader Pinning</td><td>Extra leader load when 5 % of users just wrote, computed</td></tr>
    <tr><td><code>IM-05</code></td><td>Optimistic UI</td><td>What an optimistic interface hides and what it risks</td></tr>
    <tr><td><code>IM-06</code></td><td>Cross-Device Sessions</td><td>Why a cookie isn't enough and where to keep the position instead</td></tr>
    <tr><td><code>IM-07</code></td><td>Wait Timeout & Leader Fallback</td><td>How long to wait before going to the leader</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-08</code></td><td>Settings by Database</td><td>PostgreSQL, MySQL, MongoDB and DynamoDB, with the exact calls</td></tr>
    <tr><td><code>RF-09</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-10</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Log position**: A number that says how far a copy has come
- [L1] **Session**: One user on one device
- [L2] **Router**: Picks a copy that is fresh enough
- [L3] **Account**: The same user on two devices
- [L4] **Product**: A support ticket about a lost change

## Reference database
1 leader and 2 followers, 200 ms behind on average and 3 s at p99, 9 reads per write

## Running example
Ana changes her delivery address at 10:00:00.000 and reloads at 10:00:00.150
