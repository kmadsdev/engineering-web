<!-- AD-08.74 | plan | S -->
# Transactional Inbox
`AD-08.74` [Distributed Systems](../../README.md) › Distributed Transactions › Transaction Protocols

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

The message comes a second time because the first acknowledgment was lost. If its ID was saved in the same commit as its effect, the second insert fails and nothing happens twice. The page is that one insert, its place in the transaction, and how long to remember.

**Needs**: [At-Least-Once Delivery](../../delivery-guarantees/at-least-once-delivery/README.md). **Leads to**: [Exactly-Once Processing](../../delivery-guarantees/exactly-once-processing/README.md), [Idempotency](../../../apis-backend/correctness-patterns/idempotency/README.md), [Upserts & Conditional Writes](../../../data-storage/sql/upserts-conditional-writes/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Deduplication -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Deduplication</h3></td>
    <td><code>DE-01</code></td><td>Inbox Insert</td><td>Insert, conflict, skip and acknowledge, step by step</td></tr>
    <tr><td><code>DE-02</code></td><td>Atomic ID & Effect</td><td>Why checking first and saving later still doubles</td></tr>
    <tr><td><code>DE-03</code></td><td>Concurrent Duplicates</td><td>What the unique index does with both at once</td></tr>
    <tr><td><code>DE-04</code></td><td>Message Identity</td><td>The producer's name for the event, never the broker's number</td></tr>
    <!-- Limits -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Limits</h3></td>
    <td><code>LI-05</code></td><td>Deduplication Window</td><td>Rows, gigabytes and the replay that comes on day 8</td></tr>
    <tr><td><code>LI-06</code></td><td>Non-Transactional Effects</td><td>What to do when the effect is an email</td></tr>
    <tr><td><code>LI-07</code></td><td>Naturally Idempotent Updates</td><td>Updates that need no inbox at all</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-08</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-09</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Row**: A message ID that can exist once
- [L1] **Commit**: ID and effect together
- [L2] **Consumer**: Two workers with the same message
- [L3] **Table**: 28 million IDs in a week
- [L4] **System**: Repeats that nobody notices

## Reference inbox
table of message IDs with a unique index, 4 million messages/day and 463/s at peak, 16-byte IDs, kept for 7 days

## Running example
The OrderPaid event for order 7001 arrives twice within 40 ms
