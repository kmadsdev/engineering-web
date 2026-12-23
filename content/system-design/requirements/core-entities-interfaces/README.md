<!-- AD-07.05 | plan | S -->
# Core Entities & Interfaces
`AD-07.05` [System Design](../../README.md) › Design Process › Requirements

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A design is easier to judge by its nouns and calls than by its boxes. The page starts at one identifier printed on a parcel and ends with an interface that survives three changes of the storage behind it.

**Needs**: [Functional Requirements](../functional-requirements/README.md). **Leads to**: [Resource Modeling & Naming](../../../apis-backend/contract-design/resource-modeling-naming/README.md), [Entity-Relationship Modeling](../../../data-storage/relational-modeling/entity-relationship-modeling/README.md), [Entities & Value Objects](../../domain-driven-design/entities-value-objects/README.md), [Aggregates](../../domain-driven-design/aggregates/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Entities -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Entities</h3></td>
    <td><code>ET-01</code></td><td>Identity</td><td>Why an order has an ID and an order line maybe not</td></tr>
    <tr><td><code>ET-02</code></td><td>Data Ownership</td><td>One owner per noun</td></tr>
    <tr><td><code>ET-03</code></td><td>Entity Lifetimes</td><td>A cart lives days, an invoice lives ten years</td></tr>
    <!-- Interfaces -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Interfaces</h3></td>
    <td><code>IN-04</code></td><td>Core API Calls</td><td>The interface that a whole design has to serve</td></tr>
    <tr><td><code>IN-05</code></td><td>Error Results</td><td>What place-order returns when stock is gone</td></tr>
    <tr><td><code>IN-06</code></td><td>Pagination & Limits in Sketches</td><td>Why a list call without a limit is a future outage</td></tr>
    <!-- Failures -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Failures</h3></td>
    <td><code>FA-07</code></td><td>Leaky Schema in an API</td><td>How a database field in a response froze a schema for three years</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-08</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-09</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Identifier**: 8 bytes that everybody can point to
- [L1] **Entity**: A thing with an identity and a life
- [L2] **Relation**: One order, many lines, one payer
- [L3] **Call**: A verb with an input, an output and an error
- [L4] **Contract**: Calls that other teams build on for years

## Reference shop
Maré, 5 entities (Customer, Product, Cart, Order, Shipment) and 6 calls

## Running example
Order 8 412 907, from the cart that creates it to the return that closes it, through every call that touches it
