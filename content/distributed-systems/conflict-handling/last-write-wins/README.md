<!-- AD-08.28 | plan | S -->
# Last-Write-Wins
`AD-08.28` [Distributed Systems](../../README.md) › Replica Consistency › Conflict Handling

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Two timestamps, one comparison, one value thrown away. The loser gets the same success message as the winner. The page follows one lost edit from a clock 50 ms ahead to counters and carts that shrink, and lists the data for which it's fine.

**Needs**: [Clock Skew & NTP](../../time-order/clock-skew-ntp/README.md). **Leads to**: [Siblings & Application Merges](../siblings-application-merges/README.md), [Tombstones](../../../data-storage/document-wide-column-engines/tombstones/README.md), [Lost Updates & Write Skew](../../../data-storage/isolation-locking/lost-updates-write-skew/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Timestamp Rule -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Timestamp Rule</h3></td>
    <td><code>TR-01</code></td><td>Silent Overwrite</td><td>Two clocks, two writes and the later one lost</td></tr>
    <tr><td><code>TR-02</code></td><td>Timestamp Source</td><td>Client, coordinator or leader, and what each one breaks</td></tr>
    <tr><td><code>TR-03</code></td><td>Timestamp Ties</td><td>How Cassandra breaks a tie, and the mixed row it can leave</td></tr>
    <tr><td><code>TR-04</code></td><td>Future Timestamps</td><td>How one clock a day ahead blocks a key until tomorrow</td></tr>
    <!-- Safe Usage -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Safe Usage</h3></td>
    <td><code>SU-05</code></td><td>Immutable Keys</td><td>Immutable keys that have nothing to lose</td></tr>
    <tr><td><code>SU-06</code></td><td>Column-Level Resolution</td><td>How finer cells turn a lost row into a merged one</td></tr>
    <tr><td><code>SU-07</code></td><td>Counters & Collections</td><td>Two cases where it's always wrong</td></tr>
    <tr><td><code>SU-08</code></td><td>Conditional Writes</td><td>The price of asking first</td></tr>
    <tr><td><code>SU-09</code></td><td>Cassandra Lost Writes, 2013</td><td>The 28 % of confirmed writes Jepsen saw vanish, and which part is still true</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-10</code></td><td>LWW by Database</td><td>Cassandra, S3, DynamoDB global tables and Redis, with their clock</td></tr>
    <tr><td><code>RF-11</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-12</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Timestamp**: 8 bytes next to the value
- [L1] **Comparison**: The larger number stays
- [L2] **Row**: One winner per column or per row
- [L3] **Replica**: All copies agree on the wrong answer
- [L4] **Product**: A success message for a deleted write

## Reference conflict
2 replicas with clocks 50 ms apart, 64-bit microsecond timestamps per column, 1 cart row

## Running example
Ana adds bread to cart 42 after Bruno adds milk, and her bread is gone
