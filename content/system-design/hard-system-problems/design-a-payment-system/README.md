<!-- AD-07.108 | plan | L -->
# Design a Payment System (Stripe)
`AD-07.108` [System Design](../../README.md) › System Design Practice Problems › Hard System Problems

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

What only this problem teaches is doubt, the state between yes and no in which the money may have moved. The page starts with one request that times out after 30 s and ends with a company that checks 10 million payments per day against files from banks.

**Needs**: [Idempotency](../../../apis-backend/correctness-patterns/idempotency/README.md), [Double-Entry Ledgers](../../../apis-backend/correctness-patterns/double-entry-ledgers/README.md), [Authorization, Capture & Settlement](../../../internet-platforms/card-payments/authorization-capture-settlement/README.md). **Leads to**: [Payment State Machines](../../../internet-platforms/money-movement/payment-state-machines/README.md), [Reconciliation](../../../apis-backend/correctness-patterns/reconciliation/README.md), [Card Tokenization](../../../internet-platforms/card-payments/card-tokenization/README.md), [Fraud & Risk Scoring](../../../machine-learning/prediction-problems/fraud-risk-scoring/README.md), [Two Generals Problem](../../../distributed-systems/fundamental-limits/two-generals-problem/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Load Estimates -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Load Estimates</h3></td>
    <td><code>LE-01</code></td><td>Payment Volume</td><td>116 per second, 450 M EUR per day, and why the rate is the easy part</td></tr>
    <tr><td><code>LE-02</code></td><td>Cost of an Error Rate</td><td>0.01 % wrong is 1,000 angry people per day</td></tr>
    <tr><td><code>LE-03</code></td><td>Availability Target for Checkout</td><td>A minute offline in payments that never come back</td></tr>
    <!-- Payment Flow -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Payment Flow</h3></td>
    <td><code>PF-04</code></td><td>Payment Request Path</td><td>From a card form to a yes in under 2 s, hop by hop</td></tr>
    <tr><td><code>PF-05</code></td><td>Payment States</td><td>The states of 42.90 EUR, and the only allowed steps between them</td></tr>
    <tr><td><code>PF-06</code></td><td>Payments API</td><td>Create, confirm, capture, refund, with real bodies</td></tr>
    <tr><td><code>PF-07</code></td><td>Asynchronous Results</td><td>A redirect, a phone approval, and an answer next Tuesday</td></tr>
    <!-- Unknown Outcomes -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Unknown Outcomes</h3></td>
    <td><code>UO-08</code></td><td>Timeout after Submission</td><td>What you may do when the bank stays silent</td></tr>
    <tr><td><code>UO-09</code></td><td>Status Inquiry & Reversal</td><td>Asking what happened, or taking it back</td></tr>
    <tr><td><code>UO-10</code></td><td>Idempotency Keys in Payments</td><td>One key per intention, stored before the call</td></tr>
    <tr><td><code>UO-11</code></td><td>Late Success</td><td>A yes that arrives after the shopper paid in another way</td></tr>
    <tr><td><code>UO-12</code></td><td>Webhook Delivery to Merchants</td><td>The shop hears it twice, or before its own answer</td></tr>
    <!-- Money Records -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Money Records</h3></td>
    <td><code>MR-13</code></td><td>Ledger Postings for One Payment</td><td>42.90 as entries for shop, fee and bank</td></tr>
    <tr><td><code>MR-14</code></td><td>Payment, Attempt & Entry Tables</td><td>Rows with real values and constraints that guard them</td></tr>
    <tr><td><code>MR-15</code></td><td>Refunds & Partial Captures</td><td>Sums that may never exceed the first one</td></tr>
    <tr><td><code>MR-16</code></td><td>Payouts & Balances</td><td>When money becomes available to the shop</td></tr>
    <!-- Bank Connections -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Bank Connections</h3></td>
    <td><code>BC-17</code></td><td>Acquirer Adapters</td><td>Three protocols and 400 decline codes behind one interface</td></tr>
    <tr><td><code>BC-18</code></td><td>Smart Routing & Retries</td><td>Which bank to ask, and when a second try helps</td></tr>
    <tr><td><code>BC-19</code></td><td>Reconciliation with Bank Files</td><td>Three lists that must agree, and the 0.02 % that don't</td></tr>
    <tr><td><code>BC-20</code></td><td>Card Data Isolation</td><td>A small vault, so that the rest never sees a number</td></tr>
    <tr><td><code>BC-21</code></td><td>Fraud Check in the Flow</td><td>80 ms for a decision that costs money both ways</td></tr>
    <!-- Architecture -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Architecture</h3></td>
    <td><code>AR-22</code></td><td>Payment System Diagram</td><td>Vault, core, ledger, connectors, files</td></tr>
    <tr><td><code>AR-23</code></td><td>Transaction Boundaries</td><td>What commits together, and where the call to the bank stands</td></tr>
    <tr><td><code>AR-24</code></td><td>Active-Active Payments</td><td>Two regions, one key, and who owns it</td></tr>
    <!-- Failures & Scale -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Failures & Scale</h3></td>
    <td><code>FS-25</code></td><td>Duplicate Charge</td><td>A retry with a new key, and the letter to 9,000 people</td></tr>
    <tr><td><code>FS-26</code></td><td>Stripe API Degradation, July 2019</td><td>Two database faults and a rollback that made it worse</td></tr>
    <tr><td><code>FS-27</code></td><td>Cost per Payment</td><td>Machines are cents, fees and disputes aren't</td></tr>
    <tr><td><code>FS-28</code></td><td>Payments at 1 B per Day</td><td>Pieces by merchant, and the largest merchant</td></tr>
    <!-- Reference -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-29</code></td><td>Formulas</td><td>Error cost, float and reconciliation rates with worked numbers</td></tr>
    <tr><td><code>RF-30</code></td><td>Code Lab</td><td>A payment core against a fake bank that times out</td></tr>
    <tr><td><code>RF-31</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-32</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Request**: A key that makes it safe to repeat
- [L1] **Attempt**: Yes, no, or unknown
- [L2] **Payment**: A state machine with money in it
- [L3] **Entry pair**: A debit and a credit that sum to zero
- [L4] **Connection**: A bank with its own hours, codes and moods
- [L5] **File**: What the bank says happened yesterday
- [L6] **Day**: 450 M EUR in, and out again two days later
- [L7] **Regulator**: Every change, by whom, for years

## Reference processor
10 M payments per day, 116/s on average, 1,200/s at peak, 45 EUR on average, 3 bank connections

## Running example
A payment of 42.90 EUR for order 8 412 907 whose bank answers after the timeout, and says yes
