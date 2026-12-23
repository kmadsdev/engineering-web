<!-- NW-13.09 | plan | M -->
# Cloudflare
`NW-13.09` [Cloud](../../README.md) › Cloud Fundamentals › Providers

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Cloudflare has no region to choose, because one address is announced from hundreds of cities and each machine can answer for all products. The page starts at a SYN that lands on the nearest router, passes the filters in the kernel, reaches an isolate, and ends at the price of that design, which is that one bad file can be everywhere in seconds.

**Needs**: [Unicast, Multicast & Anycast](../../../networking/ip-addressing/unicast-multicast-anycast/README.md), [Points of Presence](../../../networking/edge-networks/points-of-presence/README.md). **Leads to**: [Edge Functions (Cloudflare Workers, Lambda@Edge)](../../compute/edge-functions/README.md), [Isolates vs Containers at the Edge](../../cloud-internals/isolates-vs-containers-at-the-edge/README.md), [Cloudflare Outage (2025)](../../../reliability-performance/outage-case-studies/cloudflare-outage/README.md), [Kernel Bypass (DPDK, XDP)](../../../networking/high-performance-servers/kernel-bypass/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Worker Deployment -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Worker Deployment</h3></td>
    <td><code>WD-01</code></td><td>Deployment Propagation</td><td>What the API stores first, and how the edge learns about it</td></tr>
    <tr><td><code>WD-02</code></td><td>Workers Pricing</td><td>Requests and CPU time are counted, distance and bytes aren't</td></tr>
    <!-- Zone Setup -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Zone Setup</h3></td>
    <td><code>ZS-03</code></td><td>Proxied DNS Records</td><td>What changes when a name answers with Cloudflare's address instead of yours</td></tr>
    <tr><td><code>ZS-04</code></td><td>Origin Protection</td><td>How to make sure that nobody reaches the origin around the proxy</td></tr>
    <tr><td><code>ZS-05</code></td><td>Homogeneous Edge Servers</td><td>What homogeneous machines save, and what they make harder</td></tr>
    <!-- Edge State & Storage -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Edge State & Storage</h3></td>
    <td><code>ES-06</code></td><td>Edge Stores Compared</td><td>KV, D1, Durable Objects and R2 by consistency, size and price</td></tr>
    <tr><td><code>ES-07</code></td><td>Workers KV Consistency</td><td>Who may read an old value and for how long</td></tr>
    <tr><td><code>ES-08</code></td><td>R2 Egress Pricing</td><td>What free egress changes for Marola's 900 TB, and what is billed instead</td></tr>
    <!-- Failure of the Proxy -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Failure of the Proxy</h3></td>
    <td><code>FP-09</code></td><td>Global Configuration Changes</td><td>Why one change reaches every city in seconds, and what that means for your risk</td></tr>
    <tr><td><code>FP-10</code></td><td>Proxy Bypass</td><td>How to leave the proxy when its dashboard is down too, as in November 2025</td></tr>
    <!-- Edge Cloud vs Classic Cloud -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Edge Cloud vs Classic Cloud</h3></td>
    <td><code>EC-11</code></td><td>Edge in Front of an Origin</td><td>What stays in a classic cloud when the edge takes the traffic</td></tr>
    <tr><td><code>EC-12</code></td><td>Settlement-Free Peering</td><td>How peering makes a flat price possible</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-13</code></td><td>Cloudflare Product Map</td><td>Which product is a cache, a queue, an isolate or a tunnel</td></tr>
    <tr><td><code>RF-14</code></td><td>Sources</td><td>Engineering posts and postmortems behind each claim</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **SYN**: Arrives where BGP says the network is nearest
- [L1] **Server**: Runs filter, proxy, cache and customer code together
- [L2] **City**: A few racks to many, no city is special for a request
- [L3] **Tiered cache**: Few cities ask the origin for all others
- [L4] **Global configuration**: A key-value change in every city within seconds
- [L5] **Core**: The places where the control plane and the logs live

## Reference zone
tickets.marola.example, 900 TB per month to buyers, 2 billion requests per month, 1 Worker

## Running example
One wrangler deploy from a laptop, and the first GET from São Paulo that meets the new code
