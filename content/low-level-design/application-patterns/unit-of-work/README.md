<!-- HP-05.64 | plan | S -->
# Unit of Work
`HP-05.64` [Low-Level Design](../../README.md) › Design Patterns › Application Patterns

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

While you change objects, something must remember which ones, and write them all or none. The page goes from a dirty flag to the version column that stops two editors from overwriting each other.

**Needs**: [Repository](../repository/README.md). **Leads to**: [Active Record vs Data Mapper](../active-record-vs-data-mapper/README.md), [Transactional Outbox](../../../distributed-systems/transaction-protocols/transactional-outbox/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Change Tracking -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Change Tracking</h3></td>
    <td><code>CT-01</code></td><td>Snapshots, Dirty Flags & Proxies</td><td>Three ways to find the dirty objects, with their memory</td></tr>
    <tr><td><code>CT-02</code></td><td>Session Identity Map</td><td>Why order 1007 must be one object per session</td></tr>
    <tr><td><code>CT-03</code></td><td>Large Sessions</td><td>When comparing costs more than writing</td></tr>
    <!-- Flush -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Flush</h3></td>
    <td><code>FL-04</code></td><td>Statement Ordering</td><td>Sorting inserts and deletes by foreign key</td></tr>
    <tr><td><code>FL-05</code></td><td>Auto-Flush</td><td>Why a query in the middle writes to the database</td></tr>
    <tr><td><code>FL-06</code></td><td>Statement Batching</td><td>Why 5 round trips at 2 ms each can become 1</td></tr>
    <!-- Concurrency Conflicts -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Concurrency Conflicts</h3></td>
    <td><code>CC-07</code></td><td>Optimistic Locking</td><td>How an UPDATE that changes 0 rows reports a lost race</td></tr>
    <tr><td><code>CC-08</code></td><td>Transaction Retries</td><td>Why the same objects can't be saved again</td></tr>
    <tr><td><code>CC-09</code></td><td>Side Effects in Transactions</td><td>What a unit of work can't take back</td></tr>
    <tr><td><code>CC-10</code></td><td>Long Transactions</td><td>One transaction around a call to a slow partner</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-11</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-12</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Flag**: This object was changed
- [L1] **Snapshot**: The loaded values, kept for comparison
- [L2] **Change set**: New, dirty and removed
- [L3] **Transaction**: All 5 statements or none
- [L4] **Conflict**: A version number that somebody else raised first

## Reference session
One request that changes an Order, removes 1 line, adds 1 and updates the Stock of 2 products

## Running example
Commit writes 5 statements in an order that no foreign key forbids
