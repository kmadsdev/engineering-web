<!-- NW-11.77 | plan | M -->
# Points of Presence
`NW-11.77` [Networking](../../README.md) › Traffic Delivery › Edge Networks

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A point of presence is a few racks in somebody else's building, and it decides how fast a country feels your service. The page opens one in São Paulo down to the cables, prices it, and ends with nineteen cities that went dark in one routing change.

**Needs**: [Peering & Transit](../../routing/peering-transit/README.md), [Unicast, Multicast & Anycast](../../ip-addressing/unicast-multicast-anycast/README.md). **Leads to**: [CDN Servers Inside Internet Providers](../cdn-servers-inside-internet-providers/README.md), [Edge-to-Origin Routing](../edge-to-origin-routing/README.md), [Global Load Balancing (GeoDNS, Anycast)](../../load-balancing/global-load-balancing/README.md), [Region Planning](../../../cloud/data-centers/region-planning/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- PoP Architecture -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>PoP Architecture</h3></td>
    <td><code>PA-01</code></td><td>Rack Layout</td><td>Routers, switches, servers and the spare parts that save a flight</td></tr>
    <tr><td><code>PA-02</code></td><td>Packet Path in a PoP</td><td>Port, router, hash, server, with microseconds for each</td></tr>
    <tr><td><code>PA-03</code></td><td>Homogeneous vs Specialized Servers</td><td>Servers that all do everything, against special ones</td></tr>
    <tr><td><code>PA-04</code></td><td>Out-of-Band Access</td><td>A modem, a console server and somebody else's hands</td></tr>
    <!-- Site Selection -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Site Selection</h3></td>
    <td><code>SS-05</code></td><td>Latency Gain per Site</td><td>Users, today's delay and the gain from one more place</td></tr>
    <tr><td><code>SS-06</code></td><td>Carrier-Neutral Facilities</td><td>Where the networks already are matters more than the rent</td></tr>
    <tr><td><code>SS-07</code></td><td>Diminishing Returns</td><td>What city 10, 50 and 200 each take off the median</td></tr>
    <tr><td><code>SS-08</code></td><td>Power, Taxes & Import Duties</td><td>Why a server in Brazil costs more than its price</td></tr>
    <!-- Traffic & Capacity -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Traffic & Capacity</h3></td>
    <td><code>TC-09</code></td><td>Peering & Transit Ports</td><td>Exchange, private links and transit for 1.2 Tbit/s</td></tr>
    <tr><td><code>TC-10</code></td><td>N+1 Site Capacity</td><td>Where GRU1's users go, and whether that city can carry them</td></tr>
    <tr><td><code>TC-11</code></td><td>PoP Draining</td><td>Withdraw, wait, repair, announce, with traffic on a graph</td></tr>
    <!-- Build-Out & Outages -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Build-Out & Outages</h3></td>
    <td><code>BO-12</code></td><td>PoP Deployment Timeline</td><td>A plan of weeks, with what always arrives late</td></tr>
    <tr><td><code>BO-13</code></td><td>Cloudflare Outage, June 2022</td><td>How a reordered policy removed Cloudflare's busiest places</td></tr>
    <tr><td><code>BO-14</code></td><td>Private Backbone vs Internet</td><td>Connecting the cities with own capacity, and what for</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-15</code></td><td>Cost Sheet</td><td>Hardware, rent, power and traffic per month, and price per Gbit/s</td></tr>
    <tr><td><code>RF-16</code></td><td>Sources</td><td>PeeringDB, operator posts, latency studies and Cloudflare's report</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Patch cable**: A fiber from a neighbor's cage
- [L1] **Router**: The full table, or only the part that matters here
- [L2] **Server**: Every machine does every job
- [L3] **Rack**: 6 kW, two feeds and a contract
- [L4] **Building**: The meeting room of a city's networks
- [L5] **City**: Millions of users within 10 ms
- [L6] **Network**: A hundred such places that cover for each other

## Reference PoP
GRU1 in São Paulo, 6 racks, 48 servers of 100 Gbit/s, 2 routers, 1.2 Tbit/s of ports, 36 kW

## Running example
Ana's packet, from the cable of her provider to a server in rack 4, and the city where GRU1 opens next
