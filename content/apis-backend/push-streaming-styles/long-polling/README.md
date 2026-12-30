<!-- ENG-14.09 | plan | S -->
# Long Polling
`ENG-14.09` [Backend & APIs](../../README.md) › API Contracts › Push & Streaming Styles

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

The client asks for news and the server keeps the question until there is some, or until 30 s are over. The page goes from one parked request to queue services that still work this way because it crosses every firewall.

**Needs**: [GET (Retrieve data, safe, idempotent)](../../http-methods/get/README.md). **Leads to**: [Server-Sent Events (SSE)](../server-sent-events/README.md), [WebSockets](../websockets/README.md), [Push vs Pull](../../../system-design/core-trade-offs/push-vs-pull/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Mechanism -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Mechanism</h3></td>
    <td><code>ME-01</code></td><td>Parked Requests</td><td>What a waiting request holds in memory, with threads and with an event loop</td></tr>
    <tr><td><code>ME-02</code></td><td>Poll Gap & Cursors</td><td>Why an event is lost without a cursor and safe with one</td></tr>
    <tr><td><code>ME-03</code></td><td>Timeout Ordering</td><td>How to order the time limits of client, proxy and server</td></tr>
    <tr><td><code>ME-04</code></td><td>Empty Responses</td><td>Why 204 or an empty list after 30 s is a success</td></tr>
    <!-- Cost & Choice -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Cost & Choice</h3></td>
    <td><code>CC-05</code></td><td>Request Rate</td><td>10,000 clients at 1 s against 30 s, 10,000/s against 333/s</td></tr>
    <tr><td><code>CC-06</code></td><td>Thundering Herd</td><td>What happens when one event answers 10,000 requests at once</td></tr>
    <tr><td><code>CC-07</code></td><td>Queue Long Polling (SQS, Kafka)</td><td>What SQS and Kafka consumers wait for, and for how long</td></tr>
    <tr><td><code>CC-08</code></td><td>Long Polling vs SSE vs WebSocket</td><td>When the oldest of the three is still the right one</td></tr>
    <tr><td><code>CC-09</code></td><td>Failures</td><td>Proxies that cut at 60 s, retries that double the parked requests</td></tr>
    <!-- Reference -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-10</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Parked request**: A handler that waits without holding a thread
- [L1] **Cursor**: The number of the last event the client has seen
- [L2] **Gap**: The milliseconds in which nobody is listening
- [L3] **Time limit**: The shortest patience of client, proxy and server
- [L4] **Server**: 10,000 waiting requests and one event that wakes them all
- [L5] **Ecosystem**: Queues and chat bots that poll through any firewall

## Reference poll
GET /v1/orders/events?after=41&wait=30 with 10,000 waiting clients

## Running example
A shop waits for event 42, which happens in the 20 ms between two of its requests
