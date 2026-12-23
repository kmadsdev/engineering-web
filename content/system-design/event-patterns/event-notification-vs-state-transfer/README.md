<!-- AD-07.55 | plan | S -->
# Event Notification vs State Transfer
`AD-07.55` [System Design](../../README.md) › Service Boundaries › Event Patterns

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

An event can say "customer 77 031 changed" or it can bring the new address along. The page starts with two messages, 60 bytes and 2 KB, and ends with five teams that either call back at the same second or keep a copy each.

**Needs**: [Event-Driven Architecture](../../distributed-styles/event-driven-architecture/README.md). **Leads to**: [Claim Check](../claim-check/README.md), [Key-Based Log Compaction](../../../distributed-systems/log-internals/key-based-log-compaction/README.md), [Event Contracts (AsyncAPI, CloudEvents)](../../../apis-backend/contract-design/event-contracts/README.md), [Webhooks](../../../apis-backend/push-streaming-styles/webhooks/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Payload Size -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Payload Size</h3></td>
    <td><code>PS-01</code></td><td>Notification with Callback</td><td>The callback load of 40 changes per second</td></tr>
    <tr><td><code>PS-02</code></td><td>Event-Carried State Transfer</td><td>Independence, paid in storage and in staleness</td></tr>
    <tr><td><code>PS-03</code></td><td>Callback Race</td><td>When the callback returns a later truth</td></tr>
    <!-- Hybrids -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Hybrids</h3></td>
    <td><code>HY-04</code></td><td>Delta Events</td><td>Deltas, and the reader that missed one</td></tr>
    <tr><td><code>HY-05</code></td><td>Entity Version in Events</td><td>How a reader knows that it holds something newer</td></tr>
    <!-- Decisions -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Decisions</h3></td>
    <td><code>DE-06</code></td><td>Personal Data in Events</td><td>Personal data in a message that is kept for 30 days</td></tr>
    <tr><td><code>DE-07</code></td><td>Callback Overload</td><td>How a million bells took down the source</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-08</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-09</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Message**: 60 bytes or 2 KB
- [L1] **Reaction**: Ask back, or use what you have
- [L2] **Race**: The answer is newer than the event
- [L3] **Copy**: Data that lives in five places
- [L4] **Company**: Who may see which field

## Reference shop
Maré's CustomerChanged, 40/s in a batch import, 5 readers, 60 bytes or 2 KB

## Running example
Customer 77 031 moves to Porto, told once with a bell and once with the full address
