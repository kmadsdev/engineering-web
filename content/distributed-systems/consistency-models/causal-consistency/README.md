<!-- AD-08.21 | plan | M -->
# Causal Consistency
`AD-08.21` [Distributed Systems](../../README.md) › Replica Consistency › Consistency Models

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Ana removes her boss from an album, then posts a photo. If a replica shows the photo first, the order that mattered is lost. The page tracks dependencies from one write to a store in three regions that stays available during a cut, and says why few products run it.

**Needs**: [Vector Clocks](../../time-order/vector-clocks/README.md). **Leads to**: [Read-Your-Writes](../read-your-writes/README.md), [Geo-Replication](../../replication-mechanics/geo-replication/README.md), [Conflict-Free Replicated Data Types (CRDTs)](../../conflict-handling/conflict-free-replicated-data-types/README.md), [Message Ordering](../../delivery-guarantees/message-ordering/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Causality -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Causality</h3></td>
    <td><code>CA-01</code></td><td>Photo Album Anomaly</td><td>How plain asynchronous replication breaks a privacy rule</td></tr>
    <tr><td><code>CA-02</code></td><td>Causal Order</td><td>Same session, read-from, and the chain of both</td></tr>
    <tr><td><code>CA-03</code></td><td>Legal History (Concurrent Writes)</td><td>Two regions that see concurrent edits in different orders</td></tr>
    <tr><td><code>CA-04</code></td><td>Illegal History (Reply Before Question)</td><td>The reply without the question</td></tr>
    <!-- Dependency Tracking -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Dependency Tracking</h3></td>
    <td><code>DT-05</code></td><td>Explicit Dependencies (COPS)</td><td>What a COPS write carries, field by field</td></tr>
    <tr><td><code>DT-06</code></td><td>Stable Timestamps</td><td>How a stable timestamp per region replaces dependency checks</td></tr>
    <tr><td><code>DT-07</code></td><td>Dependency Check on Arrival</td><td>The photo's arrival, message by message, until shard 3 confirms</td></tr>
    <tr><td><code>DT-08</code></td><td>Metadata vs Visibility Delay</td><td>Bytes per write and visibility delay, for three designs</td></tr>
    <!-- Properties -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Properties</h3></td>
    <td><code>PR-09</code></td><td>Availability Limit</td><td>What was proved about consistency during a partition</td></tr>
    <tr><td><code>PR-10</code></td><td>Causal+ Consistency</td><td>Why convergence has to be added</td></tr>
    <tr><td><code>PR-11</code></td><td>Session Guarantees</td><td>Which user complaint each of them removes</td></tr>
    <tr><td><code>PR-12</code></td><td>External Causality</td><td>A phone call that the store can't see</td></tr>
    <!-- Adoption -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Adoption</h3></td>
    <td><code>AO-13</code></td><td>MongoDB Causal Sessions</td><td>What clusterTime and operationTime do, and which settings void the promise</td></tr>
    <tr><td><code>AO-14</code></td><td>Adoption Barriers</td><td>Dependency fan-out, slow regions and what teams use instead</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-15</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-16</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Write**: One change with a list of what its author had seen
- [L1] **Dependency**: A write that must be visible first
- [L2] **Session**: One user's reads and writes in order
- [L3] **Shard**: A server that holds only part of the causes
- [L4] **Region**: A full copy that applies remote writes in causal order
- [L5] **Product**: Comments, permissions and chats that make sense

## Reference store
3 regions, Virginia, Frankfurt and São Paulo, 90 to 200 ms apart, 16 shards each, local reads in 1 ms

## Running example
The album permission lives on shard 3, the photo on shard 9, and Frankfurt gets the photo first
