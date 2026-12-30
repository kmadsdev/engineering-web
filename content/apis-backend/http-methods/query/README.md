<!-- ENG-14.24 | plan | M -->
# QUERY (Read data with a request body, safe, idempotent; RFC 10008, June 2026)
`ENG-14.24` [Backend & APIs](../../README.md) › API Contracts › HTTP Methods

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

For 30 years a large read had to choose between a URL that was too long and a POST that nobody could cache or repeat. The page goes from the body that becomes part of a cache key to the slow path of a new method through proxies, SDKs and firewalls.

**Needs**: [GET (Retrieve data, safe, idempotent)](../get/README.md), [POST (Create data, not safe, not idempotent)](../post/README.md). **Leads to**: [Filtering & Sorting](../../contract-design/filtering-sorting/README.md), [HTTP Caching (ETag, Cache-Control)](../../http-messages/http-caching/README.md), [Edge Cache Keys & Purging](../../../networking/proxies-cdns/edge-cache-keys-purging/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Motivation & Format -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Motivation & Format</h3></td>
    <td><code>MF-01</code></td><td>Large Filters</td><td>Which limits it meets in a URL, box by box</td></tr>
    <tr><td><code>MF-02</code></td><td>POST for Reads</td><td>Retry, cache and prefetch, all lost for a read</td></tr>
    <tr><td><code>MF-03</code></td><td>Request & Response Format</td><td>Request, media type and answer for 400 customers, byte by byte</td></tr>
    <!-- Semantics -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Semantics</h3></td>
    <td><code>SE-04</code></td><td>Body in the Cache Key</td><td>How two equal questions with different spaces can share an answer</td></tr>
    <tr><td><code>SE-05</code></td><td>Location & Content-Location</td><td>How a question or its result gets a URL for later</td></tr>
    <tr><td><code>SE-06</code></td><td>Accept-Query</td><td>How a server lists the query formats it understands</td></tr>
    <tr><td><code>SE-07</code></td><td>Conditional QUERY</td><td>What an ETag means for an answer that has no fixed URL</td></tr>
    <tr><td><code>SE-08</code></td><td>Error Codes</td><td>400, 415 or 422 for a question that can't be read or can't be run</td></tr>
    <tr><td><code>SE-09</code></td><td>Preflight & HTML Forms</td><td>Why a browser asks first, and HTML can't send it</td></tr>
    <!-- Adoption -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Adoption</h3></td>
    <td><code>AO-10</code></td><td>Intermediary Support</td><td>What nine kinds of box do with a method they don't know</td></tr>
    <tr><td><code>AO-11</code></td><td>POST Fallback</td><td>How to add it without breaking a client from 2016</td></tr>
    <tr><td><code>AO-12</code></td><td>QUERY vs GET vs GraphQL</td><td>Which question belongs in which form</td></tr>
    <tr><td><code>AO-13</code></td><td>Failures</td><td>Firewalls that answer 405 or 501, caches that ignore the body</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-14</code></td><td>Standardization Timeline</td><td>How the idea changed names and rules until June 2026</td></tr>
    <tr><td><code>RF-15</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-16</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Method token**: Five letters that an old proxy has never seen
- [L1] **Request content**: The question itself, with a media type
- [L2] **Cache key**: A key that includes the bytes of the body
- [L3] **Stored result**: A URL that can be read again with GET
- [L4] **Client & SDK**: A fallback for servers that don't know the method
- [L5] **Rollout**: Proxies, firewalls and frameworks that adopt it one by one

## Reference endpoint
QUERY /v1/orders with a 9 kB filter over 400 customer ids

## Running example
A report asks for the unpaid orders of 400 customers, twice in one minute
