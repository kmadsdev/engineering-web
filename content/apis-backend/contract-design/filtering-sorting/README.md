<!-- ENG-14.33 | plan | M -->
# Filtering & Sorting
`ENG-14.33` [Backend & APIs](../../README.md) › API Contracts › Contract Design

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A filter in a public API is a promise to be fast on that column for ever, and every combination of filters is another promise. The page goes from one operator in a query string to a search service beside the main database.

**Needs**: [Pagination](../pagination/README.md), [Composite Indexes](../../../data-storage/index-types/composite-indexes/README.md). **Leads to**: [QUERY (Read data with a request body, safe, idempotent; RFC 10008, June 2026)](../../http-methods/query/README.md), [Inverted Indexes](../../../data-storage/index-types/inverted-indexes/README.md), [SQL Injection](../../../security/web-vulnerabilities/sql-injection/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Query Syntax -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Query Syntax</h3></td>
    <td><code>QS-01</code></td><td>Filter Notations</td><td>Brackets, operators and expressions for the same condition</td></tr>
    <tr><td><code>QS-02</code></td><td>Value Types & Time Zones</td><td>What created_at=2026-03-14 means in Tokyo</td></tr>
    <tr><td><code>QS-03</code></td><td>Boolean Operators</td><td>How far to go before the URL becomes a program</td></tr>
    <tr><td><code>QS-04</code></td><td>Parameterized Translation</td><td>How a parsed tree with parameters keeps strangers out of the query</td></tr>
    <!-- Query Performance -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Query Performance</h3></td>
    <td><code>QP-05</code></td><td>Filter & Index Combinations</td><td>What 8 optional filters mean for 255 combinations</td></tr>
    <tr><td><code>QP-06</code></td><td>Filter & Sort Indexes</td><td>Why the order of columns in an index decides</td></tr>
    <tr><td><code>QP-07</code></td><td>Query Cost Limits</td><td>How a cost limit refuses a query before it runs</td></tr>
    <tr><td><code>QP-08</code></td><td>Cursor & Filter Binding</td><td>Why changed filters must make an old cursor invalid</td></tr>
    <!-- Search & Isolation -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Search & Isolation</h3></td>
    <td><code>SI-09</code></td><td>Full-Text Search</td><td>When LIKE ends and a search index starts</td></tr>
    <tr><td><code>SI-10</code></td><td>Search Index Lag</td><td>What a customer sees when search and order disagree</td></tr>
    <tr><td><code>SI-11</code></td><td>Tenant Filters</td><td>Why every filter begins with a condition the caller didn't write</td></tr>
    <tr><td><code>SI-12</code></td><td>Failures</td><td>A misspelled filter that returned everything, a sort without an index</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-13</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-14</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Operator**: gte, in or a colon inside a query string
- [L1] **Parser**: Text to a checked tree of conditions
- [L2] **Predicate**: A condition the database can or can't answer from an index
- [L3] **Plan**: An index range or a full scan, chosen per request
- [L4] **Endpoint**: A list of allowed fields and combinations
- [L5] **Search service**: A second copy of the data that is seconds behind
- [L6] **Promise**: A filter used by 3,000 integrations

## Reference query
GET /v1/orders?status=paid&created_at[gte]=2026-03-01&sort=-total for 40,000,000 orders

## Running example
One customer combines status and total, and the database reads 9 million rows for 20
