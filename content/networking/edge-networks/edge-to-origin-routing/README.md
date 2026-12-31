<!-- NW-11.80 | plan | S -->
# Edge-to-Origin Routing
`NW-11.80` [Networking](../../README.md) › Traffic Delivery › Edge Networks

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

The way from user to edge is short, and the way from edge to origin crosses an ocean on a route nobody chose for speed. The page measures three roads from São Paulo to Frankfurt and keeps a warm connection on the best one.

**Needs**: [Points of Presence](../points-of-presence/README.md), [Origin Shielding](../../proxies-cdns/origin-shielding/README.md). **Leads to**: [Wide-Area Links (MPLS, SD-WAN)](../../routing/wide-area-links/README.md), [Multi-Region Strategies (Active-Passive, Active-Active)](../../../reliability-performance/disaster-recovery/multi-region-strategies/README.md), [Connection Pooling](../../../data-storage/query-performance/connection-pooling/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Origin Path -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Origin Path</h3></td>
    <td><code>OP-01</code></td><td>Connection Reuse to Origin</td><td>Cold and warm connection, from user, edge and origin</td></tr>
    <tr><td><code>OP-02</code></td><td>Route Comparison</td><td>Direct, by Lisbon and by own backbone, in delay and loss</td></tr>
    <tr><td><code>OP-03</code></td><td>Warm Connection Pools</td><td>Requests per second needed so that a connection stays open</td></tr>
    <!-- Overlay Routing -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Overlay Routing</h3></td>
    <td><code>OR-04</code></td><td>Path Probing</td><td>100 cities, 9900 directions, and probes that cost little</td></tr>
    <tr><td><code>OR-05</code></td><td>Loss vs Delay Trade-Off</td><td>Two short lossy loops against one long one, computed</td></tr>
    <tr><td><code>OR-06</code></td><td>Route Oscillation</td><td>Oscillation, and the margin a new road must win by</td></tr>
    <!-- Origin Access -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Origin Access</h3></td>
    <td><code>OA-07</code></td><td>Origin Hiding</td><td>Old DNS records, certificates and tunnels that dial out</td></tr>
    <tr><td><code>OA-08</code></td><td>Origin Failover</td><td>Timeouts, and writes that may have happened already</td></tr>
    <!-- Reference -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-09</code></td><td>Sources</td><td>The Akamai overlay papers, RON 2001 and documentation of three CDNs</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Warm connection**: A window that is already open
- [L1] **Path**: A chain of networks chosen by price
- [L2] **Relay**: Another city of the same CDN as a stepping stone
- [L3] **Probe**: A measurement every few seconds from everywhere to everywhere
- [L4] **Backbone**: Rented light between cities
- [L5] **Origin**: One address that should be known to nobody

## Reference miss
Edge in São Paulo, origin in Frankfurt, 200 ms on the direct route, 186 ms through Lisbon, 0.1 % loss

## Running example
The API call POST /api/likes, which can never be cached
