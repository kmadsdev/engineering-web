<!-- NW-11.71 | plan | M -->
# TLS Termination & Session Resumption
`NW-11.71` [Networking](../../README.md) › Traffic Delivery › High-Performance Servers

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A handshake costs one signature and one trip across the ocean, and most visitors were here before. The page places the end of TLS on the map, resumes a session on another server, and ends with the ticket key that unlocks a day of traffic.

**Needs**: [TLS & HTTPS](../../../security/cryptography-in-practice/tls-https/README.md), [Three-Way Handshake](../../tcp/three-way-handshake/README.md). **Leads to**: [Certificates & PKI](../../../security/cryptography-in-practice/certificates-pki/README.md), [Points of Presence](../../edge-networks/points-of-presence/README.md), [QUIC](../../udp-quic/quic/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Termination Point -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Termination Point</h3></td>
    <td><code>TP-01</code></td><td>Termination Placement</td><td>Edge, balancer, sidecar or process, and what's in clear after each</td></tr>
    <tr><td><code>TP-02</code></td><td>Edge Termination</td><td>600 ms or 215 ms to the first byte from São Paulo, computed</td></tr>
    <tr><td><code>TP-03</code></td><td>TLS Passthrough & SNI Routing</td><td>Routing by the name in the ClientHello without a key</td></tr>
    <tr><td><code>TP-04</code></td><td>Certificate Selection</td><td>Thousands of names on one address, picked in microseconds</td></tr>
    <!-- Session Resumption -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Session Resumption</h3></td>
    <td><code>SR-05</code></td><td>Session Tickets</td><td>Sealed state, its lifetime and the number that hides its age</td></tr>
    <tr><td><code>SR-06</code></td><td>Shared Ticket Keys</td><td>One ticket key for sixty machines, step by step</td></tr>
    <tr><td><code>SR-07</code></td><td>Ticket Key Rotation</td><td>Current, previous and next, and hit ratio while they change</td></tr>
    <tr><td><code>SR-08</code></td><td>Early Data at the Proxy</td><td>Which early requests a proxy may pass on, and how it marks them</td></tr>
    <!-- CPU Cost -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>CPU Cost</h3></td>
    <td><code>CC-09</code></td><td>Handshake Signatures</td><td>ECDSA and RSA per second, and cores for 20,000 handshakes</td></tr>
    <tr><td><code>CC-10</code></td><td>Bulk Encryption & Kernel TLS</td><td>Gigabits per core with AES instructions, and kernel TLS</td></tr>
    <tr><td><code>CC-11</code></td><td>TLS Record Sizing</td><td>Why the first bytes shouldn't wait for a 16 KB record</td></tr>
    <tr><td><code>CC-12</code></td><td>Full Handshake Storms</td><td>Every client returns at once and no ticket is valid</td></tr>
    <!-- Key Protection -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Key Protection</h3></td>
    <td><code>KP-13</code></td><td>Keyless TLS</td><td>A remote signer for edges that nobody fully trusts</td></tr>
    <tr><td><code>KP-14</code></td><td>Ticket Key Compromise</td><td>What it opens in TLS 1.2 and what in 1.3</td></tr>
    <tr><td><code>KP-15</code></td><td>Certificate Expiry</td><td>Renewal by machine, and alarms on what is really served</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-16</code></td><td>Handshake Types</td><td>Trips, signatures and secrecy for full, resumed and early data</td></tr>
    <tr><td><code>RF-17</code></td><td>Code Lab</td><td>openssl runs that show a ticket accepted by one server and refused by another</td></tr>
    <tr><td><code>RF-18</code></td><td>Sources</td><td>RFC 8446, 5077, kernel TLS documentation and Keyless SSL posts</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Record**: Up to 16 KB of data with 5 bytes in front and a tag behind
- [L1] **Signature**: One operation of the private key per full handshake
- [L2] **Ticket**: The session, sealed and stored by the client
- [L3] **Proxy**: The place where the plain request appears
- [L4] **Fleet**: Sixty machines that must open each other's tickets
- [L5] **Edge**: Keys in a hundred cities, or only in one
- [L6] **Law**: Who may decrypt, and where

## Reference path
São Paulo to Frankfurt, 200 ms round trip, edge in São Paulo at 5 ms, 60 proxies, 20,000 new connections per second

## Running example
Ana's first visit through proxy 3, and her second one an hour later through proxy 41
