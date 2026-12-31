<!-- NW-11.45 | plan | S -->
# Connection Migration
`NW-11.45` [Networking](../../README.md) › Transport › UDP & QUIC

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

TCP calls a connection by its addresses, so a new address is a new connection. The page follows one QUIC connection through the front door of a house, from the last Wi-Fi packet to the first cellular one, and ends at balancers that must recognize it.

**Needs**: [QUIC](../quic/README.md). **Leads to**: [Layer 4 vs Layer 7 Balancing](../../load-balancing/layer-4-vs-layer-7-balancing/README.md), [Cell Handover](../../cellular-networks/cell-handover/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Migration Procedure -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Migration Procedure</h3></td>
    <td><code>MP-01</code></td><td>Connection Survival</td><td>The upload on a time axis, over TCP and over QUIC</td></tr>
    <tr><td><code>MP-02</code></td><td>Path Validation</td><td>Proving the new address before trusting it with bandwidth</td></tr>
    <tr><td><code>MP-03</code></td><td>Path State Reset</td><td>Why the window and the round-trip estimate are thrown away</td></tr>
    <!-- Identifiers -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Identifiers</h3></td>
    <td><code>ID-04</code></td><td>Connection ID Rotation</td><td>How an observer is kept from linking home and street</td></tr>
    <tr><td><code>ID-05</code></td><td>NAT Rebinding</td><td>A migration that the client itself doesn't notice</td></tr>
    <!-- Server Support -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Server Support</h3></td>
    <td><code>SS-06</code></td><td>Server Affinity After Migration</td><td>Server numbers hidden in the ID, and packets forwarded between hosts</td></tr>
    <tr><td><code>SS-07</code></td><td>Deployment Obstacles</td><td>Balancers, anycast and the gain that few measured</td></tr>
    <tr><td><code>SS-08</code></td><td>Multipath Transport (MPTCP, Multipath QUIC)</td><td>Multipath TCP in phones today, and multipath QUIC</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-09</code></td><td>Migration Protocol Comparison</td><td>QUIC, MPTCP, WireGuard and Mosh with what identifies the peer</td></tr>
    <tr><td><code>RF-10</code></td><td>Sources</td><td>RFC 9000 section 9, RFC 8684, the QUIC-LB draft and field studies</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Connection ID**: Up to 20 bytes that mean the same peer on any address
- [L1] **Challenge**: 8 random bytes that must come back
- [L2] **Path**: Two addresses with their own delay and window
- [L3] **Phone**: Two radios, of which one is fading
- [L4] **Balancer**: Has to find the old server behind a new address
- [L5] **Fleet**: Servers, NATs and a protocol that hides its own identifiers

## Reference walk
A phone moves from 192.0.2.10 on Wi-Fi to 198.51.100.200 on 5G, server in Frankfurt, 200 ms round trip

## Running example
An upload of a 20 MB video that is 60 % done when the front door closes
