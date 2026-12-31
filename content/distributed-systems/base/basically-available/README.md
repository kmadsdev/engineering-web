<!-- AD-08.25 | plan | S -->
# Basically Available
`AD-08.25` [Distributed Systems](../../README.md) › Replica Consistency › BASE

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

One shard of 16 is down. Refusing everybody is simple and wrong for 94 % of the users. The page follows one checkout through a partial outage and shows what a partial or late answer has to tell the reader.

**Needs**: [CAP Theorem](../../fundamental-limits/cap-theorem/README.md). **Leads to**: [Graceful Degradation](../../../reliability-performance/resilience-patterns/graceful-degradation/README.md), [Eventual Consistency](../eventual-consistency/README.md), [Static Stability](../../../reliability-performance/resilience-patterns/static-stability/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Partial Availability -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Partial Availability</h3></td>
    <td><code>PA-01</code></td><td>Uncertain Yes</td><td>What a confirmation is worth while one of 16 shards is silent</td></tr>
    <tr><td><code>PA-02</code></td><td>Origin of the Term (BASE)</td><td>What the 1997 and 2008 papers meant by it</td></tr>
    <!-- Degraded Writes -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Degraded Writes</h3></td>
    <td><code>DW-03</code></td><td>Deferred Validation</td><td>How an order waits for stock it couldn't read</td></tr>
    <tr><td><code>DW-04</code></td><td>Cost of Overselling</td><td>Refunds against 10 minutes without sales, in money</td></tr>
    <tr><td><code>DW-05</code></td><td>Reservation vs Apology</td><td>When to hold the stock first, and when to sell and say sorry</td></tr>
    <tr><td><code>DW-06</code></td><td>Hard-Limit Operations</td><td>Withdrawals, medicine and seats that exist once</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-07</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-08</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Key**: One row that can't be reached
- [L1] **Shard**: 6.25 % of the customers
- [L2] **Request**: An answer that says what's missing
- [L3] **Service**: Functions that continue without the lost part
- [L4] **Business**: Orders taken now and checked later

## Reference shop
REF-SHOP on the strongest evening of a week, 46 orders/s = 2,800/min (30/s on an ordinary evening, 116/s on the yearly peak) on 16 shards by customer, one shard down for 10 minutes = 1,750 orders

## Running example
A checkout accepts the order for cart 42 while the loyalty points can't be read
