<!-- ENG-14.13 | plan | S -->
# Content Negotiation
`ENG-14.13` [Backend & APIs](../../README.md) › API Contracts › HTTP Messages

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

The client lists what it can read with weights, and the server picks one and says what it looked at. The page goes from a q value of 0.8 to a shared cache that serves the wrong language to a whole country.

**Needs**: [Headers](../headers/README.md). **Leads to**: [HTTP Caching (ETag, Cache-Control)](../http-caching/README.md), [Response Compression (gzip, Brotli, zstd)](../response-compression/README.md), [API Versioning (v1, v2, ...)](../../contract-design/api-versioning/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Selection -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Selection</h3></td>
    <td><code>SE-01</code></td><td>Accept & Quality Values</td><td>How specific ranges beat wide ones, with one list worked out</td></tr>
    <tr><td><code>SE-02</code></td><td>Language & Encoding</td><td>What the same rules do for translations and compression</td></tr>
    <tr><td><code>SE-03</code></td><td>406 & 415</td><td>When to send 406, when to send JSON anyway, and why 415 is the other side</td></tr>
    <!-- Consequences -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Consequences</h3></td>
    <td><code>CO-04</code></td><td>Vary</td><td>How one word splits a cache entry, and why User-Agent splits it into thousands</td></tr>
    <tr><td><code>CO-05</code></td><td>Vendor Media Types</td><td>What GitHub puts into Accept instead of into the URL</td></tr>
    <tr><td><code>CO-06</code></td><td>Accept vs File Extension</td><td>Why /invoice.pdf is easier to share and harder to extend</td></tr>
    <tr><td><code>CO-07</code></td><td>Failures</td><td>CSV sent to everybody from a cache, */* read as XML</td></tr>
    <!-- Reference -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-08</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Weight**: A q value from 0 to 1 with three decimals
- [L1] **Range**: A media type with stars, such as text/*
- [L2] **Selection**: The rule that picks one form for this client
- [L3] **Vary**: The list of request fields that changed the answer
- [L4] **Shared cache**: One stored answer per combination of those fields
- [L5] **Contract**: A vendor media type that carries a version for years

## Reference URL
/v1/orders/ord_7Q2M9KX4 as application/json, text/csv and application/pdf

## Running example
A browser, a spreadsheet and a script ask for the same invoice
