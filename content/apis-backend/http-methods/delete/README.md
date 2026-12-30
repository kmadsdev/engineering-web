<!-- ENG-14.21 | plan | S -->
# DELETE (Remove data, idempotent)
`ENG-14.21` [Backend & APIs](../../README.md) › API Contracts › HTTP Methods

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

DELETE removes the link between a URL and a resource, which says little about the bytes in the database, the backups and the search index. The page goes from the second request for the same order to a legal duty to keep an invoice that a customer wants erased.

**Needs**: [REST](../../request-response-styles/rest/README.md). **Leads to**: [Right to Erasure](../../../security/privacy/right-to-erasure/README.md), [Bulk Operations](../../contract-design/bulk-operations/README.md), [Audit Trails](../../correctness-patterns/audit-trails/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Request Semantics -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Request Semantics</h3></td>
    <td><code>RS-01</code></td><td>204, 200 & 202</td><td>What each says about when the order is gone</td></tr>
    <tr><td><code>RS-02</code></td><td>Repeated DELETE</td><td>404 or 204, and what a retrying client should conclude</td></tr>
    <tr><td><code>RS-03</code></td><td>Delayed DELETE</td><td>How a delayed repeat removes something created again under the same name</td></tr>
    <!-- Data Removal -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Data Removal</h3></td>
    <td><code>DR-04</code></td><td>Soft Delete</td><td>What deleted_at does to every query and every unique index</td></tr>
    <tr><td><code>DR-05</code></td><td>Cascades & References</td><td>Cascade, refuse or orphan, for an order with an invoice</td></tr>
    <tr><td><code>DR-06</code></td><td>Residual Copies</td><td>Which five places still have the order after a 204</td></tr>
    <tr><td><code>DR-07</code></td><td>Undo Window</td><td>How long a deletion can be taken back, and who pays for the storage</td></tr>
    <!-- Risk & Compliance -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Risk & Compliance</h3></td>
    <td><code>RC-08</code></td><td>Collection Deletes</td><td>Why DELETE /v1/orders with a lost filter must not work</td></tr>
    <tr><td><code>RC-09</code></td><td>Retention vs Erasure</td><td>How an invoice survives while the person in it disappears</td></tr>
    <tr><td><code>RC-10</code></td><td>Failures</td><td>An empty variable in the path, a cascade that reached too far</td></tr>
    <!-- Reference -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-11</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Mapping**: A URL that leads nowhere from now on
- [L1] **Row**: A deleted_at column or a real removal
- [L2] **Children**: Items, files and events that belong to it
- [L3] **Second request**: A repeat that finds nothing
- [L4] **Copies**: Replicas, caches, search indexes and backups
- [L5] **Law**: What must be erased, and what must be kept for years

## Reference endpoint
DELETE /v1/orders/{id} for drafts, and an archive for everything already paid

## Running example
A client deletes a draft, times out, deletes it again and gets a 404
