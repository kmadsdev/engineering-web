<!-- AD-08.103 | plan | S -->
# Priorities & Preemption
`AD-08.103` [Distributed Systems](../../README.md) › Cluster Management › Cluster Scheduling

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

The checkout needs 2 cores and every machine is full. Somewhere a batch task of low rank gets a signal and has a few seconds to save its work. The page picks that victim, stops the chain of evictions behind it, and explains why some work should be cheap to kill.

**Needs**: [Task Placement & Bin Packing](../task-placement-bin-packing/README.md). **Leads to**: [Gang Scheduling](../gang-scheduling/README.md), [Graceful Shutdown](../../../reliability-performance/resilience-patterns/graceful-shutdown/README.md), [Load Shedding](../../../reliability-performance/resilience-patterns/load-shedding/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Preemption -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Preemption</h3></td>
    <td><code>PR-01</code></td><td>Victim Selection</td><td>How a scheduler chooses victims on one machine, by hand</td></tr>
    <tr><td><code>PR-02</code></td><td>Eviction Notice</td><td>What a task can save between warning and kill</td></tr>
    <tr><td><code>PR-03</code></td><td>Preemption Cascades</td><td>Why production may not evict production</td></tr>
    <tr><td><code>PR-04</code></td><td>Lost Work & Checkpoint Interval</td><td>Work thrown away, and checkpoints from an interval formula</td></tr>
    <!-- Policy -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Policy</h3></td>
    <td><code>PO-05</code></td><td>Priority vs Quota</td><td>Who may ask for what, and who pays</td></tr>
    <tr><td><code>PO-06</code></td><td>Priority Inflation</td><td>Rank inflation and its cure</td></tr>
    <tr><td><code>PO-07</code></td><td>Spot Instances</td><td>The same idea sold to customers</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-08</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-09</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Signal**: A warning and 30 s
- [L1] **Task**: A rank and a price for its death
- [L2] **Machine**: Which set of victims frees 2 cores
- [L3] **Queue**: Evicted tasks that look for room again
- [L4] **Company**: Cheap capacity that can vanish

## Reference cell
640,000 cores at 97 % allocation, bands for production, batch and best effort, 30 s of warning

## Running example
A checkout task replaces a video encoder that is 40 minutes into its work
