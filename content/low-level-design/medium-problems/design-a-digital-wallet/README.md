<!-- HP-05.124 | plan | M -->
# Design a Digital Wallet
`HP-05.124` [Low-Level Design](../../README.md) › LLD Practice Problems › Medium Problems

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A wallet is a set of entries that always add up to zero, and the balance is only their sum. The page goes from one 64-bit number of cents to 50 million accounts and an auditor.

**Needs**: [Deadlock](../../concurrency-challenges/deadlock/README.md), [Integer Overflow](../../../languages-compilers/data-representation/integer-overflow/README.md). **Leads to**: [Design Splitwise](../../hard-problems/design-splitwise/README.md), [Design an ATM](../design-an-atm/README.md), [Sagas](../../../distributed-systems/transaction-protocols/sagas/README.md), [Unit of Work](../../application-patterns/unit-of-work/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Transfer Correctness -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Transfer Correctness</h3></td>
    <td><code>TC-01</code></td><td>Double-Entry Transfers</td><td>One transfer, one transaction, one sum of zero</td></tr>
    <tr><td><code>TC-02</code></td><td>Idempotency Keys</td><td>Why the request that came twice is harmless</td></tr>
    <tr><td><code>TC-03</code></td><td>Account Lock Ordering</td><td>Locking two accounts in one order</td></tr>
    <tr><td><code>TC-04</code></td><td>Overdraft Prevention</td><td>Check and debit as one step</td></tr>
    <!-- Ledger Design -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Ledger Design</h3></td>
    <td><code>LD-05</code></td><td>Money Representation</td><td>Why amounts are integers with a currency</td></tr>
    <tr><td><code>LD-06</code></td><td>Balance Caching</td><td>Sum of entries, stored number and how to compare them</td></tr>
    <tr><td><code>LD-07</code></td><td>Reversing Entries</td><td>Correcting with new entries</td></tr>
    <tr><td><code>LD-08</code></td><td>Holds & Captures</td><td>Holds, captures and what "available" means</td></tr>
    <tr><td><code>LD-09</code></td><td>Funds in Transit</td><td>Accounts for amounts in transit from a bank</td></tr>
    <!-- Limits & Fees -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Limits & Fees</h3></td>
    <td><code>LF-10</code></td><td>Daily Limits</td><td>A window that two requests can slip through</td></tr>
    <tr><td><code>LF-11</code></td><td>Currency Conversion</td><td>Two currencies, four entries and who keeps the rounding</td></tr>
    <tr><td><code>LF-12</code></td><td>Fee Entries</td><td>Where the third party appears in the books</td></tr>
    <!-- Implementation -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Implementation</h3></td>
    <td><code>IM-13</code></td><td>Wallet in Java & SQL</td><td>Transfer, hold and reversal</td></tr>
    <tr><td><code>IM-14</code></td><td>Conservation Test</td><td>A test whose only question is whether the sum is still the same</td></tr>
    <!-- Scaling -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Scaling</h3></td>
    <td><code>SC-15</code></td><td>Hot Accounts</td><td>One hot account, and how to split it</td></tr>
    <tr><td><code>SC-16</code></td><td>Bank Reconciliation</td><td>Finding the one missing cent every morning</td></tr>
    <tr><td><code>SC-17</code></td><td>Cross-Shard Transfers</td><td>When Ana and Bruno live in different databases</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-18</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-19</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Cent**: An integer, never a floating-point number
- [L1] **Entry**: An account, a sign and an amount
- [L2] **Transfer**: Two entries that add up to zero
- [L3] **Ledger**: Entries that are only ever added
- [L4] **Wallet**: Balance, holds and limits
- [L5] **Company**: Books that must match the bank

## Reference wallet
1 million accounts in cents, double entries, 200 transfers per second, limits per day

## Running example
Ana sends Bruno 25.00, her phone loses the answer and sends the request again
