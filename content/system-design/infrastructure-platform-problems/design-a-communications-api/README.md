<!-- AD-07.125 | plan | M -->
# Design a Communications API (Twilio)
`AD-07.125` [System Design](../../README.md) › System Design Practice Problems › Infrastructure & Platform Problems

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

What only this problem teaches is a fast front and a slow world behind it, so the queue is the product. The page starts with one number that may send one SMS per second and ends with a customer whose campaign needs 12 days, or 280 numbers.

**Needs**: [Queue-Based Load Leveling](../../scaling-techniques/queue-based-load-leveling/README.md), [Webhooks](../../../apis-backend/push-streaming-styles/webhooks/README.md). **Leads to**: [SMS Routes & Delivery Receipts](../../../internet-platforms/telephony-text-messages/sms-routes-delivery-receipts/README.md), [One-Time Codes & Toll Fraud](../../../internet-platforms/telephony-text-messages/one-time-codes-toll-fraud/README.md), [Webhook Signatures & Retries](../../../apis-backend/developer-facing-apis/webhook-signatures-retries/README.md), [Design a Notification Service](../../easy-system-problems/design-a-notification-service/README.md), [Phone Networks (SIP, PSTN)](../../../internet-platforms/telephony-text-messages/phone-networks/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Load Estimates -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Load Estimates</h3></td>
    <td><code>LE-01</code></td><td>Accept Rate vs Send Rate</td><td>A million in a minute, 11.6 days at one per second</td></tr>
    <tr><td><code>LE-02</code></td><td>Segment Arithmetic</td><td>How one emoji doubles an invoice</td></tr>
    <!-- Sending -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Sending</h3></td>
    <td><code>SE-03</code></td><td>Per-Sender Queues</td><td>Millions of small lines, most of them empty</td></tr>
    <tr><td><code>SE-04</code></td><td>Sender Rate Pacing</td><td>One per second exactly, with ten machines sending</td></tr>
    <tr><td><code>SE-05</code></td><td>One-Time Code Priority</td><td>4417 mustn't wait for a million coupons</td></tr>
    <tr><td><code>SE-06</code></td><td>Carrier Route Selection</td><td>Price, speed and delivery rate, per country</td></tr>
    <tr><td><code>SE-07</code></td><td>Validity Period</td><td>A code that is worthless after five minutes</td></tr>
    <!-- Message Truth -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Message Truth</h3></td>
    <td><code>MT-08</code></td><td>Message Lifecycle</td><td>States with their only allowed steps</td></tr>
    <tr><td><code>MT-09</code></td><td>Delivery Receipts Out of Order</td><td>"Delivered" that arrives before "sent"</td></tr>
    <tr><td><code>MT-10</code></td><td>Ambiguous Submit</td><td>The carrier's line dropped after your message</td></tr>
    <tr><td><code>MT-11</code></td><td>Status Callbacks to Customers</td><td>200,000 servers, some of them slow</td></tr>
    <!-- Money -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Money</h3></td>
    <td><code>MO-12</code></td><td>Prepaid Balance Check</td><td>Half a cent, checked 579 times per second, without a hot row</td></tr>
    <tr><td><code>MO-13</code></td><td>Charge & Refund per Message</td><td>What a failed message costs, and whom</td></tr>
    <!-- Architecture -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Architecture</h3></td>
    <td><code>AR-14</code></td><td>SMS Request Path</td><td>From POST to phone, with times</td></tr>
    <tr><td><code>AR-15</code></td><td>Message, Sender & Ledger Tables</td><td>Rows with real values and three calls</td></tr>
    <tr><td><code>AR-16</code></td><td>Communications API Diagram</td><td>Front, queues, connectors, receipts, billing</td></tr>
    <tr><td><code>AR-17</code></td><td>Voice Call Webhook Loop</td><td>A phone call that waits for a customer's web server</td></tr>
    <!-- Failures & Scale -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Failures & Scale</h3></td>
    <td><code>FS-18</code></td><td>Twilio Billing Incident, July 2013</td><td>A Redis restart, balances at zero, and cards charged again and again</td></tr>
    <tr><td><code>FS-19</code></td><td>Carrier Outage & Backlog</td><td>Six million waiting messages that nobody wants any more</td></tr>
    <tr><td><code>FS-20</code></td><td>Cost per Message</td><td>The carrier's price against your own machines</td></tr>
    <tr><td><code>FS-21</code></td><td>Five-Billion-Message Day</td><td>More carriers, regions, and queues in pieces</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-22</code></td><td>Formulas</td><td>Pacing, backlog and segment cost with worked numbers</td></tr>
    <tr><td><code>RF-23</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Segment**: 160 letters, or 70 with one emoji
- [L1] **Sender**: A number with its own speed limit
- [L2] **Queue**: A line per sender, not per customer
- [L3] **Carrier**: A connection, a price, a mood
- [L4] **Message**: Queued, sent, delivered, or nobody knows
- [L5] **Customer**: An invoice of half cents

## Reference API
50 M messages per day, 579/s on average, 200,000 customers, 400 carrier connections, 1 to 100 messages/s per sender

## Running example
The message "Your code is 4417", accepted in 60 ms, behind a campaign of one million, and confirmed by a carrier 9 s later
