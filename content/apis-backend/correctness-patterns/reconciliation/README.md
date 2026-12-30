<!-- ENG-14.69 | plan | M -->
# Reconciliation
`ENG-14.69` [Backend & APIs](../../README.md) › Server-Side Engineering › Correctness Patterns

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Your books and the bank's file describe the same money, and only comparing them line by line shows what neither side noticed. The page goes from one matched reference to a finance team that closes the month with every difference explained.

**Needs**: [Double-Entry Ledgers](../double-entry-ledgers/README.md). **Leads to**: [Authorization, Capture & Settlement](../../../internet-platforms/card-payments/authorization-capture-settlement/README.md), [Marketplace Payouts](../../../internet-platforms/money-movement/marketplace-payouts/README.md), [Read Repair & Anti-Entropy](../../../distributed-systems/replication-mechanics/read-repair-anti-entropy/README.md), [Chargebacks & Disputes](../../../internet-platforms/card-payments/chargebacks-disputes/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Matching -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Matching</h3></td>
    <td><code>MA-01</code></td><td>Sources of Discrepancy</td><td>Why correct code on both sides still ends in differences</td></tr>
    <tr><td><code>MA-02</code></td><td>Record Normalization</td><td>Time zones, signs, references cut to 16 characters</td></tr>
    <tr><td><code>MA-03</code></td><td>Exact & Fuzzy Matching</td><td>How rules in stages match 99.99 % and don't match wrongly</td></tr>
    <tr><td><code>MA-04</code></td><td>One-to-Many Matching</td><td>How a single transfer is taken apart into 8,000 payments and a fee</td></tr>
    <tr><td><code>MA-05</code></td><td>Large-Scale Joins</td><td>Sort, hash or SQL, with time and memory</td></tr>
    <!-- Discrepancies -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Discrepancies</h3></td>
    <td><code>DI-06</code></td><td>Discrepancy Types</td><td>Only here, only there, twice, late and wrong amount, with the usual cause</td></tr>
    <tr><td><code>DI-07</code></td><td>Timing Differences</td><td>How long to wait before a gap becomes a case</td></tr>
    <tr><td><code>DI-08</code></td><td>Correcting Entries</td><td>Why a correction is a new entry and never an edit</td></tr>
    <tr><td><code>DI-09</code></td><td>Exception Queue</td><td>What a team can solve by hand, and what must solve itself</td></tr>
    <!-- Operations -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Operations</h3></td>
    <td><code>OP-10</code></td><td>File Integrity Checks</td><td>How a truncated or repeated file is caught before it matches anything</td></tr>
    <tr><td><code>OP-11</code></td><td>Three-Way Reconciliation</td><td>Order, ledger and bank, and what the third side adds</td></tr>
    <tr><td><code>OP-12</code></td><td>Unreconciled Amount by Age</td><td>Open amount by age, instead of a share of matches</td></tr>
    <tr><td><code>OP-13</code></td><td>Non-Financial Reconciliation</td><td>The same method for stock, webhooks and replicas</td></tr>
    <tr><td><code>OP-14</code></td><td>Continuous Reconciliation</td><td>What an hourly check finds before customers do</td></tr>
    <tr><td><code>OP-15</code></td><td>Failures</td><td>A rule that matched by amount alone, a file that nobody missed for 9 days</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-16</code></td><td>Code Lab</td><td>Two files with 7 planted errors, and a matcher that finds them</td></tr>
    <tr><td><code>RF-17</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-18</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Line**: A reference, an amount, a currency and a date
- [L1] **Match**: One line on each side that mean the same
- [L2] **Difference**: Missing, double, late or a different amount
- [L3] **Batch**: One transfer that pays for 8,000 orders
- [L4] **Run**: A daily job that may be repeated
- [L5] **Case**: A difference with an owner and an age
- [L6] **Month end**: A number that finance signs

## Reference run
2,000,000 lines a day from the fictional bank Norden against the ledger, 1 in 10,000 open

## Running example
The 129.90 EUR of ord_7Q2M9KX4 arrive a day later, in one sum with 8,000 others
