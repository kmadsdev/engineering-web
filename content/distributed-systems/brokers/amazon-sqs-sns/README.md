<!-- AD-08.92 | plan | M -->
# Amazon SQS & SNS
`AD-08.92` [Distributed Systems](../../README.md) › Messaging › Brokers

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

An HTTPS request stores a message on several machines in several zones, and another request finds it on some of them. That explains the empty answers, the duplicates and the missing order. The page follows one receipt job through SNS, SQS and Lambda, with request counts and the bill.

**Needs**: [Message Queues](../../messaging-models/message-queues/README.md), [Publish/Subscribe](../../messaging-models/publish-subscribe/README.md). **Leads to**: [Acknowledgments & Visibility Timeouts](../../delivery-guarantees/acknowledgments-visibility-timeouts/README.md), [Dead-Letter Queues](../../delivery-guarantees/dead-letter-queues/README.md), [Serverless](../../../system-design/distributed-styles/serverless/README.md), [Design a Notification Service](../../../system-design/easy-system-problems/design-a-notification-service/README.md), [Google Cloud Pub/Sub](../google-cloud-pub-sub/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Message Handling -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Message Handling</h3></td>
    <td><code>MH-01</code></td><td>Send, Receive & Delete Calls</td><td>The three calls with their real fields</td></tr>
    <tr><td><code>MH-02</code></td><td>Short Polling</td><td>Why a short poll misses messages that exist</td></tr>
    <tr><td><code>MH-03</code></td><td>Long Polling</td><td>Requests per month with and without 20 s of waiting, computed</td></tr>
    <tr><td><code>MH-04</code></td><td>Duplicate Delivery</td><td>How a deleted message returns from a machine that was away</td></tr>
    <!-- FIFO Queues -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>FIFO Queues</h3></td>
    <td><code>FQ-05</code></td><td>Message Groups</td><td>Order inside one group, and parallel work across groups</td></tr>
    <tr><td><code>FQ-06</code></td><td>Deduplication Window</td><td>What deduplication covers and what it doesn't</td></tr>
    <tr><td><code>FQ-07</code></td><td>FIFO Throughput</td><td>Messages per second per group and per queue</td></tr>
    <!-- SNS Fan-Out -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>SNS Fan-Out</h3></td>
    <td><code>SF-08</code></td><td>Topic-to-Queue Fan-Out</td><td>Why a queue stands between a topic and each service</td></tr>
    <tr><td><code>SF-09</code></td><td>Subscription Filters</td><td>Rules that keep unwanted messages from being paid for</td></tr>
    <tr><td><code>SF-10</code></td><td>HTTP Subscriptions</td><td>Retries, limits and lost notifications</td></tr>
    <!-- Lambda Integration -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Lambda Integration</h3></td>
    <td><code>LI-11</code></td><td>Event Source Mapping</td><td>Batches, concurrency and scaling per minute</td></tr>
    <tr><td><code>LI-12</code></td><td>Partial Batch Responses</td><td>Partial batch answers, and the timeout rule of six times</td></tr>
    <!-- Limits & Cost -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Limits & Cost</h3></td>
    <td><code>LC-13</code></td><td>Service Quotas</td><td>Size, delay, retention, in flight and per second</td></tr>
    <tr><td><code>LC-14</code></td><td>Monthly Cost</td><td>Requests and cost for 30 million orders</td></tr>
    <tr><td><code>LC-15</code></td><td>SQS, Kinesis, EventBridge & Kafka</td><td>Order, replay, rules and price compared</td></tr>
    <tr><td><code>LC-16</code></td><td>Encryption & Policy Misconfiguration</td><td>Messages that arrive nowhere, and other silent refusals</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-17</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-18</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Request**: One signed HTTPS call with up to 10 messages
- [L1] **Host sample**: A few of the machines that hold the queue
- [L2] **Queue**: No order, no size limit, rare duplicates
- [L3] **Topic**: One publish, many queues
- [L4] **Function**: A poller that starts code for each batch
- [L5] **Account**: Quotas, keys and a monthly bill

## Reference setup
1 SNS topic, 3 SQS queues, 1 M orders a day, 2 KB messages, long polling of 20 s, visibility timeout 30 s

## Running example
OrderPaid for order 7001 fans out to billing, email and search
