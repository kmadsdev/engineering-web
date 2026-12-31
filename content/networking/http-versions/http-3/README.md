<!-- NW-11.53 | plan | M -->
# HTTP/3
`NW-11.53` [Networking](../../README.md) › Network Protocols › HTTP Versions

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

HTTP/3 is mostly HTTP/2 with its lower half removed. The page reads a request on a QUIC stream, shows how a browser even learns that a server speaks it, and ends with measurements in which the slowest users win the most.

**Needs**: [QUIC](../../udp-quic/quic/README.md), [HTTP/2](../http-2/README.md). **Leads to**: [Request Timing (curl)](../../network-troubleshooting/request-timing/README.md), [Content Delivery Networks (CDNs)](../../proxies-cdns/content-delivery-networks/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- QUIC Mapping -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>QUIC Mapping</h3></td>
    <td><code>QM-01</code></td><td>Request Streams</td><td>HEADERS and DATA for /photos/42, byte by byte</td></tr>
    <tr><td><code>QM-02</code></td><td>Control & Unidirectional Streams</td><td>Which ones open first, and what closing one means</td></tr>
    <tr><td><code>QM-03</code></td><td>Features Moved to QUIC</td><td>Frames, states and windows that QUIC took over</td></tr>
    <!-- Header Compression -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Header Compression</h3></td>
    <td><code>HC-04</code></td><td>QPACK</td><td>Two extra streams so that a table update can arrive late</td></tr>
    <tr><td><code>HC-05</code></td><td>Blocked Streams</td><td>How many requests may wait for the table, and why 0 is a fair answer</td></tr>
    <!-- Protocol Discovery -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Protocol Discovery</h3></td>
    <td><code>PD-06</code></td><td>Alt-Svc</td><td>Learned on visit one, used on visit two, and kept for a day</td></tr>
    <tr><td><code>PD-07</code></td><td>HTTPS DNS Record</td><td>Knowing it before the first packet</td></tr>
    <tr><td><code>PD-08</code></td><td>Connection Racing</td><td>A head start in milliseconds, and memory of networks that failed</td></tr>
    <!-- Performance -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Performance</h3></td>
    <td><code>PE-09</code></td><td>Connection Setup Time</td><td>600, 400 and 200 ms to the first byte on the reference path</td></tr>
    <tr><td><code>PE-10</code></td><td>Median vs p99 Gains</td><td>What large operators measured, and why averages hide it</td></tr>
    <tr><td><code>PE-11</code></td><td>HTTP/3 Slowdowns</td><td>Fast clean links, CPU limits, and old kernels without offload</td></tr>
    <!-- Deployment -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Deployment</h3></td>
    <td><code>DE-12</code></td><td>UDP 443 Load Balancing</td><td>Firewalls, balancers and rate limits that assume TCP</td></tr>
    <tr><td><code>DE-13</code></td><td>0-RTT & Status 425</td><td>Which requests a server may accept early</td></tr>
    <tr><td><code>DE-14</code></td><td>WebTransport & MASQUE</td><td>Streams, datagrams and whole VPNs inside an HTTP/3 connection</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-15</code></td><td>HTTP/1.1, 2 & 3</td><td>Framing, order, compression, round trips and CPU side by side</td></tr>
    <tr><td><code>RF-16</code></td><td>Sources</td><td>RFC 9114, 9204, 7838, 8470, 9460 and published A/B measurements</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Frame**: A type and a length as varints, no stream number and no flags
- [L1] **Header block**: References to a table that travels on another stream
- [L2] **Stream**: One per request, plus a few that live forever
- [L3] **Discovery**: A header or a DNS record that says h3 is here
- [L4] **Browser**: Two protocols started, the faster one kept
- [L5] **Network**: Places where UDP port 443 is closed
- [L6] **Population**: A median that barely moves and a slowest 1 % that does

## Reference path
São Paulo to Frankfurt, 200 ms round trip, 0.1 % loss, page with 30 KB of HTML and 40 files, 1.2 MB in total

## Running example
The first visit over TCP, the second over HTTP/3, and the third with 0-RTT
