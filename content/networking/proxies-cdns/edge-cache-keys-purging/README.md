<!-- NW-11.67 | plan | M -->
# Edge Cache Keys & Purging
`NW-11.67` [Networking](../../README.md) › Traffic Delivery › Proxies & CDNs

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

The key is a short string, and nearly every CDN disaster is a wrong character in it. The page builds the key of one photo, splits it by accident into thousands, and ends with one purge that has to reach 100 cities before a customer notices.

**Needs**: [Content Delivery Networks (CDNs)](../content-delivery-networks/README.md), [HTTP Caching (ETag, Cache-Control)](../../../apis-backend/http-messages/http-caching/README.md). **Leads to**: [Origin Shielding](../origin-shielding/README.md), [Cache Invalidation](../../../system-design/cache-operations/cache-invalidation/README.md), [Content Moderation](../../../internet-platforms/social-platforms/content-moderation/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Cache Key -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Cache Key</h3></td>
    <td><code>CK-01</code></td><td>Cache Key Construction</td><td>Key of /42.jpg step by step, with what was left out</td></tr>
    <tr><td><code>CK-02</code></td><td>Query Parameters</td><td>utm_source, order and duplicates, and hit ratio for each policy</td></tr>
    <tr><td><code>CK-03</code></td><td>Vary Header</td><td>How User-Agent turns one object into ten thousand</td></tr>
    <tr><td><code>CK-04</code></td><td>Cache Key Normalization</td><td>Sizes, languages and encodings reduced to a handful</td></tr>
    <tr><td><code>CK-05</code></td><td>Cookies & Authorization</td><td>When a private answer may share a cache, and when never</td></tr>
    <!-- Cache Key Errors -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Cache Key Errors</h3></td>
    <td><code>CA-06</code></td><td>Web Cache Poisoning</td><td>A header that changes the page and isn't in the key</td></tr>
    <tr><td><code>CA-07</code></td><td>Cache Deception</td><td>/account/x.css, and two servers that read one path differently</td></tr>
    <tr><td><code>CA-08</code></td><td>Cache Fragmentation</td><td>Finding which parameter costs 20 points of hit ratio</td></tr>
    <!-- Purging -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Purging</h3></td>
    <td><code>PU-09</code></td><td>Purge by URL</td><td>One object, all variants, and the ones people forget</td></tr>
    <tr><td><code>PU-10</code></td><td>Surrogate Keys</td><td>An index from user-7 to its objects, and its memory at each server</td></tr>
    <tr><td><code>PU-11</code></td><td>Soft Purge</td><td>Marking as old instead of deleting, so that the origin survives</td></tr>
    <tr><td><code>PU-12</code></td><td>Global Purge Propagation</td><td>Fan-out by gossip or tree, and what a sleeping server does later</td></tr>
    <tr><td><code>PU-13</code></td><td>Purge Race Conditions</td><td>An old answer that arrives after the deletion</td></tr>
    <!-- Purge Alternatives -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Purge Alternatives</h3></td>
    <td><code>PA-14</code></td><td>Content-Hashed File Names</td><td>Content hashes in file names, and one short-lived page above them</td></tr>
    <tr><td><code>PA-15</code></td><td>Browser & Downstream Caches</td><td>Browsers, other proxies, and a photo already saved</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-16</code></td><td>Debug Headers</td><td>Cache-Status, Age and vendor headers of a hit, a miss and a stale answer</td></tr>
    <tr><td><code>RF-17</code></td><td>Sources</td><td>RFC 9111, 9211, Fastly's and Cloudflare's purge designs, and PortSwigger research</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Byte**: A capital letter that makes a second copy
- [L1] **Key**: Chosen parts of a request, joined and hashed
- [L2] **Variant**: Several bodies under one key, picked by a header
- [L3] **Tag**: A label that ties thousands of objects together
- [L4] **Purge message**: A few hundred bytes to every city
- [L5] **Site**: A hit ratio that one marketing link can halve
- [L6] **Law**: A deleted photo that has to be gone

## Reference rule
Key of scheme, host, path and the parameter w for img.photos.example, tag user-7, 100 cities, 3000 servers

## Running example
The request /42.jpg?w=800&utm_source=mail, then the moment user 7 deletes the photo
