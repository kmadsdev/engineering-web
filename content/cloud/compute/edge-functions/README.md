<!-- NW-13.16 | plan | M -->
# Edge Functions (Cloudflare Workers, Lambda@Edge)
`NW-13.16` [Cloud](../../README.md) › Cloud Services › Compute

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Code near the user is fast until its first question to a database on another continent. The page starts at a request with a budget of 10 ms of CPU, shows where in the life of a CDN request code can run, and ends at the map of data that decides whether the edge helps a product at all. How isolates work inside is at NW-13.41.

**Needs**: [Content Delivery Networks (CDNs)](../../../networking/proxies-cdns/content-delivery-networks/README.md), [Functions (Lambda, Cloud Run Functions)](../functions/README.md). **Leads to**: [Isolates vs Containers at the Edge](../../cloud-internals/isolates-vs-containers-at-the-edge/README.md), [Edge Cache Keys & Purging](../../../networking/proxies-cdns/edge-cache-keys-purging/README.md), [Edge-to-Origin Routing](../../../networking/edge-networks/edge-to-origin-routing/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Edge Runtime -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Edge Runtime</h3></td>
    <td><code>ER-01</code></td><td>CDN Request Phases</td><td>What code can still change at each of them</td></tr>
    <tr><td><code>ER-02</code></td><td>CPU Time vs Wall Time</td><td>How the two clocks are counted and billed</td></tr>
    <tr><td><code>ER-03</code></td><td>Web-Standard Runtime APIs</td><td>What a web-standard runtime leaves out</td></tr>
    <!-- Data Distance -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Data Distance</h3></td>
    <td><code>DD-04</code></td><td>Smart Placement</td><td>When a function should move toward its database instead</td></tr>
    <tr><td><code>DD-05</code></td><td>Stale Reads at the Edge</td><td>Which answers for a ticket shop may be 60 seconds old</td></tr>
    <tr><td><code>DD-06</code></td><td>Single-Owner State</td><td>What strong order costs when the owner sits in one city</td></tr>
    <!-- Edge Workloads -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Edge Workloads</h3></td>
    <td><code>EW-07</code></td><td>Signed URL Validation</td><td>How many origin requests a bad link no longer causes</td></tr>
    <tr><td><code>EW-08</code></td><td>Edge Personalization</td><td>How to personalize without one cache entry per visitor</td></tr>
    <tr><td><code>EW-09</code></td><td>Edge A/B Testing</td><td>Why the edge decides better than JavaScript in the page</td></tr>
    <!-- Edge Platforms & Operations -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Edge Platforms & Operations</h3></td>
    <td><code>EP-10</code></td><td>Lambda@Edge, CloudFront Functions & Workers</td><td>Regional sandboxes, tiny scripts and isolates compared by numbers</td></tr>
    <tr><td><code>EP-11</code></td><td>Global Rollout & Version Overlap</td><td>How long two versions live next to each other</td></tr>
    <tr><td><code>EP-12</code></td><td>Edge Logging & Debugging</td><td>Where the logs of one request went</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-13</code></td><td>Latency Worksheet</td><td>The two distances and the number of queries, with break-even</td></tr>
    <tr><td><code>RF-14</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-15</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **CPU millisecond**: The real budget, waiting for the network isn't counted
- [L1] **Request phase**: Before the cache, before the origin, after the origin
- [L2] **City**: Where the code runs, chosen by routing and not by you
- [L3] **Data**: A cache, a replica or a single owner far away
- [L4] **Origin**: The region that still holds the truth
- [L5] **Product**: Pages, prices and rights that differ per visitor

## Reference route
GET /event/4711 on tickets.marola.example, 12 ms to the edge, 110 ms to the origin

## Running example
One signed ticket link, checked at the edge for a buyer in Lisbon while the origin stays in Virginia
