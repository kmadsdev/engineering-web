<!-- NW-11.16 | plan | S -->
# ICMP
`NW-11.16` [Networking](../../README.md) › Network Foundations › IP Addressing

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

ICMP is IP's error channel: 8 bytes and a piece of the packet that failed. The page reads those bytes, shows how a host finds the guilty socket from them, and ends with firewalls that block the messenger.

**Needs**: [IPv4 & IPv6](../ipv4-ipv6/README.md). **Leads to**: [Ping & Traceroute](../../network-troubleshooting/ping-traceroute/README.md), [MTU & Fragmentation](../../network-models/mtu-fragmentation/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Message Format -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Message Format</h3></td>
    <td><code>MF-01</code></td><td>ICMP Header</td><td>8 bytes, with a real time-exceeded message in hex</td></tr>
    <tr><td><code>MF-02</code></td><td>Quoted Packet Header</td><td>How 28 bytes lead back to one socket and one errno</td></tr>
    <tr><td><code>MF-03</code></td><td>Error Suppression Rules</td><td>The rules that stop ICMP from answering itself forever</td></tr>
    <!-- Core Messages -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Core Messages</h3></td>
    <td><code>CM-04</code></td><td>Destination Unreachable</td><td>Codes 0, 1, 3, 4 and 13, and what connect returns for each</td></tr>
    <tr><td><code>CM-05</code></td><td>Echo Request & Reply</td><td>Identifier and sequence number, and why a reply proves so little</td></tr>
    <tr><td><code>CM-06</code></td><td>ICMPv6</td><td>Neighbors, routers, addresses and packet size all depend on it</td></tr>
    <!-- Operations & Security -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Operations & Security</h3></td>
    <td><code>OS-07</code></td><td>ICMP Rate Limiting</td><td>Why hop 7 seems to lose 40 % while the path is healthy</td></tr>
    <tr><td><code>OS-08</code></td><td>ICMP Filtering</td><td>A filter list that keeps path MTU discovery alive</td></tr>
    <tr><td><code>OS-09</code></td><td>Redirects, Smurf & Ping of Death</td><td>How a helpful protocol became a weapon in the 1990s</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-10</code></td><td>Type & Code Table</td><td>ICMPv4 next to ICMPv6 for the messages you'll meet</td></tr>
    <tr><td><code>RF-11</code></td><td>Sources</td><td>RFC 792, 4443, 1812, 4890 and kernel ICMP limits</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Type & code**: Two bytes that say what went wrong
- [L1] **Quote**: The IP header and first 8 bytes of the dead packet
- [L2] **Socket**: Found through the ports inside the quote
- [L3] **Router**: A slow processor that limits how many errors it writes
- [L4] **Path**: Size limits and dead ends learned from strangers
- [L5] **Internet**: Error messages from billions of machines that nobody can verify

## Reference error
A 56-byte ICMP message from hop 7 that quotes the first 28 bytes of a UDP packet that expired

## Running example
One packet to a closed UDP port, and the message that comes back and wakes the right socket
