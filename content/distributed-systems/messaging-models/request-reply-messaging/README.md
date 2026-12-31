<!-- AD-08.80 | plan | S -->
# Request-Reply Messaging
`AD-08.80` [Distributed Systems](../../README.md) › Messaging › Messaging Models

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A request goes into a queue with two extra fields: where to send the answer and which question it belongs to. Everything a call did for free must now be rebuilt from those two. The page follows one price request, loses its caller, and says when an ordinary call would have been better.

**Needs**: [Message Queues](../message-queues/README.md), [Correlation IDs](../../../reliability-performance/monitoring-practice/correlation-ids/README.md). **Leads to**: [Synchronous vs Asynchronous Communication](../../../system-design/core-trade-offs/synchronous-vs-asynchronous-communication/README.md), [NATS](../../brokers/nats/README.md), [Timeouts & Deadlines](../../../reliability-performance/resilience-patterns/timeouts-deadlines/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Message Correlation -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Message Correlation</h3></td>
    <td><code>MC-01</code></td><td>Reply-To & Correlation ID</td><td>The two headers, and the map that waits for them</td></tr>
    <tr><td><code>MC-02</code></td><td>Latency vs Direct Calls</td><td>The exchange with times, against 1 direct call</td></tr>
    <tr><td><code>MC-03</code></td><td>Reply Queue Topologies</td><td>Per request, per process or shared, and who reads whose answer</td></tr>
    <!-- Failure Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Failure Cases</h3></td>
    <td><code>FC-04</code></td><td>Orphaned Replies</td><td>What happens to an answer without a reader</td></tr>
    <tr><td><code>FC-05</code></td><td>Request Expiry</td><td>Sending the deadline so that workers can skip it</td></tr>
    <tr><td><code>FC-06</code></td><td>Self-Deadlock</td><td>The deadlock of a consumer that asks its own queue</td></tr>
    <!-- Usage -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Usage</h3></td>
    <td><code>US-07</code></td><td>Long-Running Requests</td><td>Jobs where a queue in the middle earns its hops</td></tr>
    <tr><td><code>US-08</code></td><td>Direct Reply-To & NATS Inboxes</td><td>Direct reply-to in RabbitMQ and inboxes in NATS</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-09</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-10</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Field**: Reply address and correlation ID
- [L1] **Pair**: Two messages that belong together
- [L2] **Caller**: A map of open questions
- [L3] **Broker**: Two extra hops in each direction
- [L4] **Service**: Work that takes minutes instead of milliseconds

## Reference exchange
price request with 16-byte correlation ID, 3 callers, 5 workers, 20 ms of work, deadline 2 s

## Running example
Caller A asks for a freight price, restarts, and the answer arrives for a process that is gone
