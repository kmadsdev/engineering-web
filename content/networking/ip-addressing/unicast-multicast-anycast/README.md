<!-- NW-11.15 | plan | M -->
# Unicast, Multicast & Anycast
`NW-11.15` [Networking](../../README.md) › Network Foundations › IP Addressing

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

The same 32 bits can name one card, everyone who asked, or whichever copy routing finds first. The page starts at how a NIC filters a group address and ends with one DNS address served from hundreds of cities.

**Needs**: [IPv4 & IPv6](../ipv4-ipv6/README.md), [Routing Tables](../../routing/routing-tables/README.md). **Leads to**: [Global Load Balancing (GeoDNS, Anycast)](../../load-balancing/global-load-balancing/README.md), [Points of Presence](../../edge-networks/points-of-presence/README.md), [DNS Resolution](../../dns/dns-resolution/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Addressing Modes -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Addressing Modes</h3></td>
    <td><code>AM-01</code></td><td>Delivery Cost by Mode</td><td>Bytes on the first link and on the last for each kind of address</td></tr>
    <tr><td><code>AM-02</code></td><td>Multicast MAC Mapping</td><td>Why 32 groups share one MAC, and who sorts them out</td></tr>
    <tr><td><code>AM-03</code></td><td>Group Membership (IGMP, MLD)</td><td>IGMP reports, queriers, and the switch that listens in</td></tr>
    <!-- Multicast Routing -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Multicast Routing</h3></td>
    <td><code>MR-04</code></td><td>Reverse Path Forwarding</td><td>How routers copy packets without making loops</td></tr>
    <tr><td><code>MR-05</code></td><td>Interdomain Multicast</td><td>Why the internet has none, from state and billing to abuse, and what CDNs do</td></tr>
    <tr><td><code>MR-06</code></td><td>Market Data & Live TV</td><td>Two places where multicast won, with feeds, gaps and repair channels</td></tr>
    <tr><td><code>MR-07</code></td><td>IGMP Snooping</td><td>What an unregistered group does to a switch without snooping</td></tr>
    <!-- Anycast -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Anycast</h3></td>
    <td><code>AN-08</code></td><td>Anycast Announcements</td><td>Five equal announcements, and the router doesn't know they differ</td></tr>
    <tr><td><code>AN-09</code></td><td>Catchments & Policy</td><td>How policy sends Lima to Miami and Madrid to Ashburn</td></tr>
    <tr><td><code>AN-10</code></td><td>TCP on Anycast</td><td>What a route change does to open connections, and how rarely it happens</td></tr>
    <tr><td><code>AN-11</code></td><td>Anycast Site Withdrawal</td><td>From a failed health check to zero traffic, in seconds</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-12</code></td><td>Ranges & Reserved Groups</td><td>224.0.0.0/4, ff00::/8 and the groups every router listens to</td></tr>
    <tr><td><code>RF-13</code></td><td>Sources</td><td>RFC 1112, 4786, 7094, 7761 and root server measurements</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Address bits**: 1110 in front makes it a group
- [L1] **NIC filter**: 23 bits of the group copied into a MAC address
- [L2] **Switch port**: Forward only where somebody joined
- [L3] **Router**: A tree per group, or one best path among equals
- [L4] **Site**: A copy of the service that announces the same prefix
- [L5] **Planet**: One address with a different answer in each city

## Reference addresses
192.0.2.10 for one host, 239.1.1.1 for a price feed, 198.51.100.53 announced from 5 cities

## Running example
One 1000-byte price update to 500 receivers, sent 500 times, once, and to the nearest copy
