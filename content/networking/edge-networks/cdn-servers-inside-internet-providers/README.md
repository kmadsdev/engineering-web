<!-- NW-11.78 | plan | M -->
# CDN Servers Inside Internet Providers
`NW-11.78` [Networking](../../README.md) › Traffic Delivery › Edge Networks

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

The cheapest gigabyte is one that never leaves the provider's network. The page fills one box with films at night, steers viewers to it by BGP, and shows who saves what when a football final starts.

**Needs**: [Content Delivery Networks (CDNs)](../../proxies-cdns/content-delivery-networks/README.md), [Peering & Transit](../../routing/peering-transit/README.md). **Leads to**: [Adaptive Streaming (HLS, DASH)](../../other-protocols/adaptive-streaming/README.md), [Design a Video Platform (YouTube, Netflix)](../../../system-design/medium-system-problems/design-a-video-platform/README.md), [Zero-Copy Transfer (sendfile)](../../../operating-systems-virtualization/input-output/zero-copy-transfer/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Provider Agreements -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Provider Agreements</h3></td>
    <td><code>PA-01</code></td><td>Savings for Both Sides</td><td>Ports, transit and backbone for 1.5 Tbit/s, before and after</td></tr>
    <tr><td><code>PA-02</code></td><td>Hosting Terms</td><td>Who owns, powers, repairs and controls the box</td></tr>
    <tr><td><code>PA-03</code></td><td>Minimum Traffic Thresholds</td><td>The traffic below which nobody sends you hardware</td></tr>
    <!-- Cache Fill -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Cache Fill</h3></td>
    <td><code>CF-04</code></td><td>Popularity Prediction</td><td>Which 200 TB of a catalog, and the share of views they cover</td></tr>
    <tr><td><code>CF-05</code></td><td>Off-Peak Fill</td><td>Fill from a neighbor first, and what the empty hours are worth</td></tr>
    <tr><td><code>CF-06</code></td><td>Demand-Filled Caches</td><td>Filling on demand, as for user videos and software</td></tr>
    <!-- Client Steering -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Client Steering</h3></td>
    <td><code>CS-07</code></td><td>BGP Client Prefixes</td><td>The BGP session that says which homes it may serve</td></tr>
    <tr><td><code>CS-08</code></td><td>Ranked Server Lists</td><td>How the client gets a ranked list and changes by itself</td></tr>
    <tr><td><code>CS-09</code></td><td>Overflow Routing</td><td>Spilling to the next site, and what a live final does to all of them</td></tr>
    <!-- Appliance Design -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Appliance Design</h3></td>
    <td><code>AP-10</code></td><td>Flash-to-Network Throughput</td><td>Memory bandwidth, kernel TLS and sendfile, computed</td></tr>
    <tr><td><code>AP-11</code></td><td>Fail-in-Place Storage</td><td>Software that shrinks a box instead of repairing it</td></tr>
    <tr><td><code>AP-12</code></td><td>Physical Security</td><td>Keys, disks and access when you don't own the door</td></tr>
    <!-- Industry Effects -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Industry Effects</h3></td>
    <td><code>IE-13</code></td><td>Market Concentration</td><td>What small services pay for the same distance</td></tr>
    <tr><td><code>IE-14</code></td><td>Embedded Cache Failure</td><td>A cache failure that lands on all transit ports at once</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-15</code></td><td>Program Comparison</td><td>Netflix, Google, Meta and Akamai with hardware and conditions</td></tr>
    <tr><td><code>RF-16</code></td><td>Sources</td><td>Open Connect documents, Netflix talks on FreeBSD, and measurement papers</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Block**: A piece of film read from flash and sent encrypted
- [L1] **Box**: A server that belongs to one company and stands in another's rack
- [L2] **Site**: A few boxes behind the provider's router
- [L3] **Route**: A list of customer prefixes announced to the box
- [L4] **Night**: Hours in which cables are empty and disks are filled
- [L5] **Provider**: A bill for transit that shrinks
- [L6] **Internet**: Most evening bytes from inside the last network

## Reference box
2 U, 100 Gbit/s, 200 TB of flash, in a provider with 2 million customers and 1.5 Tbit/s in the evening

## Running example
An episode released at midnight, copied at 04:00 and watched by 80,000 homes at 21:00
