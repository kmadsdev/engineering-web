<!-- AD-07.50 | plan | S -->
# API Composition
`AD-07.50` [System Design](../../README.md) › Service Boundaries › Microservice Patterns

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

The order page needs data from five services, so someone has to call them and put the pieces together. The page starts with one missing product name and ends at the query, "last month's orders over 100 from Porto", that no composition can answer.

**Needs**: [Database per Service](../database-per-service/README.md). **Leads to**: [CQRS](../../event-patterns/cqrs/README.md), [Gateway Aggregation](../../../apis-backend/api-gateway/gateway-aggregation/README.md), [Backend for Frontend (BFF)](../../../apis-backend/api-gateway/backend-for-frontend/README.md), [N+1 Queries](../../../data-storage/query-performance/n-plus-1-queries/README.md), [GraphQL](../../../apis-backend/request-response-styles/graphql/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- In-Memory Join -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>In-Memory Join</h3></td>
    <td><code>MJ-01</code></td><td>Call Dependency Graph</td><td>Drawing two rounds of calls instead of five</td></tr>
    <tr><td><code>MJ-02</code></td><td>Batched Lookups</td><td>The N+1 problem with a network in the middle</td></tr>
    <tr><td><code>MJ-03</code></td><td>Tail Latency of Parallel Calls</td><td>Five calls with 1 % each, computed</td></tr>
    <!-- Partial Results -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Partial Results</h3></td>
    <td><code>PR-04</code></td><td>Optional Fragments</td><td>Which parts may be absent and what the screen says</td></tr>
    <tr><td><code>PR-05</code></td><td>Inconsistent Snapshots</td><td>An order that is paid here and unpaid there</td></tr>
    <!-- Limits -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Limits</h3></td>
    <td><code>LI-06</code></td><td>Cross-Service Filter & Sort</td><td>The query that needs all rows of two services</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-07</code></td><td>Code Lab</td><td>Compose five fake services with deadlines</td></tr>
    <tr><td><code>RF-08</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Piece**: A product name behind another API
- [L1] **Batch**: 40 IDs in one call instead of 40 calls
- [L2] **Composer**: Calls, waits, joins in memory
- [L3] **Slow piece**: The page is as late as the latest
- [L4] **Limit**: A filter over data that you don't have

## Reference page
Maré's order page, 5 services, p50 of 12 ms and p99 of 90 ms each

## Running example
The page of order 8 412 907, put together from five answers, one of which doesn't come
