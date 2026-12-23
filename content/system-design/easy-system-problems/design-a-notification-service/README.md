<!-- AD-07.91 | plan | M -->
# Design a Notification Service
`AD-07.91` [System Design](../../README.md) › System Design Practice Problems › Easy System Problems

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

What only this problem teaches is delivery through others, Apple, Google and carriers decide whether your message arrives. The page starts with one token of a phone that was sold last week and ends with a breaking news alert at 100,000 per second, and with the button that stops it.

**Needs**: [Message Queues](../../../distributed-systems/messaging-models/message-queues/README.md), [Fan-Out on Write vs on Read](../../core-trade-offs/fan-out-on-write-vs-on-read/README.md). **Leads to**: [SMS Routes & Delivery Receipts](../../../internet-platforms/telephony-text-messages/sms-routes-delivery-receipts/README.md), [Priority & Delayed Messages](../../../distributed-systems/messaging-models/priority-delayed-messages/README.md), [Idempotency](../../../apis-backend/correctness-patterns/idempotency/README.md), [Email (SMTP, IMAP, SPF, DKIM, DMARC)](../../../networking/other-protocols/email/README.md), [Design a Communications API (Twilio)](../../infrastructure-platform-problems/design-a-communications-api/README.md).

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
    <td><code>LE-01</code></td><td>Average & Broadcast Rates</td><td>The quiet day and the loud five minutes</td></tr>
    <tr><td><code>LE-02</code></td><td>Cost per Channel</td><td>Push, email and SMS for the same sentence</td></tr>
    <!-- Delivery -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Delivery</h3></td>
    <td><code>DE-03</code></td><td>Notification Request Path</td><td>Preferences, template, token, provider, phone</td></tr>
    <tr><td><code>DE-04</code></td><td>Provider Acknowledgment</td><td>Accepted isn't delivered, delivered isn't seen</td></tr>
    <tr><td><code>DE-05</code></td><td>Device Token Expiry</td><td>Cleaning up after sold phones and deleted apps</td></tr>
    <!-- Architecture -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Architecture</h3></td>
    <td><code>AR-06</code></td><td>Preference, Device & Attempt Tables</td><td>Preference, device, message and attempt with real values</td></tr>
    <tr><td><code>AR-07</code></td><td>Notification Service Diagram</td><td>One entrance, lanes per urgency, workers per provider</td></tr>
    <tr><td><code>AR-08</code></td><td>Priority Lanes</td><td>Why a login code mustn't wait behind a campaign</td></tr>
    <!-- Delivery Control -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Delivery Control</h3></td>
    <td><code>DC-09</code></td><td>Broadcast Fan-Out Pacing</td><td>Splitting an audience and pacing connections</td></tr>
    <tr><td><code>DC-10</code></td><td>Send Deduplication</td><td>A key per person and event, and what a crash leaves</td></tr>
    <tr><td><code>DC-11</code></td><td>Quiet Hours & Time Zones</td><td>Holding, dropping or merging until the morning</td></tr>
    <tr><td><code>DC-12</code></td><td>Notification Batching</td><td>Waiting to say more with less</td></tr>
    <tr><td><code>DC-13</code></td><td>Provider Failover</td><td>Another channel, or later, or never</td></tr>
    <!-- Failures & Scale -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Failures & Scale</h3></td>
    <td><code>FS-14</code></td><td>HBO Max Test Email, 2021</td><td>How HBO Max mailed its subscribers a test in 2021</td></tr>
    <tr><td><code>FS-15</code></td><td>Hawaii Missile Alert, 2018</td><td>A missile alert, one click, and 38 minutes without a stop button</td></tr>
    <tr><td><code>FS-16</code></td><td>Post-Push Traffic Spike</td><td>The load on your own service after the push</td></tr>
    <tr><td><code>FS-17</code></td><td>Topic Broadcasts & Own Channels</td><td>Topics at the provider, own connections, own senders</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-18</code></td><td>Formulas</td><td>Pacing, audience splits and cost with worked numbers</td></tr>
    <tr><td><code>RF-19</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Token**: An address that dies when the app is deleted
- [L1] **Message**: 4 KB at most, for one device
- [L2] **Person**: Three devices, two channels, one patience
- [L3] **Provider**: Accepts, delays, drops, and says little
- [L4] **Campaign**: 30 M in 5 minutes
- [L5] **Reputation**: A sender that people switched off

## Reference service
Praça, 100 M notifications per day, one alert to 30 M phones in 5 min, push, email and SMS

## Running example
"Goal!" to 30 million phones, and the one of Ana, who has three devices and quiet hours
