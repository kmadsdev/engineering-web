<!-- AD-07.121 | plan | M -->
# Design a Global CDN (Cloudflare)
`AD-07.121` [System Design](../../README.md) › System Design Practice Problems › Infrastructure & Platform Problems

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

What only this problem teaches is the same machine everywhere, 300 cities that must each work alone and still obey within seconds. The page starts with one customer rule of 200 bytes and ends with a mistake that reaches the whole planet as fast as the rule did.

**Needs**: [Content Delivery Networks (CDNs)](../../../networking/proxies-cdns/content-delivery-networks/README.md), [Control Plane vs Data Plane](../../core-trade-offs/control-plane-vs-data-plane/README.md). **Leads to**: [Origin Shielding](../../../networking/proxies-cdns/origin-shielding/README.md), [Edge Cache Keys & Purging](../../../networking/proxies-cdns/edge-cache-keys-purging/README.md), [Points of Presence](../../../networking/edge-networks/points-of-presence/README.md), [Cloudflare Outage (2025)](../../../reliability-performance/outage-case-studies/cloudflare-outage/README.md), [DoS & DDoS Protection](../../../security/web-defenses/dos-ddos-protection/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Load Estimates -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Load Estimates</h3></td>
    <td><code>LE-01</code></td><td>Requests per City & Machine</td><td>333,000 and 7,700 per second on average, and Frankfurt at 20:00</td></tr>
    <tr><td><code>LE-02</code></td><td>Origin Traffic at 95 % Hits</td><td>5 M requests per second that still go home</td></tr>
    <tr><td><code>LE-03</code></td><td>Cache Disk per City</td><td>Which share of 20 M sites fits, by popularity</td></tr>
    <!-- Cache Hierarchy -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Cache Hierarchy</h3></td>
    <td><code>CH-04</code></td><td>Machine, City & Upper Tier</td><td>Three places to look before asking the origin</td></tr>
    <tr><td><code>CH-05</code></td><td>Object Placement within a City</td><td>One owner per picture, and copies of the hot ones</td></tr>
    <tr><td><code>CH-06</code></td><td>One-Hit Wonders</td><td>Most objects are asked for once, so don't write them to disk</td></tr>
    <!-- Configuration Push -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Configuration Push</h3></td>
    <td><code>CP-07</code></td><td>Edge Key-Value Replication</td><td>20 M sites' rules on every machine, read in microseconds</td></tr>
    <tr><td><code>CP-08</code></td><td>Distribution Tree & Deltas</td><td>From one writer to 13,000 readers within seconds</td></tr>
    <tr><td><code>CP-09</code></td><td>Lagging Cities</td><td>A place that was cut off for an hour and mustn't lie</td></tr>
    <tr><td><code>CP-10</code></td><td>Staged Rule Rollout</td><td>Slower for us, instant for the customer, and why they differ</td></tr>
    <tr><td><code>CP-11</code></td><td>Global Purge Fan-Out</td><td>Finding every copy of a name in 150 ms</td></tr>
    <!-- Architecture -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Architecture</h3></td>
    <td><code>AR-12</code></td><td>Edge Request Path</td><td>From a phone to a picture, hit and miss, with times</td></tr>
    <tr><td><code>AR-13</code></td><td>Site, Rule & Purge Records</td><td>Rows and calls with real values</td></tr>
    <tr><td><code>AR-14</code></td><td>CDN Diagram</td><td>Cities, tiers, control, logs</td></tr>
    <tr><td><code>AR-15</code></td><td>Homogeneous Edge Machines</td><td>Every machine does everything, and one crash too</td></tr>
    <tr><td><code>AR-16</code></td><td>City Drain</td><td>Taking Frankfurt out without drowning Amsterdam</td></tr>
    <tr><td><code>AR-17</code></td><td>Edge Log Volume</td><td>100 M lines per second, counted at the edge</td></tr>
    <!-- Failures & Scale -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Failures & Scale</h3></td>
    <td><code>FS-18</code></td><td>Fastly Outage, 8 June 2021</td><td>One customer's valid setting met a bug that had waited a month</td></tr>
    <tr><td><code>FS-19</code></td><td>Attack Traffic as Normal Load</td><td>Room for a flood that is larger than all customers</td></tr>
    <tr><td><code>FS-20</code></td><td>Cost per Terabyte Delivered</td><td>Links, machines, and traffic that is free</td></tr>
    <tr><td><code>FS-21</code></td><td>Ten-Billion-Request Edge</td><td>What 100 times the load changes when cities are full</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-22</code></td><td>Formulas</td><td>Hit ratio, origin load and push time with worked numbers</td></tr>
    <tr><td><code>RF-23</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Rule**: 200 bytes that belong to one site
- [L1] **Machine**: Every service, every customer
- [L2] **City**: 40 machines and one shared cache
- [L3] **Tier**: Large cities that protect the origins
- [L4] **Push**: A change on 13,000 machines in seconds
- [L5] **Internet**: 20 M sites behind one company

## Reference CDN
300 cities, 20 M sites, 100 M requests/s, 95 % from cache, 13,000 machines

## Running example
A customer clears one picture in Porto, and the copy in Jakarta is gone 150 ms later
