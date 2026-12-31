<!-- AD-08.56 | plan | S -->
# Tunable Consistency
`AD-08.56` [Distributed Systems](../../README.md) › Replication › Replication Mechanics

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

The same table can answer after one copy or after four, and the application chooses in each request. The choice is made by people who read only the name of the constant. The page translates each level into copies, milliseconds and tolerated failures, then picks levels for five queries of a shop.

**Needs**: [Quorums (R + W > N)](../quorums/README.md). **Leads to**: [Leaderless Replication (Dynamo-Style)](../../replication-topologies/leaderless-replication/README.md), [PACELC](../../fundamental-limits/pacelc/README.md), [Wide-Column Stores (Cassandra, Bigtable)](../../../data-storage/database-families/wide-column-stores/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Consistency Levels -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Consistency Levels</h3></td>
    <td><code>CL-01</code></td><td>Cassandra Consistency Levels</td><td>Copies, milliseconds and losses allowed, for 3 + 3 copies</td></tr>
    <tr><td><code>CL-02</code></td><td>Read-Write Level Pairs</td><td>Why a strong read after a weak write is still weak</td></tr>
    <tr><td><code>CL-03</code></td><td>QUORUM vs LOCAL_QUORUM</td><td>4 of 6 copies, and 90 ms that nobody ordered</td></tr>
    <tr><td><code>CL-04</code></td><td>Level per Query</td><td>Cart, stock, login, feed and report, each with a level</td></tr>
    <!-- Pitfalls -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Pitfalls</h3></td>
    <td><code>PI-05</code></td><td>Downgrading Retries</td><td>How a retry with less consistency hides an outage</td></tr>
    <tr><td><code>PI-06</code></td><td>Driver Defaults</td><td>Which level you use when you chose none</td></tr>
    <tr><td><code>PI-07</code></td><td>Equivalent Settings in Other Databases</td><td>MongoDB, DynamoDB and Cosmos DB, translated</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-08</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-09</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Constant**: ONE, QUORUM or ALL in one request
- [L1] **Count**: How many copies must answer
- [L2] **Place**: Which data center they may be in
- [L3] **Query**: One pair of read and write levels
- [L4] **Codebase**: Hundreds of queries with one wrong default

## Reference keyspace
3 copies in Virginia and 3 in Frankfurt, 0.6 ms inside a region, 90 ms between them

## Running example
Reading cart 42, stock of item 9 and yesterday's report with three different levels
