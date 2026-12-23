<!-- AD-07.54 | plan | L -->
# Event Sourcing
`AD-07.54` [System Design](../../README.md) › Service Boundaries › Event Patterns

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A bank never stores only your balance, it stores what happened, and the balance is a sum. The page starts with one event of 200 bytes appended at position 42 and ends with a system of 5 billion events that must be read by code written nine years later, and must forget a person on request.

**Needs**: [Aggregates](../../domain-driven-design/aggregates/README.md), [Domain Events](../../domain-driven-design/domain-events/README.md). **Leads to**: [CQRS](../cqrs/README.md), [Double-Entry Ledgers](../../../apis-backend/correctness-patterns/double-entry-ledgers/README.md), [Audit Trails](../../../apis-backend/correctness-patterns/audit-trails/README.md), [Retention & Replay](../../../distributed-systems/delivery-guarantees/retention-replay/README.md), [Memento](../../../low-level-design/behavioral-patterns/memento/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Event Record -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Event Record</h3></td>
    <td><code>ER-01</code></td><td>Event Envelope & Payload</td><td>Type, position, time, cause, payload</td></tr>
    <tr><td><code>ER-02</code></td><td>Intent vs State Diff</td><td>Why "moved house" and "corrected a typo" must be two events</td></tr>
    <tr><td><code>ER-03</code></td><td>Folding State</td><td>Folding 42 events into one number</td></tr>
    <!-- Write Path -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Write Path</h3></td>
    <td><code>WP-04</code></td><td>Expected-Version Append</td><td>The unique key that decides between two transfers</td></tr>
    <tr><td><code>WP-05</code></td><td>Load, Decide & Append</td><td>One command step by step</td></tr>
    <tr><td><code>WP-06</code></td><td>Event Store Table (PostgreSQL)</td><td>An event store in PostgreSQL with one table and one index</td></tr>
    <tr><td><code>WP-07</code></td><td>Global Ordering Gaps</td><td>The gap in the global sequence that skips an event</td></tr>
    <!-- Read Path -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Read Path</h3></td>
    <td><code>RP-08</code></td><td>Snapshots</td><td>At which stream length they pay, and how they rot</td></tr>
    <tr><td><code>RP-09</code></td><td>Projections & Positions</td><td>Restarting exactly where it stopped</td></tr>
    <tr><td><code>RP-10</code></td><td>Temporal Queries</td><td>Answering what the state was, and what we knew</td></tr>
    <tr><td><code>RP-11</code></td><td>Full Replay</td><td>Hours, not days, and how to get there</td></tr>
    <!-- Schema & Data Changes -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Schema & Data Changes</h3></td>
    <td><code>SD-12</code></td><td>Event Upcasting</td><td>Upcasting, weak schemas and new types</td></tr>
    <tr><td><code>SD-13</code></td><td>Compensating Events</td><td>Correcting by adding, never by editing</td></tr>
    <tr><td><code>SD-14</code></td><td>Crypto-Shredding (Right to Erasure)</td><td>Deleting a key instead of an event</td></tr>
    <tr><td><code>SD-15</code></td><td>Side Effects during Replay</td><td>How a rebuild sent 30,000 emails</td></tr>
    <!-- Limits -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Limits</h3></td>
    <td><code>LI-16</code></td><td>Long Streams & Period Closing</td><td>Closing the books at the year's end</td></tr>
    <tr><td><code>LI-17</code></td><td>Cross-Stream Constraints</td><td>The unique email address again</td></tr>
    <tr><td><code>LI-18</code></td><td>Ad Hoc Queries</td><td>Why there is no WHERE without a projection</td></tr>
    <!-- Decisions -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Decisions</h3></td>
    <td><code>DE-19</code></td><td>Ledger, Audit Log & CDC Alternatives</td><td>Neighbors that give half of it for a tenth of the price</td></tr>
    <tr><td><code>DE-20</code></td><td>Suitable Domains</td><td>Money, stock and medicine, not the settings page</td></tr>
    <tr><td><code>DE-21</code></td><td>Long-Term Experience Reports</td><td>Published experience, good and bad</td></tr>
    <tr><td><code>DE-22</code></td><td>CRUD Events</td><td>How a stream of row copies had every cost and no benefit</td></tr>
    <!-- Reference -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-23</code></td><td>Formulas</td><td>Storage, snapshot interval and replay time with worked numbers</td></tr>
    <tr><td><code>RF-24</code></td><td>Code Lab</td><td>An event store in SQLite with two competing writers</td></tr>
    <tr><td><code>RF-25</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-26</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Event**: 200 bytes that nobody may change
- [L1] **Append**: "Position 42, if nobody else has it"
- [L2] **Stream**: The life of one account
- [L3] **Fold**: State as the sum of what happened
- [L4] **Snapshot**: A shortcut that can be thrown away
- [L5] **Projection**: A question answered from the past
- [L6] **Store**: 540 million events per year
- [L7] **Decade**: Old events, new code, new laws

## Reference bank
Ipê's new accounts, 6 M streams, 90 events per account and year, 200 bytes each, PostgreSQL 17

## Running example
Account 5-1187, from Opened to the 42nd event, with two transfers that arrive in the same millisecond
