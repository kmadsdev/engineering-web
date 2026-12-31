<!-- AD-08.86 | plan | M -->
# Acknowledgments & Visibility Timeouts
`AD-08.86` [Distributed Systems](../../README.md) › Messaging › Delivery Guarantees

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

The worker took the message 30 s ago and said nothing. The broker must decide whether it's working or dead, and it gives the message to a second worker while the first is still busy. The page sets that timer from real durations, extends it, and compares brokers that count time with brokers that watch a connection.

**Needs**: [Message Queues](../../messaging-models/message-queues/README.md), [Leases](../../coordination-services/leases/README.md). **Leads to**: [Dead-Letter Queues](../dead-letter-queues/README.md), [At-Least-Once Delivery](../at-least-once-delivery/README.md), [Amazon SQS & SNS](../../brokers/amazon-sqs-sns/README.md), [Process Pauses](../../failure-models/process-pauses/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Acknowledgment -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Acknowledgment</h3></td>
    <td><code>AC-01</code></td><td>Delivered vs Processed</td><td>What a broker may assume between delivery and acknowledgment</td></tr>
    <tr><td><code>AC-02</code></td><td>Timeout-Based vs Connection-Based Detection</td><td>How SQS and RabbitMQ each notice a dead worker</td></tr>
    <tr><td><code>AC-03</code></td><td>Ack, Nack & Requeue</td><td>Ack, reject and requeue, and the message that spins 1,000 times per second</td></tr>
    <tr><td><code>AC-04</code></td><td>Cumulative Acknowledgments</td><td>Cumulative acknowledgments and the gap they can't express</td></tr>
    <!-- Visibility Timeout -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Visibility Timeout</h3></td>
    <td><code>VT-05</code></td><td>Timeout Expiry</td><td>Two workers and one receipt, second by second</td></tr>
    <tr><td><code>VT-06</code></td><td>Timeout Selection</td><td>Duplicates against recovery time, from a list of real durations</td></tr>
    <tr><td><code>VT-07</code></td><td>Timeout Extension</td><td>The heartbeat, and the day it kept a stuck job alive</td></tr>
    <tr><td><code>VT-08</code></td><td>Batch Expiry</td><td>Why the last message of a batch expires first</td></tr>
    <tr><td><code>VT-09</code></td><td>Stale Receipt Handles</td><td>What happens when the first worker finally confirms</td></tr>
    <!-- Limits -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Limits</h3></td>
    <td><code>LI-10</code></td><td>In-Flight Limit</td><td>How 120,000 open messages stop a queue</td></tr>
    <tr><td><code>LI-11</code></td><td>Long-Running Jobs</td><td>Splitting, checkpoints or another tool</td></tr>
    <tr><td><code>LI-12</code></td><td>Acknowledgment Timing</td><td>After the work, after the commit, or never before both</td></tr>
    <!-- Production -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Production</h3></td>
    <td><code>PR-13</code></td><td>SQS, Pub/Sub, RabbitMQ, JetStream & Kafka</td><td>Default, limit and extension for each</td></tr>
    <tr><td><code>PR-14</code></td><td>Timeout Below p99</td><td>A queue that did each job three times under load</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-15</code></td><td>Code Lab</td><td>A queue with a timer, slow workers and a count of repeats</td></tr>
    <tr><td><code>RF-16</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-17</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Handle**: A receipt that belongs to one delivery
- [L1] **Timer**: 30 s in which nobody else sees the message
- [L2] **Worker**: Finished, failed, slow or dead
- [L3] **Batch**: Ten messages with one common start time
- [L4] **Queue**: A limit on messages in flight
- [L5] **Service**: Duplicates and delays from one wrong number

## Reference worker
receipt job with 200 ms p50, 4 s p99 and 90 s worst, visibility timeout 30 s, 10 messages per request

## Running example
The receipt for order 7001 takes 41 s and is rendered by two workers
