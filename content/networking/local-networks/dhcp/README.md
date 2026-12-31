<!-- NW-11.10 | plan | S -->
# DHCP
`NW-11.10` [Networking](../../README.md) › Network Foundations › Local Networks

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A computer that has no address sends a packet from 0.0.0.0 to everyone and hopes. The page reads those four packets, follows the lease over days, and ends with a conference Wi-Fi that ran out of addresses.

**Needs**: [ARP](../arp/README.md), [Subnetting & CIDR](../../ip-addressing/subnetting-cidr/README.md). **Leads to**: [Wi-Fi](../wi-fi/README.md), [Gateway Redundancy (VRRP, HSRP)](../../network-hardware/gateway-redundancy/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Message Exchange -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Message Exchange</h3></td>
    <td><code>ME-01</code></td><td>Broadcast Bootstrap</td><td>0.0.0.0 to 255.255.255.255, ports 68 and 67, and why the reply may be broadcast</td></tr>
    <tr><td><code>ME-02</code></td><td>Discover, Offer, Request, Ack</td><td>Transaction ID, your-address field and option 53 in each packet</td></tr>
    <tr><td><code>ME-03</code></td><td>Relay Agents & Option 82</td><td>How one server knows which of 300 subnets is asking</td></tr>
    <!-- Lease Management -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Lease Management</h3></td>
    <td><code>LM-04</code></td><td>Lease Renewal Timers</td><td>T1, T2 and expiry on a clock, and what a dead server means at each</td></tr>
    <tr><td><code>LM-05</code></td><td>Address Pool Sizing</td><td>Lease time against arrivals per hour, and why a conference needs 30 minutes</td></tr>
    <tr><td><code>LM-06</code></td><td>DHCP Failover</td><td>Failover without handing out an address twice</td></tr>
    <!-- Security & IPv6 -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Security & IPv6</h3></td>
    <td><code>SI-07</code></td><td>Rogue Servers & TunnelVision</td><td>How option 121 pulled VPN traffic out of the tunnel in 2024</td></tr>
    <tr><td><code>SI-08</code></td><td>SLAAC vs DHCPv6</td><td>Two ways to an IPv6 address, and why Android refuses one of them</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-09</code></td><td>Option Table</td><td>Mask, router, DNS, lease, domain and boot options with their numbers</td></tr>
    <tr><td><code>RF-10</code></td><td>Sources</td><td>RFC 2131, 2132, 3046, 8415 and CVE-2024-3661</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Option**: One byte of type, one of length, and the value, after a magic cookie
- [L1] **Message**: A 1985 BOOTP packet with fixed fields and options behind them
- [L2] **Exchange**: Discover, offer, request, acknowledge in four packets
- [L3] **Lease**: A loan with timers at 50 % and 87.5 %
- [L4] **Relay**: A router that carries the shout to another subnet
- [L5] **Site**: One server that thousands of machines need at 09:00

## Reference scope
10.20.0.0/24 with 200 leasable addresses, 8-hour lease, a relay on the router, one server

## Running example
A laptop that opens its lid at 09:00, renews at 13:00 and disappears at 17:00
