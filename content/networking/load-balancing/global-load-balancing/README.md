<!-- NW-11.63 | plan | M -->
# Global Load Balancing (GeoDNS, Anycast)
`NW-11.63` [Networking](../../README.md) › Traffic Delivery › Load Balancing

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Two tools steer the world: the answer to a DNS question and the route to an address. The page follows one user through both, compares how fast each moves traffic away from a dead city, and ends with regions that fall because they received it.

**Needs**: [DNS Resolution](../../dns/dns-resolution/README.md), [Unicast, Multicast & Anycast](../../ip-addressing/unicast-multicast-anycast/README.md). **Leads to**: [Points of Presence](../../edge-networks/points-of-presence/README.md), [Multi-Region Strategies (Active-Passive, Active-Active)](../../../reliability-performance/disaster-recovery/multi-region-strategies/README.md), [DNS TTL & Propagation](../../dns/dns-ttl-propagation/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- DNS-Based Steering -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>DNS-Based Steering</h3></td>
    <td><code>DB-01</code></td><td>Resolver Location & Client Subnet</td><td>Resolver location, client subnet and databases that are wrong</td></tr>
    <tr><td><code>DB-02</code></td><td>Weights, Latency & Geography</td><td>Three policies for one name, with who gets which answer</td></tr>
    <tr><td><code>DB-03</code></td><td>TTL & Failover Delay</td><td>Share of users that still ask for Frankfurt after 1, 5 and 60 minutes</td></tr>
    <!-- Anycast Steering -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Anycast Steering</h3></td>
    <td><code>AS-04</code></td><td>Global Anycast</td><td>What anycast gives without any client's help</td></tr>
    <tr><td><code>AS-05</code></td><td>Anycast Catchments</td><td>Users sent across an ocean by a cheap transit deal</td></tr>
    <tr><td><code>AS-06</code></td><td>Traffic Engineering Granularity</td><td>Why routes are a coarse tool, and prefixes and communities the handles</td></tr>
    <!-- Combined Designs -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Combined Designs</h3></td>
    <td><code>CD-07</code></td><td>Anycast Edge with Regional Proxies</td><td>The design that made both problems smaller</td></tr>
    <tr><td><code>CD-08</code></td><td>Real User Measurements</td><td>Tiny downloads that tell which city is really the fastest</td></tr>
    <!-- Regional Failover -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Regional Failover</h3></td>
    <td><code>RE-09</code></td><td>Failover Capacity</td><td>Load on the other three, second by second, against their capacity</td></tr>
    <tr><td><code>RE-10</code></td><td>Load Spilling & Shedding</td><td>Sending 60 % away, and refusing the rest on purpose</td></tr>
    <tr><td><code>RE-11</code></td><td>Failback</td><td>Cold caches, a slow ramp and the second outage</td></tr>
    <tr><td><code>RE-12</code></td><td>Steering Control Plane</td><td>Steering that depends on the region it should avoid</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-13</code></td><td>DNS vs Anycast</td><td>Speed, precision, state, cost and failure in one table</td></tr>
    <tr><td><code>RF-14</code></td><td>Sources</td><td>RFC 7871, 4786, anycast CDN studies of 2015, and provider documentation</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Resolver address**: All that DNS knows about the user
- [L1] **Client subnet**: 24 bits that improve the guess
- [L2] **Route**: The network's own opinion about who is near
- [L3] **Catchment**: Everyone whom routing sends to one city
- [L4] **Region**: Finite capacity, warm or cold
- [L5] **Planet**: A sun that moves the peak from Asia to America

## Reference service
photos.example in São Paulo, Ashburn, Frankfurt and Singapore, 40 % spare capacity, DNS TTL 60 s

## Running example
Frankfurt goes dark at 18:00 with 300,000 requests per second, and its users have to go somewhere
