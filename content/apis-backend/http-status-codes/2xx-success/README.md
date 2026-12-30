<!-- ENG-14.26 | plan | S -->
# 2xx Success
`ENG-14.26` [Backend & APIs](../../README.md) › API Contracts › HTTP Status Codes

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A 2xx is a promise about a moment, received, created, stored or merely accepted, and clients build on whatever they think it means. The page goes from an empty 204 to an order that was "accepted" and never made.

**Needs**: [Headers](../../http-messages/headers/README.md). **Leads to**: [Long-Running Operations](../../contract-design/long-running-operations/README.md), [Bulk Operations](../../contract-design/bulk-operations/README.md), [4xx Client Errors](../4xx-client-errors/README.md), [1xx Informational](../1xx-informational/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Status Codes -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Status Codes</h3></td>
    <td><code>SC-01</code></td><td>200 vs 201</td><td>What Location and the body of a new order must contain</td></tr>
    <tr><td><code>SC-02</code></td><td>202 Accepted</td><td>What must be durable before you may say it</td></tr>
    <tr><td><code>SC-03</code></td><td>204 & 205</td><td>Why an empty answer breaks clients that always parse JSON</td></tr>
    <tr><td><code>SC-04</code></td><td>206 & 304</td><td>Which codes describe the transfer and not the order</td></tr>
    <!-- Success Semantics -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Success Semantics</h3></td>
    <td><code>SS-05</code></td><td>Errors in 200 Responses</td><td>What monitoring, caches and retries do with a hidden failure</td></tr>
    <tr><td><code>SS-06</code></td><td>Partial Success</td><td>207, 200 with a list or 422, for a batch with one bad item</td></tr>
    <tr><td><code>SS-07</code></td><td>Success Code Changes</td><td>Which client checks for exactly 200, and since when</td></tr>
    <tr><td><code>SS-08</code></td><td>Failures</td><td>A lost queue behind a 202, a cached login page with status 200</td></tr>
    <!-- Reference -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-09</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Code**: Three digits that a client compares with a range
- [L1] **Body**: An object, a link or nothing
- [L2] **Moment**: Received, committed, replicated or finished
- [L3] **Client**: Code that stops worrying from here on
- [L4] **Monitoring**: A dashboard that counts this as good
- [L5] **Contract**: A change from 200 to 202 that breaks integrations

## Reference endpoints
Order created (201), export started (202), address saved (204), batch with one failure (200 or 207)

## Running example
Orchard answers 202 to an order, and its queue loses the message
