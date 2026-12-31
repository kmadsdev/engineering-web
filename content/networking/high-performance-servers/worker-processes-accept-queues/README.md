<!-- NW-11.72 | plan | M -->
# Worker Processes & Accept Queues
`NW-11.72` [Networking](../../README.md) › Traffic Delivery › High-Performance Servers

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

The kernel completes handshakes without asking the program and puts them in a short line. The page watches that line overflow for 200 ms, compares three ways to share it between workers, and ends with one busy worker beside seven idle ones.

**Needs**: [Three-Way Handshake](../../tcp/three-way-handshake/README.md), [Event-Driven Servers (the C10k Problem)](../event-driven-servers/README.md). **Leads to**: [Connection Tables (ss, netstat)](../../network-troubleshooting/connection-tables/README.md), [Queueing & Utilization](../../../reliability-performance/performance-laws/queueing-utilization/README.md), [Nginx](../../../systems/nginx/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Kernel Queues -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Kernel Queues</h3></td>
    <td><code>KQ-01</code></td><td>SYN & Accept Queues</td><td>Which packet moves a connection from one queue to the next</td></tr>
    <tr><td><code>KQ-02</code></td><td>Backlog Size</td><td>The smaller of backlog and somaxconn, and what each program asks for</td></tr>
    <tr><td><code>KQ-03</code></td><td>Accept Queue Overflow</td><td>4000 arrivals against 511 places, computed</td></tr>
    <tr><td><code>KQ-04</code></td><td>Client-Side Symptoms</td><td>Connected, sending and unanswered, then a retry after a second</td></tr>
    <tr><td><code>KQ-05</code></td><td>Overflow Detection</td><td>Recv-Q of a listener, ListenOverflows, and the alarm to build on them</td></tr>
    <!-- Connection Distribution -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Connection Distribution</h3></td>
    <td><code>CD-06</code></td><td>Pre-Fork Workers</td><td>How a listening socket is inherited by eight processes</td></tr>
    <tr><td><code>CD-07</code></td><td>Accept Thundering Herd</td><td>Eight wake-ups for one connection, and what EPOLLEXCLUSIVE changed</td></tr>
    <tr><td><code>CD-08</code></td><td>LIFO Wake-Up Imbalance</td><td>Why one worker gets most connections although all are free</td></tr>
    <tr><td><code>CD-09</code></td><td>SO_REUSEPORT</td><td>REUSEPORT by hash, and connections stuck behind a slow one</td></tr>
    <tr><td><code>CD-10</code></td><td>eBPF Socket Selection</td><td>Steering a SYN to the worker with the shortest line</td></tr>
    <!-- Worker Management -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Worker Management</h3></td>
    <td><code>WM-11</code></td><td>Connection Loss on Reload</td><td>A closed listener with 12 entries still waiting</td></tr>
    <tr><td><code>WM-12</code></td><td>Worker Count</td><td>Cores, blocking calls, memory and hyperthreads</td></tr>
    <tr><td><code>WM-13</code></td><td>Accept Batching</td><td>Taking one or taking all in each turn</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-14</code></td><td>Settings</td><td>backlog, somaxconn, tcp_max_syn_backlog and defaults of six servers</td></tr>
    <tr><td><code>RF-15</code></td><td>Code Lab</td><td>A server that sleeps, and the counters that prove the drops</td></tr>
    <tr><td><code>RF-16</code></td><td>Sources</td><td>The listen manual, kernel inet_connection_sock source, Cloudflare and LWN articles</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Backlog**: An integer that a program passes to listen
- [L1] **Request socket**: Half a connection in the first queue
- [L2] **Accept queue**: Whole connections that nobody has picked up
- [L3] **Worker**: A process that takes one, or as many as it can
- [L4] **Listener group**: Several queues behind one port
- [L5] **Host**: Drops that no application log shows
- [L6] **Deploy**: A queue whose owner disappears

## Reference server
8 workers on 8 cores, port 443, backlog 511, 20,000 new connections per second, one pause of 200 ms

## Running example
4000 clients that connect during the 200 ms in which all workers are busy
