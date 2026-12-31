<!-- HP-05.133 | plan | M -->
# Design Splitwise
`HP-05.133` [Low-Level Design](../../README.md) › LLD Practice Problems › Hard Problems

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Splitting a dinner by three already leaves a cent over. The page goes from that cent to a settlement problem that no fast algorithm solves exactly.

**Needs**: [Design a Digital Wallet](../../medium-problems/design-a-digital-wallet/README.md). **Leads to**: [Strategy](../../behavioral-patterns/strategy/README.md), [Specification](../../application-patterns/specification/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Expense Model -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Expense Model</h3></td>
    <td><code>EM-01</code></td><td>Split Types</td><td>Equal, exact, percentage and shares behind one function</td></tr>
    <tr><td><code>EM-02</code></td><td>Remainder Allocation</td><td>Who gets the last cent of 100.00 divided by 3</td></tr>
    <tr><td><code>EM-03</code></td><td>Multiple Payers</td><td>Two people who paid one bill</td></tr>
    <tr><td><code>EM-04</code></td><td>Zero-Sum Invariant</td><td>The one check that catches most bugs</td></tr>
    <!-- Balances -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Balances</h3></td>
    <td><code>BA-05</code></td><td>Pairwise Debts</td><td>What Ana owes Bruno, and why the order of pairs matters</td></tr>
    <tr><td><code>BA-06</code></td><td>Net Balances</td><td>One number per person, and what it forgets</td></tr>
    <tr><td><code>BA-07</code></td><td>Settlement Payments</td><td>Why paying back is not an expense</td></tr>
    <tr><td><code>BA-08</code></td><td>Edited Expenses</td><td>How a change from last month moves today's balance</td></tr>
    <!-- Debt Simplification -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Debt Simplification</h3></td>
    <td><code>DS-09</code></td><td>Greedy Settlement</td><td>Largest debtor pays largest creditor, at most n - 1 payments</td></tr>
    <tr><td><code>DS-10</code></td><td>Minimum Number of Payments</td><td>Why it hides subset sum, and an exact answer for 5 people</td></tr>
    <tr><td><code>DS-11</code></td><td>Preserved Relationships</td><td>Why some people refuse to pay a stranger</td></tr>
    <!-- Implementation -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Implementation</h3></td>
    <td><code>IM-12</code></td><td>Expense Splitter Implementation</td><td>Splits, balances and settlement in Java and Python</td></tr>
    <tr><td><code>IM-13</code></td><td>Property Tests</td><td>10,000 random groups that must always sum to zero</td></tr>
    <tr><td><code>IM-14</code></td><td>Concurrent Edits</td><td>Two phones that change the same expense</td></tr>
    <!-- Extensions -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Extensions</h3></td>
    <td><code>EX-15</code></td><td>Multiple Currencies</td><td>Which day's rate counts, and in which currency the group settles</td></tr>
    <tr><td><code>EX-16</code></td><td>Recurring Expenses</td><td>Rent on the first of the month without duplicates</td></tr>
    <tr><td><code>EX-17</code></td><td>Offline Entries</td><td>Expenses added on a mountain and merged later</td></tr>
    <tr><td><code>EX-18</code></td><td>Large Groups</td><td>400 members and a list of balances that opens at once</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-19</code></td><td>Settlement Lab</td><td>Greedy against exact on random groups, with counts</td></tr>
    <tr><td><code>RF-20</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-21</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Cent**: The remainder that belongs to someone
- [L1] **Share**: One person's part of one expense
- [L2] **Balance**: A sum of shares and payments
- [L3] **Group**: Balances that add up to zero
- [L4] **Settlement**: A short list of payments
- [L5] **Product**: Groups that last for years

## Reference group
Lisbon trip with 5 friends, 23 expenses, 1,184.60 euros

## Running example
Ana pays 100.00 for three, Bruno pays 45.50 for five, and Carla wants to settle everything
