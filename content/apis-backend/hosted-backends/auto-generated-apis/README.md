<!-- ENG-14.70 | plan | M -->
# Auto-Generated APIs (PostgREST, Hasura)
`ENG-14.70` [Backend & APIs](../../README.md) › Server-Side Engineering › Hosted Backends

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A generic server reads the catalog of a database and offers every table as an endpoint, with the database's own rules as the only guard. The page goes from one URL that becomes one SQL statement to a product whose table names have become a public promise.

**Needs**: [REST](../../request-response-styles/rest/README.md), [PostgreSQL](../../../data-storage/relational-engines/postgresql/README.md). **Leads to**: [Backend as a Service (Supabase, Firebase)](../backend-as-a-service/README.md), [GraphQL](../../request-response-styles/graphql/README.md), [Broken Access Control](../../../security/web-vulnerabilities/broken-access-control/README.md), [Views & Materialized Views](../../../data-storage/sql/views-materialized-views/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Query Translation -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Query Translation</h3></td>
    <td><code>QT-01</code></td><td>Schema Introspection</td><td>What the server learns from tables, keys and views</td></tr>
    <tr><td><code>QT-02</code></td><td>URL-to-SQL Translation</td><td>The request for paid orders and the SQL it becomes</td></tr>
    <tr><td><code>QT-03</code></td><td>JSON Aggregation</td><td>Why nested items need no second query</td></tr>
    <tr><td><code>QT-04</code></td><td>GraphQL-to-SQL Compilation</td><td>How Hasura compiles a tree instead of calling resolvers</td></tr>
    <!-- Access Control -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Access Control</h3></td>
    <td><code>AC-05</code></td><td>Token-to-Role Mapping</td><td>How the claim in a token becomes the user of a transaction</td></tr>
    <tr><td><code>AC-06</code></td><td>Row-Level Security</td><td>What the added condition does to the plan of a list</td></tr>
    <tr><td><code>AC-07</code></td><td>Column Privileges & Computed Fields</td><td>How to hide a margin that lies in the same table</td></tr>
    <tr><td><code>AC-08</code></td><td>Query Limits</td><td>What stops a stranger from joining everything</td></tr>
    <!-- Limits & Evolution -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Limits & Evolution</h3></td>
    <td><code>LE-09</code></td><td>Business Logic Placement</td><td>Functions, triggers or a server beside it, for "capture this payment"</td></tr>
    <tr><td><code>LE-10</code></td><td>Views as Contracts</td><td>How to rename a column without breaking a client</td></tr>
    <tr><td><code>LE-11</code></td><td>Schema Cache Reload</td><td>Why a new column doesn't appear until someone tells the server</td></tr>
    <tr><td><code>LE-12</code></td><td>Generated vs Handwritten APIs</td><td>A decision by clients, rules and years</td></tr>
    <tr><td><code>LE-13</code></td><td>Failures</td><td>A table without a policy, a filter without an index, open introspection</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-14</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-15</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Catalog row**: A table description that the server reads at start
- [L1] **Request**: A URL or query that is translated, not handled
- [L2] **Statement**: One SQL text that returns finished JSON
- [L3] **Role**: A database user chosen from a token
- [L4] **Policy**: A condition the database adds to every query
- [L5] **Schema**: Tables that are now an interface
- [L6] **Product**: A start in days, and an exit that must be planned

## Reference database
orders, items and customers in PostgreSQL behind PostgREST and Hasura, 25 orders per page

## Running example
A URL asks for paid orders with their items and becomes a single statement
