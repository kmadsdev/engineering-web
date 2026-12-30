<!-- ENG-14.07 | plan | M -->
# WebSockets
`ENG-14.07` [Backend & APIs](../../README.md) › API Contracts › Push & Streaming Styles

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A WebSocket starts as a GET, then leaves HTTP behind and carries small frames both ways until one side closes it. The page goes from the mask that hides 5 bytes from old proxies to a fleet that must restart without losing its connections.

**Needs**: [HTTP/1.1](../../../networking/http-versions/http-1-1/README.md). **Leads to**: [Server-Sent Events (SSE)](../server-sent-events/README.md), [Event-Driven Servers (the C10k Problem)](../../../networking/high-performance-servers/event-driven-servers/README.md), [Realtime Database Subscriptions](../../hosted-backends/realtime-database-subscriptions/README.md), [Design a Chat App (WhatsApp)](../../../system-design/medium-system-problems/design-a-chat-app/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Wire Protocol -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Wire Protocol</h3></td>
    <td><code>WP-01</code></td><td>Upgrade Handshake</td><td>What Sec-WebSocket-Accept proves, and what it doesn't</td></tr>
    <tr><td><code>WP-02</code></td><td>Frame Layout</td><td>FIN, opcode, mask bit and the three sizes of the length field</td></tr>
    <tr><td><code>WP-03</code></td><td>Payload Masking</td><td>Which attack on old proxies costs every client 4 bytes per frame</td></tr>
    <tr><td><code>WP-04</code></td><td>Close & Ping Frames</td><td>How two close frames end it, and how a dead peer is found without one</td></tr>
    <tr><td><code>WP-05</code></td><td>Per-Message Compression</td><td>Why permessage-deflate can cost more RAM than it saves bandwidth</td></tr>
    <!-- Connection Handling -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Connection Handling</h3></td>
    <td><code>CH-06</code></td><td>Memory per Idle Socket</td><td>Kernel buffers, TLS state and your own object for 50,000 users</td></tr>
    <tr><td><code>CH-07</code></td><td>Slow Consumers</td><td>What to do when one phone can't take the messages as fast as they come</td></tr>
    <tr><td><code>CH-08</code></td><td>Heartbeats</td><td>What 1,000,000 pings every 30 s cost, and which middle box demands them</td></tr>
    <tr><td><code>CH-09</code></td><td>Socket Authentication</td><td>How to authenticate when the browser API can't set a header</td></tr>
    <!-- Fleet -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Fleet</h3></td>
    <td><code>FL-10</code></td><td>Connection Registry & Pub/Sub</td><td>How an event reaches a socket held by 1 of 20 machines</td></tr>
    <tr><td><code>FL-11</code></td><td>Reconnection & Catch-Up</td><td>How a sequence number closes the gap of 40 s</td></tr>
    <tr><td><code>FL-12</code></td><td>Connection Draining</td><td>How to move 50,000 clients without a wave of handshakes</td></tr>
    <tr><td><code>FL-13</code></td><td>WebSocket vs SSE vs Long Polling</td><td>Measured by direction, bytes, proxies and code</td></tr>
    <tr><td><code>FL-14</code></td><td>Failures</td><td>Reconnect waves, idle timeouts at 60 s, messages that arrived twice</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-15</code></td><td>Code Lab</td><td>A handshake and a masked frame written by hand</td></tr>
    <tr><td><code>RF-16</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-17</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Mask byte**: One byte XORed with a 4-byte key, only from client to server
- [L1] **Frame**: 2 to 14 bytes of header in front of the payload
- [L2] **Handshake**: A GET that ends in 101 and proves the server understood
- [L3] **Connection**: One TCP stream with memory on both sides
- [L4] **Server**: 50,000 sockets, nearly all of them silent
- [L5] **Fleet**: A map from user to server, and a bus between servers
- [L6] **Deploy**: 50,000 clients that reconnect because one process stopped

## Reference socket
Orchard Live, 1,000,000 open sockets on 20 servers, a ping every 30 s and 1 message/s per 100 users

## Running example
A store dashboard sees ord_7Q2M9KX4 turn paid, loses Wi-Fi for 40 s and catches up
