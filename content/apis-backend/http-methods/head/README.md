<!-- ENG-14.22 | plan | S -->
# HEAD (Like GET, but no response body)
`ENG-14.22` [Backend & APIs](../../README.md) › API Contracts › HTTP Methods

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

HEAD asks for the headers a GET would have had, which is cheap for a file and as expensive as the GET for a computed answer. The page goes from a Content-Length with nothing behind it to download tools and link checkers.

**Needs**: [GET (Retrieve data, safe, idempotent)](../get/README.md). **Leads to**: [Range & Chunked Transfers](../../http-messages/range-chunked-transfers/README.md), [Object Storage (S3)](../../../data-storage/files-blocks-objects/object-storage/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Response Semantics -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Response Semantics</h3></td>
    <td><code>RS-01</code></td><td>Header Parity with GET</td><td>Which fields may be left out, and how a client knows not to wait</td></tr>
    <tr><td><code>RS-02</code></td><td>Computation Cost</td><td>Why HEAD on a list runs the query and HEAD on a file doesn't</td></tr>
    <tr><td><code>RS-03</code></td><td>Framework Defaults</td><td>What a server sends when you only wrote the GET handler</td></tr>
    <!-- Production -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Production</h3></td>
    <td><code>PR-04</code></td><td>Download Probing</td><td>What size, ETag and Accept-Ranges decide in one round trip</td></tr>
    <tr><td><code>PR-05</code></td><td>HEAD vs One-Byte Range</td><td>What to ask when a server refuses HEAD with 405</td></tr>
    <tr><td><code>PR-06</code></td><td>Existence Checks</td><td>Why checking first and then creating is a race</td></tr>
    <tr><td><code>PR-07</code></td><td>Failures</td><td>A health check that passed while GET failed, lengths that differ from GET</td></tr>
    <!-- Reference -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-08</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Length**: A number about bytes that don't follow
- [L1] **Parser**: A client that must know not to wait for them
- [L2] **Handler**: Work that may be done only to be thrown away
- [L3] **Object store**: Size and hash that were stored beforehand
- [L4] **Tooling**: Download managers, link checkers and uptime monitors

## Reference endpoint
HEAD on the 1,000,000,000-byte export and on a list of 100 orders

## Running example
A download tool asks for size, validator and range support before it opens 8 connections
