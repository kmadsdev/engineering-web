<!-- AD-07.57 | plan | S -->
# Claim Check
`AD-07.57` [System Design](../../README.md) › Service Boundaries › Event Patterns

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Leave the coat in the cloakroom and carry the ticket. The page starts with one message that a broker refuses and ends with a bucket of 90 TB of coats that nobody came back for.

**Needs**: [Message Queues](../../../distributed-systems/messaging-models/message-queues/README.md). **Leads to**: [Object Storage (S3)](../../../data-storage/files-blocks-objects/object-storage/README.md), [Presigned URLs](../../../data-storage/object-storage-features/presigned-urls/README.md), [Retention & Replay](../../../distributed-systems/delivery-guarantees/retention-replay/README.md), [Event Notification vs State Transfer](../event-notification-vs-state-transfer/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Reference Message -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference Message</h3></td>
    <td><code>RM-01</code></td><td>Claim Check Fields</td><td>Fields of a ticket, with the hash that proves the coat</td></tr>
    <tr><td><code>RM-02</code></td><td>Write Order & Crash Cases</td><td>The order of two writes and what each crash leaves</td></tr>
    <tr><td><code>RM-03</code></td><td>Size Threshold</td><td>Two paths in the code against one more hop for all</td></tr>
    <!-- Payload Store -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Payload Store</h3></td>
    <td><code>PS-04</code></td><td>Payload Retention</td><td>Many readers, replays and a fixed lifetime</td></tr>
    <tr><td><code>PS-05</code></td><td>Access Rights</td><td>Rights that travel with the ticket, and those that don't</td></tr>
    <!-- Failures -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Failures</h3></td>
    <td><code>FA-06</code></td><td>Expired Payload on Replay</td><td>Tickets that were valid and coats that were gone</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-07</code></td><td>Formulas</td><td>Broker traffic and cost with and without tickets</td></tr>
    <tr><td><code>RF-08</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Limit**: 256 KB per message
- [L1] **Ticket**: Address, size, hash, expiry
- [L2] **Coat**: An object in a store, written first
- [L3] **Race**: A ticket whose coat isn't there
- [L4] **Bucket**: Coats without owners

## Reference flow
Folha's scanned invoices, 2,000 per hour, 80 MB each, a queue with a 256 KB limit

## Running example
One scan of 80 MB that travels as a ticket of 180 bytes
