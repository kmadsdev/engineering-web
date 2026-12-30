<!-- ENG-14.08 | plan | M -->
# Server-Sent Events (SSE)
`ENG-14.08` [Backend & APIs](../../README.md) › API Contracts › Push & Streaming Styles

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

SSE is plain text over an HTTP response that stays open, with a blank line as the end of each event. The page goes from the bytes "data" and two line feeds to a model that streams tokens to millions of screens through proxies that love to buffer.

**Needs**: [Range & Chunked Transfers](../../http-messages/range-chunked-transfers/README.md). **Leads to**: [WebSockets](../websockets/README.md), [Long Polling](../long-polling/README.md), [Realtime Database Subscriptions](../../hosted-backends/realtime-database-subscriptions/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Stream Format -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Stream Format</h3></td>
    <td><code>SF-01</code></td><td>Event Fields</td><td>How data, event, id and retry are parsed line by line</td></tr>
    <tr><td><code>SF-02</code></td><td>Multi-Line Data & Comments</td><td>How JSON with line feeds survives, and what a lone colon is for</td></tr>
    <tr><td><code>SF-03</code></td><td>Framing Overhead</td><td>Bytes of framing around a 4-byte word, 50 times a second</td></tr>
    <!-- Reconnection -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reconnection</h3></td>
    <td><code>RE-04</code></td><td>Last-Event-ID</td><td>What the browser remembers, and what the server must keep</td></tr>
    <tr><td><code>RE-05</code></td><td>Stream Termination</td><td>How to stop a client that reconnects by design</td></tr>
    <tr><td><code>RE-06</code></td><td>Snapshot & Stream</td><td>How to join state and updates without a gap or a double</td></tr>
    <!-- Transport -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Transport</h3></td>
    <td><code>TR-07</code></td><td>Proxy Buffering</td><td>Which layers hold back your first event, and how to stop each one</td></tr>
    <tr><td><code>TR-08</code></td><td>Per-Host Connection Limit</td><td>Why the seventh tab hangs on HTTP/1.1 and not on HTTP/2</td></tr>
    <tr><td><code>TR-09</code></td><td>EventSource vs fetch</td><td>Why AI clients that send POST parse the stream themselves</td></tr>
    <tr><td><code>TR-10</code></td><td>Keepalive Comments</td><td>How a comment every 15 s finds the clients that are gone</td></tr>
    <!-- Production -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Production</h3></td>
    <td><code>PR-11</code></td><td>Token Streams</td><td>How model APIs mark deltas, tool calls, errors and the end</td></tr>
    <tr><td><code>PR-12</code></td><td>Mid-Stream Errors</td><td>How to report a failure when the status is long gone</td></tr>
    <tr><td><code>PR-13</code></td><td>Failures</td><td>Streams cut at 60 s, work that went on for readers who had left, lost tails</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-14</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-15</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Line**: A field name, a colon and text, ended by a line feed
- [L1] **Event**: A few lines and one empty line
- [L2] **Response**: A body without a length that stays open for minutes
- [L3] **Reconnect**: A browser that comes back alone with the last id
- [L4] **Proxy**: A box that wants to collect bytes before it passes them on
- [L5] **Replay log**: The recent events a server keeps for returning clients
- [L6] **Product**: Text that appears word by word instead of after 20 seconds

## Reference stream
GET /v1/orders/events as text/event-stream, plus an assistant that sends 50 tokens/s

## Running example
A client reads event 41, loses the connection, and returns with Last-Event-ID 41
