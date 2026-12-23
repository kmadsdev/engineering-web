<!-- NW-13.35 | plan | M -->
# Spot Instances
`NW-13.35` [Cloud](../../README.md) › Cloud Cost › FinOps

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Spot is the provider's empty space, sold with the right to take it back. The page starts at a notice in the metadata of one machine and the 120 seconds after it, explains pools and prices behind the notice, and ends at the balance of a provider that must keep empty hosts for others and hates to see them idle.

**Needs**: [Autoscaling Groups](../../compute/autoscaling-groups/README.md), [Savings Plans & Reserved Capacity](../savings-plans-reserved-capacity/README.md). **Leads to**: [Node Autoscaling (Karpenter, Cluster Autoscaler)](../../../devops-platform/scheduling-scaling/node-autoscaling/README.md), [Training Checkpoints & Fault Recovery](../../../machine-learning/pretraining/training-checkpoints-fault-recovery/README.md), [Graceful Shutdown](../../../reliability-performance/resilience-patterns/graceful-shutdown/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Interruption Notice -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Interruption Notice</h3></td>
    <td><code>IN-01</code></td><td>Two-Minute Shutdown Sequence</td><td>Polling, draining, saving and leaving, second by second</td></tr>
    <tr><td><code>IN-02</code></td><td>Preemption Notice by Provider</td><td>Which designs fit 120 seconds at AWS and fail with 30 at Google Cloud and Azure</td></tr>
    <tr><td><code>IN-03</code></td><td>Rebalance Recommendations</td><td>What a rebalance signal is worth, and how often it's a false alarm</td></tr>
    <!-- Spot Pools & Pricing -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Spot Pools & Pricing</h3></td>
    <td><code>SP-04</code></td><td>Spare Capacity Sources</td><td>Purchase cycles, zone failures in reserve and unsold reservations</td></tr>
    <tr><td><code>SP-05</code></td><td>Spot Price Smoothing</td><td>What prices did before late 2017 and what they've done since</td></tr>
    <tr><td><code>SP-06</code></td><td>Pool Diversification</td><td>Correlated losses, computed for a fleet in 1, 4 and 12 pools</td></tr>
    <tr><td><code>SP-07</code></td><td>Allocation Strategies</td><td>Why the lowest price is often the pool that disappears first</td></tr>
    <!-- Interruption-Tolerant Workloads -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Interruption-Tolerant Workloads</h3></td>
    <td><code>IT-08</code></td><td>Checkpoint Interval (Young's Formula)</td><td>Young's formula with a loss every 6 hours and a save of 40 seconds</td></tr>
    <tr><td><code>IT-09</code></td><td>Effective Cost After Interruptions</td><td>What the training really costs with repeated work and waiting</td></tr>
    <tr><td><code>IT-10</code></td><td>Web Servers on Spot</td><td>How large the share may be when a third leaves at once</td></tr>
    <tr><td><code>IT-11</code></td><td>Workloads Unfit for Spot</td><td>Quorums, long migrations and anything with one copy</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-12</code></td><td>Code Lab</td><td>A job on simulated pools with interruptions, checkpoints and a final bill</td></tr>
    <tr><td><code>RF-13</code></td><td>Glossary</td><td>Pool, interruption, rebalance, preemptible</td></tr>
    <tr><td><code>RF-14</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Notice**: A field that is empty until it isn't
- [L1] **Checkpoint**: Work that doesn't have to be done twice
- [L2] **Machine**: The same silicon as at full price
- [L3] **Pool**: One type in one zone, with its own surplus
- [L4] **Fleet**: Many pools, so that one loss stays small
- [L5] **Provider**: Empty hosts between buying ahead and selling late

## Reference job
nightly fraud training, 4,000 vCPU for 5 hours, 12 pools, checkpoint every 10 minutes

## Running example
Machine 212 of the training job, told at 02:14 that it ends at 02:16
