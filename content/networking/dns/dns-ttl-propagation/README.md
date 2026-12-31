<!-- NW-11.49 | plan | S -->
# DNS TTL & Propagation
`NW-11.49` [Networking](../../README.md) › Network Protocols › DNS

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A change in DNS is visible at once, and the old answer lives on in thousands of caches until each timer ends. The page follows one address change second by second and ends with a migration plan for a site that can't go dark.

**Needs**: [DNS Resolution](../dns-resolution/README.md). **Leads to**: [Global Load Balancing (GeoDNS, Anycast)](../../load-balancing/global-load-balancing/README.md), [Failover & Promotion](../../../distributed-systems/replication-mechanics/failover-promotion/README.md), [DNS Lookups (dig)](../../network-troubleshooting/dns-lookups/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Cache Expiry -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Cache Expiry</h3></td>
    <td><code>CE-01</code></td><td>TTL Countdown</td><td>One record in three caches, with its remaining time at each second</td></tr>
    <tr><td><code>CE-02</code></td><td>Stale Answer Share</td><td>The line over 3600 s, computed and simulated for 10,000 resolvers</td></tr>
    <tr><td><code>CE-03</code></td><td>Negative TTL (SOA Minimum)</td><td>How a lookup made too early hides a new name for an hour</td></tr>
    <!-- TTL Violations -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>TTL Violations</h3></td>
    <td><code>TV-04</code></td><td>TTL Clamping & Runtime Caches</td><td>Caches that change your TTL, and a JVM that once kept it forever</td></tr>
    <tr><td><code>TV-05</code></td><td>Long-Lived Connections</td><td>Why a pool stays with the old address for days</td></tr>
    <!-- DNS Changes -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>DNS Changes</h3></td>
    <td><code>DC-06</code></td><td>DNS Migration Steps</td><td>Lower, wait, run both, switch, watch the old side die</td></tr>
    <tr><td><code>DC-07</code></td><td>Name Server Changes</td><td>The TTL of the parent, two days, and why both sets must answer</td></tr>
    <tr><td><code>DC-08</code></td><td>TTL Selection</td><td>30 s, 300 s or a day, as failover time against queries and outage risk</td></tr>
    <tr><td><code>DC-09</code></td><td>TTL & Provider Outages</td><td>What a long TTL saved when a DNS provider went down</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-10</code></td><td>Code Lab</td><td>Simulate the share of users on the old address</td></tr>
    <tr><td><code>RF-11</code></td><td>Sources</td><td>RFC 1034, 2181, 2308, 8767, 9520 and studies of real TTLs</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **TTL field**: 32 bits of seconds in every record
- [L1] **Cache entry**: A copy that counts down on its own
- [L2] **Resolver**: A new clock for thousands of users
- [L3] **Population**: A straight line from all old to all new
- [L4] **Parent zone**: A second TTL that you don't control
- [L5] **Company**: A plan that begins two days before the change

## Reference move
www.photos.example from 192.0.2.80 to 203.0.113.80, TTL 3600 s, 10,000 resolvers with random cache ages

## Running example
The address changes at 12:00:00, and the last user arrives at the old server at 19:40
