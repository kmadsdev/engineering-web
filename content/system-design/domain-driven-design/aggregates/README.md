<!-- AD-07.42 | plan | M -->
# Aggregates
`AD-07.42` [System Design](../../README.md) › Architecture Styles › Domain-Driven Design

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A rule that must never be broken, even for a millisecond, needs one owner and one lock. The page starts with two people who add a line to the same order in the same second and ends with the unit by which a system is locked, stored and split over machines.

**Needs**: [Bounded Contexts](../bounded-contexts/README.md), [Atomicity (All or nothing)](../../../data-storage/acid/atomicity/README.md). **Leads to**: [Optimistic vs Pessimistic Locking](../../../data-storage/isolation-locking/optimistic-vs-pessimistic-locking/README.md), [Domain Events](../domain-events/README.md), [Choosing a Shard Key](../../../distributed-systems/shard-operations/choosing-a-shard-key/README.md), [Lost Updates & Write Skew](../../../data-storage/isolation-locking/lost-updates-write-skew/README.md), [Event Sourcing](../../event-patterns/event-sourcing/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Invariants -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Invariants</h3></td>
    <td><code>IN-01</code></td><td>Concurrent Invariant Violation</td><td>How two valid changes make an invalid order</td></tr>
    <tr><td><code>IN-02</code></td><td>Immediate vs Eventual Consistency</td><td>Asking the business how long a rule may be broken</td></tr>
    <tr><td><code>IN-03</code></td><td>Aggregate Root</td><td>Why nobody may hold a reference to a line</td></tr>
    <!-- Aggregate Size -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Aggregate Size</h3></td>
    <td><code>AS-04</code></td><td>Oversized Aggregate</td><td>Loading 4,000 rows to change one</td></tr>
    <tr><td><code>AS-05</code></td><td>Conflict Probability</td><td>Writers, duration, and the chance to collide</td></tr>
    <tr><td><code>AS-06</code></td><td>References by ID</td><td>Referring to others without loading them</td></tr>
    <!-- Persistence -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Persistence</h3></td>
    <td><code>PE-07</code></td><td>Version Column (Optimistic Lock)</td><td><code>UPDATE ... WHERE version = 7</code> and what zero rows mean</td></tr>
    <tr><td><code>PE-08</code></td><td>Mapping to Tables, Documents & Keys</td><td>One aggregate in PostgreSQL, MongoDB and DynamoDB</td></tr>
    <tr><td><code>PE-09</code></td><td>Read Path Bypass</td><td>When to go around the aggregate</td></tr>
    <!-- Between Aggregates -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Between Aggregates</h3></td>
    <td><code>BA-10</code></td><td>Single-Aggregate Transactions</td><td>The rule, and three honest exceptions</td></tr>
    <tr><td><code>BA-11</code></td><td>Follow-Up via Events</td><td>An event, and a second transaction</td></tr>
    <tr><td><code>BA-12</code></td><td>Set-Based Invariants</td><td>Unique email addresses, and why no aggregate can promise that</td></tr>
    <tr><td><code>BA-13</code></td><td>Contended Aggregate</td><td>How one lock turned 46 orders/s into 4</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-14</code></td><td>Code Lab</td><td>Two writers, with and without a version check</td></tr>
    <tr><td><code>RF-15</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Rule**: The sum of the lines stays under 5,000
- [L1] **Version number**: 4 bytes that notice the second writer
- [L2] **Root**: The only door to the lines
- [L3] **Transaction**: One aggregate, one commit
- [L4] **Conflict rate**: Too large means people wait for each other
- [L5] **Shard**: The unit that never has to be split

## Reference shop
Maré's Order, at most 100 lines, credit limit of 5,000, 46 orders/s at peak, PostgreSQL 17

## Running example
Two clerks add a line to order 8 412 907 at the same moment, and together they break the credit limit
