<!-- NW-11.30 | plan | S -->
# Gateway Redundancy (VRRP, HSRP)
`NW-11.30` [Networking](../../README.md) › Network Foundations › Network Hardware

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Hosts know exactly one gateway and never question it. The page shows how a second router takes over its address and its MAC, how long that takes to the millisecond, and what happens when both believe they own it.

**Needs**: [ARP](../../local-networks/arp/README.md), [Switches & VLANs](../../local-networks/switches-vlans/README.md). **Leads to**: [Load Balancer Health Checks](../../load-balancing/load-balancer-health-checks/README.md), [Failover & Promotion](../../../distributed-systems/replication-mechanics/failover-promotion/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Virtual Gateway -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Virtual Gateway</h3></td>
    <td><code>VG-01</code></td><td>Virtual MAC Address</td><td>Why hosts need no update, and what the switch must relearn</td></tr>
    <tr><td><code>VG-02</code></td><td>VRRP Advertisement Format</td><td>Version, group, priority and interval in 8 bytes plus addresses</td></tr>
    <tr><td><code>VG-03</code></td><td>Failover Time</td><td>Three missed messages plus skew, computed for both priorities</td></tr>
    <!-- Split Brain & Preemption -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Split Brain & Preemption</h3></td>
    <td><code>SB-04</code></td><td>Dual Masters</td><td>A filtered multicast, and an address that lives in two places</td></tr>
    <tr><td><code>SB-05</code></td><td>Preemption</td><td>Why the returned router may take over before it knows any routes</td></tr>
    <tr><td><code>SB-06</code></td><td>Uplink Tracking</td><td>A healthy gateway that leads nowhere</td></tr>
    <!-- Related Designs -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Related Designs</h3></td>
    <td><code>RE-07</code></td><td>keepalived</td><td>The same trick for servers, and why clouds don't let you</td></tr>
    <tr><td><code>RE-08</code></td><td>Anycast Gateway</td><td>Every leaf switch answers as the gateway, and nobody fails over</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-09</code></td><td>VRRP, HSRP, GLBP & CARP</td><td>Timers, addresses and licenses side by side</td></tr>
    <tr><td><code>RF-10</code></td><td>Sources</td><td>RFC 9568 and 2281, keepalived documentation</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Priority**: One byte that decides who speaks
- [L1] **Advertisement**: A multicast packet of IP protocol 112
- [L2] **Virtual MAC**: 00:00:5E:00:01:07, which no card was built with
- [L3] **Pair**: One master, one that waits
- [L4] **Subnet**: Hosts whose ARP cache never changes
- [L5] **Site**: A gateway, two switches and two power feeds that must fail apart

## Reference pair
R1 with priority 120, R2 with 100, virtual address 10.20.0.1, group 7, one advertisement per second

## Running example
R1 loses power at 14:00:00.300 during a download, and R2 takes over
