<!-- AD-07.71 | plan | S -->
# Static Content Offloading
`AD-07.71` [System Design](../../README.md) › Scaling & Caching › Scaling Techniques

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A 300 KB product photo doesn't need a Ruby process, yet it holds one for as long as the phone is slow. The page starts with that one busy process and ends with a shop where 96 % of the bytes never touch its own machines.

**Needs**: [HTTP Caching (ETag, Cache-Control)](../../../apis-backend/http-messages/http-caching/README.md). **Leads to**: [Content Delivery Networks (CDNs)](../../../networking/proxies-cdns/content-delivery-networks/README.md), [Presigned URLs](../../../data-storage/object-storage-features/presigned-urls/README.md), [Edge Cache Keys & Purging](../../../networking/proxies-cdns/edge-cache-keys-purging/README.md), [Cache Layers](../../cache-operations/cache-layers/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Application Server Load -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Application Server Load</h3></td>
    <td><code>AS-01</code></td><td>Slow Client Cost</td><td>What a slow phone costs per worker</td></tr>
    <tr><td><code>AS-02</code></td><td>Page Weight Bandwidth</td><td>The page weight times the views</td></tr>
    <!-- Offloading Techniques -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Offloading Techniques</h3></td>
    <td><code>OT-03</code></td><td>Content-Hashed File Names</td><td>Cached for a year without ever being wrong</td></tr>
    <tr><td><code>OT-04</code></td><td>Object Store Origin</td><td>Three files of a page followed to their homes</td></tr>
    <tr><td><code>OT-05</code></td><td>Private File Access</td><td>Letting a store check the ticket</td></tr>
    <tr><td><code>OT-06</code></td><td>Static Shell with Dynamic Fragments</td><td>A shell for all, small parts for each</td></tr>
    <!-- Failures -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Failures</h3></td>
    <td><code>FA-07</code></td><td>Missing Assets after Deploy</td><td>How a deploy removed files that open pages still needed</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-08</code></td><td>Formulas</td><td>Workers, bandwidth and cost before and after</td></tr>
    <tr><td><code>RF-09</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Worker**: Held for 4 s by a slow phone
- [L1] **File**: A name that contains its own hash
- [L2] **Bucket**: Files without a server
- [L3] **Edge**: A copy near the reader
- [L4] **Bill**: Bytes that you pay once

## Reference shop
Maré's product page, 2.4 MB, 38 files, 9,000 views/s at peak

## Running example
The photo of one red shoe, from a worker process to a file name that never changes
