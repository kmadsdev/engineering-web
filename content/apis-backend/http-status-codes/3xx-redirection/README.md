<!-- ENG-14.27 | plan | M -->
# 3xx Redirection
`ENG-14.27` [Backend & APIs](../../README.md) › API Contracts › HTTP Status Codes

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A redirect hands the client a new URL and trusts it to do the right thing, which clients disagreed about for 20 years. The page goes from a POST that turns into a GET to a domain move where every cached 301 is a decision you can't take back.

**Needs**: [POST (Create data, not safe, not idempotent)](../../http-methods/post/README.md). **Leads to**: [API Versioning (v1, v2, ...)](../../contract-design/api-versioning/README.md), [HTTP Caching (ETag, Cache-Control)](../../http-messages/http-caching/README.md), [OAuth 2.0 & 2.1](../../../security/authorization/oauth-2-0-2-1/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Redirect Codes -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Redirect Codes</h3></td>
    <td><code>RC-01</code></td><td>Method Preservation</td><td>How 301, 302, 303, 307 and 308 treat a POST, in one table</td></tr>
    <tr><td><code>RC-02</code></td><td>Temporary vs Permanent</td><td>What permanent means to a browser, a crawler and an SDK</td></tr>
    <tr><td><code>RC-03</code></td><td>303 See Other</td><td>How the result of a POST gets an address of its own</td></tr>
    <tr><td><code>RC-04</code></td><td>300 & 304</td><td>Two codes of this class that move nobody</td></tr>
    <!-- Client Behavior -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Client Behavior</h3></td>
    <td><code>CB-05</code></td><td>Location Resolution</td><td>How relative addresses, fragments and wrong schemes are read</td></tr>
    <tr><td><code>CB-06</code></td><td>Cross-Origin Credentials</td><td>Why Authorization must not follow to another origin</td></tr>
    <tr><td><code>CB-07</code></td><td>Redirect Chains & Loops</td><td>What 4 steps cost at 80 ms, and where clients give up</td></tr>
    <!-- Migration & Risk -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Migration & Risk</h3></td>
    <td><code>MR-08</code></td><td>API Host Migration</td><td>Why a redirect breaks some, and what to do instead</td></tr>
    <tr><td><code>MR-09</code></td><td>Cached 301 Recovery</td><td>What is left when a browser has stored a wrong 301</td></tr>
    <tr><td><code>MR-10</code></td><td>Open Redirects</td><td>How your domain lends its good name to a thief</td></tr>
    <tr><td><code>MR-11</code></td><td>Failures</td><td>Payments posted without body, loops between HTTP and HTTPS behind a proxy</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-12</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-13</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Location**: An absolute or relative address
- [L1] **Method**: Kept by 307 and 308, often changed by 301 and 302
- [L2] **Credentials**: Fields a careful client drops at a new origin
- [L3] **Chain**: One round trip more for each step
- [L4] **Browser cache**: A permanent answer that nobody can recall
- [L5] **Search engine**: Rankings that follow the new address
- [L6] **Migration**: Old names that must answer for years

## Reference move
api.orchard.example to api.eu.orchard.example, for clients in 14 HTTP libraries

## Running example
An old client posts an order to the old host and arrives at the new one without its body
