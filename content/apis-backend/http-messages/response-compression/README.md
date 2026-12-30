<!-- ENG-14.15 | plan | M -->
# Response Compression (gzip, Brotli, zstd)
`ENG-14.15` [Backend & APIs](../../README.md) › API Contracts › HTTP Messages

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

JSON repeats itself, and a compressor removes the repetition for some microseconds of CPU. The page goes from one repeated key in an order to an edge network that picks a format, a level and a dictionary per response.

**Needs**: [Content Negotiation](../content-negotiation/README.md), [Compression (Huffman, LZ77)](../../../data-structures-algorithms/text-algorithms/compression/README.md). **Leads to**: [Server-Sent Events (SSE)](../../push-streaming-styles/server-sent-events/README.md), [Content Delivery Networks (CDNs)](../../../networking/proxies-cdns/content-delivery-networks/README.md), [HTTP Caching (ETag, Cache-Control)](../http-caching/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Compression Formats -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Compression Formats</h3></td>
    <td><code>CF-01</code></td><td>JSON Redundancy</td><td>What 100 orders share, and what one order doesn't</td></tr>
    <tr><td><code>CF-02</code></td><td>Minimum Size</td><td>Why 261 bytes gain 73 and a 60-byte answer grows</td></tr>
    <tr><td><code>CF-03</code></td><td>gzip vs Brotli vs zstd</td><td>Window, dictionary, speed and ratio on the same 26,210 bytes</td></tr>
    <tr><td><code>CF-04</code></td><td>Compression Levels</td><td>What the last levels cost, and who can afford them</td></tr>
    <!-- HTTP Integration -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>HTTP Integration</h3></td>
    <td><code>HI-05</code></td><td>Accept-Encoding & Content-Encoding</td><td>Who chooses, and what Vary must say</td></tr>
    <tr><td><code>HI-06</code></td><td>Compression & ETags</td><td>Why a compressed copy needs another validator or a weak one</td></tr>
    <tr><td><code>HI-07</code></td><td>Stream Flushing</td><td>What each early flush loses in ratio and wins in delay</td></tr>
    <tr><td><code>HI-08</code></td><td>Compression Dictionary Transport</td><td>How version 42 of a script is sent as a difference to version 41</td></tr>
    <!-- Trade-offs & Risks -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Trade-offs & Risks</h3></td>
    <td><code>TO-09</code></td><td>Break-Even Bandwidth</td><td>At which bandwidth compression stops paying, in one formula</td></tr>
    <tr><td><code>TO-10</code></td><td>Static vs Dynamic Compression</td><td>Which responses deserve the slow level</td></tr>
    <tr><td><code>TO-11</code></td><td>Double Compression</td><td>What gzip does to JPEG, and what each proxy hop does again</td></tr>
    <tr><td><code>TO-12</code></td><td>Request Bodies & Zip Bombs</td><td>How 10 MB of zeros arrive in about 10 kB</td></tr>
    <tr><td><code>TO-13</code></td><td>BREACH</td><td>How the length of a compressed page gives away a token</td></tr>
    <tr><td><code>TO-14</code></td><td>Failures</td><td>CPU at 100 % after a level change, streams held back by the compressor</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-15</code></td><td>Code Lab</td><td>Ratio and time per format and level on this page's orders</td></tr>
    <tr><td><code>RF-16</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-17</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Repeat**: The key "unit_price", written again for every item
- [L1] **Symbol**: Frequent bytes that get short codes
- [L2] **Stream**: Blocks that can be flushed before the end
- [L3] **Response**: A coding named in Content-Encoding and Vary
- [L4] **Server**: CPU per response at 4,000 requests/s
- [L5] **Edge**: Files compressed once at the highest level, served forever
- [L6] **Bandwidth bill**: What a fleet pays for bytes it didn't need to send

## Reference responses
One order (261 bytes, 188 with gzip) and a list of 100 orders (26,210 bytes)

## Running example
The same list of orders goes to a phone on 5 Mbit/s and to a server on 10 Gbit/s
