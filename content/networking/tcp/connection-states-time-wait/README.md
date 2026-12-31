<!-- NW-11.39 | plan | M -->
# Connection States & TIME_WAIT
`NW-11.39` [Networking](../../README.md) › Transport › TCP

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Closing takes longer than opening, because each direction ends on its own. The page walks the eleven states with packets, explains the minute of waiting, and ends with proxies that ran out of ports at 470 connections per second.

**Needs**: [Three-Way Handshake](../three-way-handshake/README.md), [Sockets & Ports](../sockets-ports/README.md). **Leads to**: [Connection Tables (ss, netstat)](../../network-troubleshooting/connection-tables/README.md), [Worker Processes & Accept Queues](../../high-performance-servers/worker-processes-accept-queues/README.md), [Connection Pooling](../../../data-storage/query-performance/connection-pooling/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- State Machine -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>State Machine</h3></td>
    <td><code>SM-01</code></td><td>State Transition Diagram</td><td>Each arrow with its packet, call or timer</td></tr>
    <tr><td><code>SM-02</code></td><td>FIN Exchange</td><td>FIN and ACK for each direction, and when three are enough</td></tr>
    <tr><td><code>SM-03</code></td><td>Half-Closed Connections</td><td>shutdown without close, and the protocols that rely on it</td></tr>
    <tr><td><code>SM-04</code></td><td>Connection Reset (RST)</td><td>RST on purpose, by accident and by a middlebox, and the data it destroys</td></tr>
    <!-- TIME_WAIT -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>TIME_WAIT</h3></td>
    <td><code>TW-05</code></td><td>Purpose of TIME_WAIT</td><td>The lost last ACK and the duplicate from the previous life</td></tr>
    <tr><td><code>TW-06</code></td><td>Active vs Passive Close</td><td>Why the state sits on the client, the proxy or the server</td></tr>
    <tr><td><code>TW-07</code></td><td>Ephemeral Port Exhaustion</td><td>Ports divided by seconds, and four ways to raise the limit</td></tr>
    <tr><td><code>TW-08</code></td><td>TIME_WAIT Settings</td><td>tcp_tw_reuse, SO_LINGER and the removed tcp_tw_recycle</td></tr>
    <!-- Stuck States -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Stuck States</h3></td>
    <td><code>SS-09</code></td><td>CLOSE_WAIT</td><td>The peer said goodbye and your program never called close</td></tr>
    <tr><td><code>SS-10</code></td><td>FIN_WAIT_2 & Orphans</td><td>Waiting for a peer that will never answer</td></tr>
    <tr><td><code>SS-11</code></td><td>Dead Peers in ESTABLISHED</td><td>A dead peer without a packet, and keepalive after 2 hours</td></tr>
    <!-- Connection Shutdown at Scale -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Connection Shutdown at Scale</h3></td>
    <td><code>CS-12</code></td><td>Keep-Alive Races</td><td>A request sent into a connection that the server is closing</td></tr>
    <tr><td><code>CS-13</code></td><td>Open Connections at Shutdown</td><td>Which connections end by themselves and which need a push</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-14</code></td><td>State Table</td><td>State, what it waits for, its timer and what a pile of it means</td></tr>
    <tr><td><code>RF-15</code></td><td>Sources</td><td>RFC 9293, 1337, 6191, 7323, kernel source and an engineer's essay on tcp_tw_recycle</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Flag**: FIN, one bit that uses up a sequence number
- [L1] **State**: One of 11, changed only by a packet, a call or a timer
- [L2] **Four-tuple**: A name that can't be reused while a ghost may be alive
- [L3] **Kernel table**: A small record for each closed connection
- [L4] **Port range**: 28,232 names per destination
- [L5] **Proxy fleet**: Errors that begin at a rate and not at a load

## Reference proxy
One proxy to one backend 10.20.4.8:8080, ports 32768 to 60999, TIME_WAIT of 60 s

## Running example
A proxy that opens and closes 600 connections per second to that one backend
