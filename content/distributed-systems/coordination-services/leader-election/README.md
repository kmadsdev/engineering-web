<!-- AD-08.37 | plan | M -->
# Leader Election
`AD-08.37` [Distributed Systems](../../README.md) › Coordination › Coordination Services

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Three schedulers start and only one may send the invoices. Each writes its name under the same key, and the store lets one write win. The page follows that key from its first compare-and-set to the 25 s in which nobody leads, and separates choosing a leader from protecting the work.

**Needs**: [Leases](../leases/README.md), [Raft](../../consensus/raft/README.md). **Leads to**: [Distributed Locks & Fencing Tokens](../distributed-locks-fencing-tokens/README.md), [Split Brain](../../failure-models/split-brain/README.md), [Design a Distributed Job Scheduler](../../../system-design/medium-system-problems/design-a-distributed-job-scheduler/README.md), [Custom Resources & Operators](../../../devops-platform/cluster-architecture/custom-resources-operators/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Election Mechanics -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Election Mechanics</h3></td>
    <td><code>EM-01</code></td><td>Compare-and-Set Election</td><td>Why create-if-absent is the whole election</td></tr>
    <tr><td><code>EM-02</code></td><td>Consensus-Based vs Lease-Based Election</td><td>A group that votes for itself, or a service that asks a store</td></tr>
    <tr><td><code>EM-03</code></td><td>Ephemeral Sequential Nodes</td><td>How sequential nodes wake one candidate instead of 500</td></tr>
    <tr><td><code>EM-04</code></td><td>Bully & Ring Algorithms</td><td>What the classic algorithms assume and why nobody deploys them</td></tr>
    <!-- Leader Loss -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Leader Loss</h3></td>
    <td><code>LL-05</code></td><td>Takeover Timeline</td><td>Expiry, takeover and first new action, second by second</td></tr>
    <tr><td><code>LL-06</code></td><td>Leader Self-Demotion</td><td>Why A must stop at 10 s when the store waits 15 s</td></tr>
    <tr><td><code>LL-07</code></td><td>Overlapping Leaders</td><td>Why every election allows it, and what the work needs against it</td></tr>
    <tr><td><code>LL-08</code></td><td>Election Flapping</td><td>Elections that repeat because the new leader is overloaded at once</td></tr>
    <!-- Design -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Design</h3></td>
    <td><code>DE-09</code></td><td>Failover Time vs Stability</td><td>Time without a leader against false changes, computed</td></tr>
    <tr><td><code>DE-10</code></td><td>Per-Shard Leaders</td><td>How splitting the job removes the bottleneck and the blast radius</td></tr>
    <tr><td><code>DE-11</code></td><td>Leaderless Alternatives</td><td>Jobs that claims, partitions or idempotent work do better</td></tr>
    <tr><td><code>DE-12</code></td><td>Leader Initialization</td><td>What to rebuild before the first decision</td></tr>
    <!-- Production -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Production</h3></td>
    <td><code>PR-13</code></td><td>Kubernetes Lease Objects</td><td>Three timers and one Lease object, with real values</td></tr>
    <tr><td><code>PR-14</code></td><td>ZooKeeper Herd Effect</td><td>500 candidates that all wake up when one node disappears, and the fix</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-15</code></td><td>Code Lab</td><td>Election on a key with expiry, with a paused leader</td></tr>
    <tr><td><code>RF-16</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-17</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Key**: One name that only one write can create
- [L1] **Candidate**: A process that wins, waits or steps down
- [L2] **Term**: A number that says which leader is newer
- [L3] **Handover**: Seconds in which no one or two think they lead
- [L4] **Workload**: Jobs that need one doer
- [L5] **Platform**: Hundreds of leaders that depend on one store

## Reference job
3 invoice schedulers, one key in a 5-voter etcd, 15 s lease, renewed every 5 s, 0.6 ms between zones

## Running example
Scheduler B takes over after scheduler A loses power in the middle of invoice run 311
