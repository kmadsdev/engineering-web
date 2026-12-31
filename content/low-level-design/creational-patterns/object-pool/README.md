<!-- HP-05.43 | plan | S -->
# Object Pool
`HP-05.43` [Low-Level Design](../../README.md) › Design Patterns › Creational Patterns

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A pool trades memory and care for the cost of creation. The page goes from a free list inside unused memory to 20 database connections that decide how much a service can do.

**Needs**: [Semaphores](../../synchronization-primitives/semaphores/README.md). **Leads to**: [Thread Pool Pattern](../../concurrency-patterns/thread-pool-pattern/README.md), [Flyweight](../../structural-patterns/flyweight/README.md), [Deadlock](../../concurrency-challenges/deadlock/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Pooling Candidates -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Pooling Candidates</h3></td>
    <td><code>PC-01</code></td><td>Creation Cost</td><td>40 ms for a TLS connection, 20 ns for an object, so most pools are a loss</td></tr>
    <tr><td><code>PC-02</code></td><td>sync.Pool</td><td>A pool that is allowed to forget</td></tr>
    <tr><td><code>PC-03</code></td><td>Buffer Pools</td><td>How one large request keeps 64 MB alive</td></tr>
    <!-- Checkout -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Checkout</h3></td>
    <td><code>CH-04</code></td><td>Connection Pool Throughput</td><td>Why 20 connections allow 400 queries per second</td></tr>
    <tr><td><code>CH-05</code></td><td>LIFO vs FIFO Checkout</td><td>Why handing out the warmest object lets the pool shrink</td></tr>
    <tr><td><code>CH-06</code></td><td>Checkout Timeout</td><td>Why the wait limit must be shorter than the caller's patience</td></tr>
    <!-- Return & Validation -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Return & Validation</h3></td>
    <td><code>RV-07</code></td><td>Dirty Connections</td><td>What an open transaction does to the next borrower</td></tr>
    <tr><td><code>RV-08</code></td><td>Connection Leaks</td><td>How a leak of one per hour stops a service on Tuesday</td></tr>
    <tr><td><code>RV-09</code></td><td>Idle Connection Failure</td><td>Why a firewall makes the first query of the morning fail</td></tr>
    <tr><td><code>RV-10</code></td><td>Nested Checkout Deadlock</td><td>How a pool deadlocks with itself</td></tr>
    <!-- Database Side -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Database Side</h3></td>
    <td><code>DS-11</code></td><td>Connection Limits</td><td>Why 6,000 connections to one database are too many</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-12</code></td><td>Pool Sizing Formula</td><td>Little's law with worked numbers</td></tr>
    <tr><td><code>RF-13</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Free list**: The next pointer lives inside the unused object
- [L1] **Object**: Reset, checked, handed out again
- [L2] **Pool**: A bounded set with a queue in front
- [L3] **Service**: The place where overload becomes visible
- [L4] **Database**: 300 services times 20 connections

## Reference pool
20 PostgreSQL connections with a wait limit of 1 s, shared by 200 request threads

## Running example
Request 21 arrives while all 20 connections are busy with 50 ms queries
