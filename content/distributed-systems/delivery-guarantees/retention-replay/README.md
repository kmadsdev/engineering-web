<!-- AD-08.88 | plan | S -->
# Retention & Replay
`AD-08.88` [Distributed Systems](../../README.md) › Messaging › Delivery Guarantees

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A bug has written wrong totals since Tuesday. The events are still there for seven days, so the past can be computed again, if nobody gets a second email. The page prices each day of history, finds the starting offset, and runs old events beside the live ones.

**Needs**: [Log-Based Streaming](../../messaging-models/log-based-streaming/README.md). **Leads to**: [Backfills](../../../data-engineering/pipelines/backfills/README.md), [Key-Based Log Compaction](../../log-internals/key-based-log-compaction/README.md), [Event Sourcing](../../../system-design/event-patterns/event-sourcing/README.md), [Retention & Deletion](../../../data-engineering/data-governance/retention-deletion/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Retention -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Retention</h3></td>
    <td><code>RE-01</code></td><td>Storage Cost</td><td>3 TB on local disks, or a third of that in object storage</td></tr>
    <tr><td><code>RE-02</code></td><td>Time & Size Limits</td><td>Which limit wins on a busy day, and what vanishes early</td></tr>
    <tr><td><code>RE-03</code></td><td>Offset Out of Range</td><td>The consumer whose next event was deleted</td></tr>
    <!-- Replay -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Replay</h3></td>
    <td><code>RP-04</code></td><td>Offset Lookup by Time</td><td>How a time becomes 64 positions</td></tr>
    <tr><td><code>RP-05</code></td><td>Parallel Consumer Group</td><td>New results in a new table, then a switch</td></tr>
    <tr><td><code>RP-06</code></td><td>Side Effect Suppression</td><td>Separating computing from acting</td></tr>
    <tr><td><code>RP-07</code></td><td>Replay Throughput</td><td>3 TB at 500 MB/s is 1.7 hours, and what that does to live readers</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-08</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-09</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Event**: Read once, kept anyway
- [L1] **Offset by time**: The first event after Tuesday 14:00
- [L2] **Disk**: 3 TB for each day kept
- [L3] **Replay**: Hours of old traffic beside the new
- [L4] **Business**: Mistakes that can be corrected until day 7

## Reference topic
clickstream of REF-SHOP, 1 TB a day, 3 copies, 7 days = 21 TB, replay at 500 MB/s

## Running example
Revenue totals since Tuesday 14:00 are computed again on Friday
