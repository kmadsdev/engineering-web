<!-- NW-11.46 | plan | M -->
# NAT Traversal (STUN, TURN, ICE)
`NW-11.46` [Networking](../../README.md) › Transport › UDP & QUIC

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Each router only lets in what looks like an answer, so both sides must ask first at the same moment. The page reads a 20-byte STUN message, punches a hole, and ends with the relays that carry the calls for which no trick works.

**Needs**: [Private Addresses & NAT](../../ip-addressing/private-addresses-nat/README.md), [UDP](../udp/README.md). **Leads to**: [WebRTC](../../other-protocols/webrtc/README.md), [VPNs (IPsec, WireGuard)](../../other-protocols/vpns/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Address Discovery (STUN) -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Address Discovery (STUN)</h3></td>
    <td><code>AR-01</code></td><td>STUN Binding Request</td><td>20 bytes with the magic cookie 0x2112A442, and the address that returns</td></tr>
    <tr><td><code>AR-02</code></td><td>XOR-MAPPED-ADDRESS</td><td>The routers that rewrote addresses inside payloads</td></tr>
    <tr><td><code>AR-03</code></td><td>NAT Behavior Discovery</td><td>Two servers, two ports, and the mapping they reveal</td></tr>
    <!-- Hole Punching -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Hole Punching</h3></td>
    <td><code>HO-04</code></td><td>UDP Hole Punching</td><td>Packets of Ana and Ben on one time axis, with the state of both NATs</td></tr>
    <tr><td><code>HO-05</code></td><td>Symmetric NAT</td><td>Why the learned port is useless, and port guessing with the birthday paradox</td></tr>
    <tr><td><code>HO-06</code></td><td>TCP Hole Punching</td><td>Simultaneous open, and why it works less often</td></tr>
    <!-- Interactive Connectivity Establishment (ICE) -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Interactive Connectivity Establishment (ICE)</h3></td>
    <td><code>IC-07</code></td><td>Candidate Gathering & Priorities</td><td>Host, reflexive, relay and the 32-bit formula that ranks them</td></tr>
    <tr><td><code>IC-08</code></td><td>Connectivity Checks</td><td>Frozen, waiting, in progress, and a pair that wins after 300 ms</td></tr>
    <tr><td><code>IC-09</code></td><td>Trickle ICE</td><td>Starting the call before all candidates are known</td></tr>
    <!-- Relaying (TURN) -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Relaying (TURN)</h3></td>
    <td><code>RT-10</code></td><td>TURN Allocations</td><td>Permissions, channels and 4 bytes of overhead per packet</td></tr>
    <tr><td><code>RT-11</code></td><td>Relay Cost</td><td>Gbit/s and bill for a million calls, computed</td></tr>
    <tr><td><code>RT-12</code></td><td>Open TURN Relays</td><td>How a careless TURN server gives strangers a door into your network</td></tr>
    <!-- Other Uses -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Other Uses</h3></td>
    <td><code>OU-13</code></td><td>Mesh VPNs & Games</td><td>The same trick with a coordination server in the middle</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-14</code></td><td>NAT Compatibility Matrix</td><td>Which pairs connect directly, in a 4 by 4 table</td></tr>
    <tr><td><code>RF-15</code></td><td>Sources</td><td>RFC 8489, 8656, 8445, 5128 and measurements of success rates</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Mapped address**: The outside address and port, sent back masked by XOR
- [L1] **NAT entry**: A hole that closes after about 30 s of silence
- [L2] **Candidate**: One address at which a peer might be reachable
- [L3] **Pair**: One of mine and one of yours, tested by a request
- [L4] **Relay**: A server that both can reach and that costs bandwidth
- [L5] **Service**: Millions of calls, of which 10 to 20 % need the relay

## Reference pair
Ana 10.0.0.5 behind 192.0.2.1 and Ben 192.168.1.7 behind 203.0.113.9, both UDP, one STUN and one TURN server

## Running example
Ana calls Ben, first with two friendly routers and then with one symmetric NAT
