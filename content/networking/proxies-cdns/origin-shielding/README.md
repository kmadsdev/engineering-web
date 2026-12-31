<!-- NW-11.68 | plan | S -->
# Origin Shielding
`NW-11.68` [Networking](../../README.md) › Traffic Delivery › Proxies & CDNs

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Every city of a CDN has its own empty cache, so a new photo is a hundred misses. The page puts one more cache in the middle, counts what it saves and what it adds in milliseconds, and ends with the day that middle was the thing that failed.

**Needs**: [Content Delivery Networks (CDNs)](../content-delivery-networks/README.md). **Leads to**: [Edge-to-Origin Routing](../../edge-networks/edge-to-origin-routing/README.md), [Request Coalescing](../../../reliability-performance/performance-practice/request-coalescing/README.md), [Cache Stampede](../../../system-design/cache-operations/cache-stampede/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Miss Reduction -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Miss Reduction</h3></td>
    <td><code>MR-01</code></td><td>Miss Consolidation</td><td>The first second after 20:00:00, with and without the shield</td></tr>
    <tr><td><code>MR-02</code></td><td>Tiered Hit Ratio</td><td>90 % at the edge and 80 % at the shield, multiplied out</td></tr>
    <tr><td><code>MR-03</code></td><td>Coalescing at the Shield</td><td>Coalescing in one server, one city and the whole network</td></tr>
    <!-- Shield Placement -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Shield Placement</h3></td>
    <td><code>SP-04</code></td><td>Shield Location</td><td>Delay of a miss from São Paulo under both choices</td></tr>
    <tr><td><code>SP-05</code></td><td>Multi-Origin Shielding</td><td>Several clouds, several shields, and consistent choice</td></tr>
    <tr><td><code>SP-06</code></td><td>Uncacheable & Long-Tail Content</td><td>Personal answers, and a rare object that dies in every cache</td></tr>
    <!-- Failure Modes -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Failure Modes</h3></td>
    <td><code>FM-07</code></td><td>Shield Failure</td><td>Bypass, second shield, and the flood that either one lets through</td></tr>
    <tr><td><code>FM-08</code></td><td>Origin Slowdown</td><td>How waiting requests pile up in one city instead of a hundred</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-09</code></td><td>Savings Calculator</td><td>Requests, gigabytes and price before and after</td></tr>
    <tr><td><code>RF-10</code></td><td>Sources</td><td>Documentation of three CDNs and papers on hierarchical caches</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Miss**: One request that no cache could answer
- [L1] **Lock**: A second asker that waits for the first
- [L2] **Shield**: One city through which all misses go
- [L3] **Origin**: A small server that believes the site is quiet
- [L4] **Invoice**: Egress that is paid once per object
- [L5] **Internet**: One more hop that all cities depend on

## Reference CDN
100 cities, one shield in Frankfurt 2 ms from the origin, 2 Tbit/s at peak, edge hit ratio 90 %

## Running example
A photo published at 20:00:00 and requested in 80 cities within the first second
