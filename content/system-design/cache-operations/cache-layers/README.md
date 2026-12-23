<!-- AD-07.79 | plan | M -->
# Cache Layers
`AD-07.79` [System Design](../../README.md) › Scaling & Caching › Cache Operations

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

One product photo passes seven caches on its way to an eye, and each has its own clock. The page starts in the browser's memory and ends at a company that has to remove one picture from all of them within a minute.

**Needs**: [Latency Numbers](../../capacity-estimation/latency-numbers/README.md), [Cache-Aside](../../caching-strategies/cache-aside/README.md). **Leads to**: [Content Delivery Networks (CDNs)](../../../networking/proxies-cdns/content-delivery-networks/README.md), [Buffer Pool](../../../data-storage/engine-internals/buffer-pool/README.md), [HTTP Caching (ETag, Cache-Control)](../../../apis-backend/http-messages/http-caching/README.md), [Cache Invalidation](../cache-invalidation/README.md), [Page Cache](../../../operating-systems-virtualization/input-output/page-cache/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Layer Chain -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Layer Chain</h3></td>
    <td><code>LC-01</code></td><td>Browser to Page Cache</td><td>Latency, size and owner of each layer</td></tr>
    <tr><td><code>LC-02</code></td><td>Load per Layer</td><td>9,000 views/s, reduced layer by layer</td></tr>
    <tr><td><code>LC-03</code></td><td>Combined Hit Ratio</td><td>90 % after 90 %, and why the third layer sees only hard keys</td></tr>
    <!-- Layer Selection -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Layer Selection</h3></td>
    <td><code>LS-04</code></td><td>In-Process Cache Divergence</td><td>24 instances with 24 opinions of the price</td></tr>
    <tr><td><code>LS-05</code></td><td>Two-Level Cache (L1/L2)</td><td>Two levels, and a message that clears the first</td></tr>
    <tr><td><code>LS-06</code></td><td>Low-Value Layers</td><td>Measuring what happens without it</td></tr>
    <tr><td><code>LS-07</code></td><td>Double Buffering</td><td>The same page in PostgreSQL and in the kernel</td></tr>
    <!-- Stale & Leaked Data -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Stale & Leaked Data</h3></td>
    <td><code>SL-08</code></td><td>Cumulative Staleness</td><td>The worst age of a price after four clocks of 60 s</td></tr>
    <tr><td><code>SL-09</code></td><td>Purge Order</td><td>An order of purges that doesn't refill the wrong copy</td></tr>
    <tr><td><code>SL-10</code></td><td>Cache Status Headers</td><td>Headers and counters that answer it in a minute</td></tr>
    <tr><td><code>SL-11</code></td><td>Identity in Cache Keys</td><td>The rule about identity that every layer needs</td></tr>
    <tr><td><code>SL-12</code></td><td>Steam Cache Leak, 2015</td><td>How a wrong cache rule showed people the accounts of strangers</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-13</code></td><td>Formulas</td><td>Combined hit ratio and worst age with worked numbers</td></tr>
    <tr><td><code>RF-14</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Browser**: Free, private, out of your reach
- [L1] **Edge**: Near, shared, purgeable in seconds
- [L2] **Process**: Nanoseconds away, one copy per instance
- [L3] **Shared cache**: One hop away, one truth for all instances
- [L4] **Database**: Buffers that you didn't count as a cache
- [L5] **Operating system**: Page cache under everything
- [L6] **Change**: Seven copies and seven clocks

## Reference shop
Maré's product page, 9,000 views/s, browser, CDN, proxy, process, Redis, PostgreSQL buffers, page cache

## Running example
The photo and the price of one shoe, traced through seven layers, and then changed
