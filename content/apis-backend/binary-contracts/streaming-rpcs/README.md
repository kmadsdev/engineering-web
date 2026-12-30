<!-- ENG-14.44 | plan | M -->
# Streaming RPCs
`ENG-14.44` [Backend & APIs](../../README.md) › API Contracts › Binary Contracts

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A streaming call keeps one HTTP/2 stream open and sends messages through it, which moves flow control, errors and restarts into your code. The page goes from a 65,535-byte window to streams that must live longer than the servers that hold them.

**Needs**: [gRPC](../../request-response-styles/grpc/README.md), [HTTP/2](../../../networking/http-versions/http-2/README.md). **Leads to**: [Backpressure](../../../reliability-performance/resilience-patterns/backpressure/README.md), [Graceful Shutdown](../../../reliability-performance/resilience-patterns/graceful-shutdown/README.md), [Realtime Database Subscriptions](../../hosted-backends/realtime-database-subscriptions/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Call Types -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Call Types</h3></td>
    <td><code>CT-01</code></td><td>Unary, Client, Server & Bidirectional</td><td>Which of the four an upload, a watch and a chat need</td></tr>
    <tr><td><code>CT-02</code></td><td>Half-Close</td><td>How a client says that was all and still waits</td></tr>
    <tr><td><code>CT-03</code></td><td>Terminal Status</td><td>What a reader knows about message 500 when the stream fails at 501</td></tr>
    <!-- Data Transfer -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Data Transfer</h3></td>
    <td><code>DT-04</code></td><td>Flow Control Windows</td><td>How a slow reader stops a fast writer through three layers</td></tr>
    <tr><td><code>DT-05</code></td><td>Bandwidth-Delay Product</td><td>Why 65,535 bytes and 80 ms allow about 819 kB/s</td></tr>
    <tr><td><code>DT-06</code></td><td>Hidden Send Buffers</td><td>Where messages wait after send has returned</td></tr>
    <tr><td><code>DT-07</code></td><td>Message Ordering</td><td>What is guaranteed inside a stream, and nothing between two</td></tr>
    <!-- Long-Lived Streams -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Long-Lived Streams</h3></td>
    <td><code>LL-08</code></td><td>Deployment Draining</td><td>How a server asks 10,000 watchers to leave without breaking them</td></tr>
    <tr><td><code>LL-09</code></td><td>Resume Tokens</td><td>How a token turns a broken stream into a short pause</td></tr>
    <tr><td><code>LL-10</code></td><td>Dead Peer Detection</td><td>How long a stream looks healthy after the cable is out</td></tr>
    <tr><td><code>LL-11</code></td><td>Stream Rebalancing</td><td>Why the newest server has the fewest streams</td></tr>
    <tr><td><code>LL-12</code></td><td>Stream Deadlines</td><td>Which time limit still makes sense</td></tr>
    <!-- Trade-offs -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Trade-offs</h3></td>
    <td><code>TO-13</code></td><td>Streams vs Unary Calls</td><td>When 200 unary calls a second are simpler and good enough</td></tr>
    <tr><td><code>TO-14</code></td><td>Failures</td><td>Memory filled by one slow reader, watchers that all returned at once</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-15</code></td><td>Code Lab</td><td>A fast writer and a slow reader, with bytes in flight</td></tr>
    <tr><td><code>RF-16</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-17</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Window**: 65,535 bytes of permission to send
- [L1] **Message**: A 5-byte prefix and 80 bytes of order
- [L2] **Half-close**: One side is finished while the other goes on
- [L3] **Stream**: A call with one status at its very end
- [L4] **Connection**: One TCP link shared by many streams
- [L5] **Server**: An instance that wants to stop today
- [L6] **Subscription**: A promise that outlives every connection

## Reference stream
WatchOrders at 200 messages/s, over a connection with 80 ms round trips

## Running example
A warehouse follows its orders through a slow minute, a deploy and a lost connection
