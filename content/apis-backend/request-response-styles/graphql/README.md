<!-- ENG-14.03 | plan | M -->
# GraphQL
`ENG-14.03` [Backend & APIs](../../README.md) › API Contracts › Request-Response Styles

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A GraphQL request is a query that the server parses, validates and runs field by field against a typed graph. The page goes from one resolver call to a shared graph of many teams, where the hard questions are cost, access and who may delete a field.

**Needs**: [REST](../rest/README.md). **Leads to**: [N+1 Queries](../../../data-storage/query-performance/n-plus-1-queries/README.md), [Gateway Aggregation](../../api-gateway/gateway-aggregation/README.md), [Pagination](../../contract-design/pagination/README.md), [Auto-Generated APIs (PostgREST, Hasura)](../../hosted-backends/auto-generated-apis/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Query Execution -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Query Execution</h3></td>
    <td><code>QE-01</code></td><td>Parsing & Validation</td><td>What the parser and the validator reject before any resolver runs</td></tr>
    <tr><td><code>QE-02</code></td><td>Resolvers</td><td>Who computes each field, in which order and with which parent</td></tr>
    <tr><td><code>QE-03</code></td><td>DataLoader Batching</td><td>How 1 + 1 + 25 + 75 reads become 4</td></tr>
    <tr><td><code>QE-04</code></td><td>Null Propagation & Partial Results</td><td>How one failed non-null field erases its parent, with status 200</td></tr>
    <!-- Schema Design -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Schema Design</h3></td>
    <td><code>SD-05</code></td><td>Types, Interfaces & Unions</td><td>How a failed payment becomes a type instead of an error string</td></tr>
    <tr><td><code>SD-06</code></td><td>Connections & Cursors</td><td>Why a list needs edges, nodes and pageInfo</td></tr>
    <tr><td><code>SD-07</code></td><td>Mutations</td><td>Why top-level mutations run one after the other and their fields don't</td></tr>
    <tr><td><code>SD-08</code></td><td>Field Deprecation & Usage</td><td>How usage per field decides when a field can go</td></tr>
    <!-- Query Control -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Query Control</h3></td>
    <td><code>QC-09</code></td><td>Query Cost & Depth Limits</td><td>How 5 levels of 25 items reach 9.8 million leaves</td></tr>
    <tr><td><code>QC-10</code></td><td>Persisted Queries</td><td>Why your own app should send a hash instead of a query</td></tr>
    <tr><td><code>QC-11</code></td><td>Field-Level Authorization</td><td>Where a permission check belongs when every path leads to the order</td></tr>
    <tr><td><code>QC-12</code></td><td>Response Caching</td><td>What replaces HTTP caching for one endpoint that takes POST</td></tr>
    <!-- Organization Scale -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Organization Scale</h3></td>
    <td><code>OS-13</code></td><td>Subscriptions</td><td>How a query becomes a stream, and who holds the connection</td></tr>
    <tr><td><code>OS-14</code></td><td>Federation</td><td>How a gateway plans one query over the graphs of several teams</td></tr>
    <tr><td><code>OS-15</code></td><td>GraphQL vs REST</td><td>Measured on one screen by requests, bytes and server work</td></tr>
    <tr><td><code>OS-16</code></td><td>Failures</td><td>Introspection left open, aliases that passed the rate limit, slow fields nobody owned</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-17</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-18</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Token**: A name and a brace in the query text
- [L1] **Field**: One resolver call that returns one value
- [L2] **Query tree**: A document checked against the schema before anything runs
- [L3] **Batch**: Hundreds of resolver calls merged into a few database reads
- [L4] **Endpoint**: One URL and mostly POST, which hides the operation from caches and logs
- [L5] **Client**: A normalized store that updates every screen from one answer
- [L6] **Federated graph**: Many teams behind one schema

## Reference schema
Orchard as a graph with Customer, Order, Item and Product, one endpoint and 25 orders per page

## Running example
One screen asks for a customer, 25 orders and the product of every item in a single request
