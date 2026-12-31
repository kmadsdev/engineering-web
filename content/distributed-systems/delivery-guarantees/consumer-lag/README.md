<!-- AD-08.89 | plan | S -->
# Consumer Lag
`AD-08.89` [Distributed Systems](../../README.md) › Messaging › Delivery Guarantees

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

The newest event has number 9,000,000 and the reader is at 8,400,000. That can be five seconds or five hours, and only the rate tells which. The page turns offsets into time, computes the way back, and separates one stuck partition from a group that is too small.

**Needs**: [Consumer Groups](../../messaging-models/consumer-groups/README.md). **Leads to**: [Backpressure](../../../reliability-performance/resilience-patterns/backpressure/README.md), [Pod Autoscaling (HPA, VPA, KEDA)](../../../devops-platform/scheduling-scaling/pod-autoscaling/README.md), [Retention & Replay](../retention-replay/README.md), [Little's Law](../../../reliability-performance/performance-laws/littles-law/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Measurement -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Measurement</h3></td>
    <td><code>ME-01</code></td><td>Offset Lag vs Time Lag</td><td>Why records say little, and how to turn them into seconds</td></tr>
    <tr><td><code>ME-02</code></td><td>Per-Partition Lag</td><td>One stuck partition hidden by eleven healthy ones</td></tr>
    <tr><td><code>ME-03</code></td><td>Orphaned Groups</td><td>A group that no longer exists and still raises alarms</td></tr>
    <!-- Recovery -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Recovery</h3></td>
    <td><code>RE-04</code></td><td>Catch-Up Time</td><td>30 minutes of standstill and 1.7 hours of recovery, computed</td></tr>
    <tr><td><code>RE-05</code></td><td>Consumer Scaling</td><td>When they help, and when partitions or the database are the limit</td></tr>
    <tr><td><code>RE-06</code></td><td>Lag Patterns</td><td>Three shapes of the graph and the first check for each</td></tr>
    <tr><td><code>RE-07</code></td><td>Offset Skipping</td><td>When old events are worth less than new ones</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-08</code></td><td>Alert Rules</td><td>Age, trend and time to retention, with thresholds</td></tr>
    <tr><td><code>RF-09</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-10</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Offset**: Two numbers and their difference
- [L1] **Partition**: One of twelve that may be stuck alone
- [L2] **Rate**: Arriving against processed
- [L3] **Group**: Spare capacity that decides about recovery
- [L4] **Customer**: An invoice that comes an hour late

## Reference group
billing with 4 members at 150 events/s each, 463 events/s at peak, 30 minutes of standstill

## Running example
Billing stops for 30 minutes at the peak and needs hours to catch up
