<!-- ENG-14.30 | plan | S -->
# Problem Details (RFC 9457)
`ENG-14.30` [Backend & APIs](../../README.md) › API Contracts › HTTP Status Codes

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A status code has three digits, and a declined card needs a type, a reason, a field and an id for support. The page goes from five standard members to an error catalog that 12,000 integrations have branched on.

**Needs**: [4xx Client Errors](../4xx-client-errors/README.md). **Leads to**: [SDK Design & Generation](../../developer-facing-apis/sdk-design-generation/README.md), [API Docs (OpenAPI, Swagger)](../../contract-design/api-docs/README.md), [Correlation IDs](../../../reliability-performance/monitoring-practice/correlation-ids/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Problem Object -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Problem Object</h3></td>
    <td><code>PO-01</code></td><td>Standard Members</td><td>Which one is for the program and which for the person</td></tr>
    <tr><td><code>PO-02</code></td><td>Problem Type URI</td><td>Why the URI must not change even if its page moves</td></tr>
    <tr><td><code>PO-03</code></td><td>Extension Members</td><td>How two wrong fields are named with JSON Pointers</td></tr>
    <tr><td><code>PO-04</code></td><td>Status Mismatch</td><td>What to believe when the body and the line disagree</td></tr>
    <!-- Adoption -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Adoption</h3></td>
    <td><code>AO-05</code></td><td>Error Message Parsing</td><td>How a corrected typo in detail broke an integration</td></tr>
    <tr><td><code>AO-06</code></td><td>Sensitive Details</td><td>Which details help an attacker more than a developer</td></tr>
    <tr><td><code>AO-07</code></td><td>Legacy Format Migration</td><td>How to add the new body for clients that never sent Accept</td></tr>
    <tr><td><code>AO-08</code></td><td>Error Catalog</td><td>Who may add a type, and why retryable belongs in it</td></tr>
    <tr><td><code>AO-09</code></td><td>Public Error Formats</td><td>Stripe, Google and GitHub errors beside RFC 9457</td></tr>
    <!-- Reference -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-10</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Member**: type, title, status, detail and instance
- [L1] **Type URI**: A name for this kind of problem that never changes
- [L2] **Extension**: Your own fields, such as the list of wrong inputs
- [L3] **SDK**: A class that carries them to the developer
- [L4] **Support**: One id that finds the request in the logs
- [L5] **Catalog**: A public list of problems with owners

## Reference error
422 for an order with quantity 0, as application/problem+json

## Running example
Order ord_7Q2M9KX4 fails on two fields, and the SDK shows both to the clerk
