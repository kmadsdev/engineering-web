<!-- HP-05.82 | plan | M -->
# Reactive Streams
`HP-05.82` [Low-Level Design](../../README.md) › Concurrency & Multithreading › Execution Models

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

The consumer asks for n elements and never gets more, and everything else follows from that. The page goes from a counter of open requests to TCP connections that slow a database down.

**Needs**: [Observer](../../behavioral-patterns/observer/README.md), [Futures & Async/Await](../futures-async-await/README.md). **Leads to**: [Producer-Consumer Pattern](../../concurrency-patterns/producer-consumer-pattern/README.md), [Backpressure](../../../reliability-performance/resilience-patterns/backpressure/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Reactive Streams Specification -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Reactive Streams Specification</h3></td>
    <td><code>RS-01</code></td><td>Publisher, Subscriber, Subscription & Processor</td><td>Four interfaces, seven methods and the 43 rules behind them</td></tr>
    <tr><td><code>RS-02</code></td><td>request(n) Demand</td><td>How demand travels up and adds up</td></tr>
    <tr><td><code>RS-03</code></td><td>Serial Signals</td><td>Why signals are serial and who must make sure</td></tr>
    <tr><td><code>RS-04</code></td><td>Reentrant request Calls</td><td>How a correct publisher avoids a stack overflow</td></tr>
    <!-- Rate Mismatch -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Rate Mismatch</h3></td>
    <td><code>RM-05</code></td><td>Demand vs No Demand</td><td>What fills up, and when, at 80,000 rows per second against 5,000</td></tr>
    <tr><td><code>RM-06</code></td><td>Overflow Strategies</td><td>Buffer, drop, keep latest or fail when the source can't wait</td></tr>
    <tr><td><code>RM-07</code></td><td>Prefetch & Replenishment</td><td>Why operators ask for 256 and refill at 75 %</td></tr>
    <!-- Operators -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Operators</h3></td>
    <td><code>OP-08</code></td><td>map vs flatMap</td><td>Merging inner streams under one demand</td></tr>
    <tr><td><code>OP-09</code></td><td>Drain Loop</td><td>The counter trick that serializes emissions</td></tr>
    <tr><td><code>OP-10</code></td><td>Hot vs Cold Publishers</td><td>Whether a second subscriber gets the beginning</td></tr>
    <tr><td><code>OP-11</code></td><td>subscribeOn & publishOn</td><td>subscribeOn and publishOn</td></tr>
    <!-- Operational Concerns -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Operational Concerns</h3></td>
    <td><code>OC-12</code></td><td>Assembly-Time Stack Traces</td><td>Why debugging needs assembly traces</td></tr>
    <tr><td><code>OC-13</code></td><td>Blocking Calls in Operators</td><td>How it stops a pool of 8 threads</td></tr>
    <tr><td><code>OC-14</code></td><td>End-to-End Demand</td><td>Databases and sockets that carry it on, and those that don't</td></tr>
    <tr><td><code>OC-15</code></td><td>Reactive Code vs Virtual Threads</td><td>What is left for reactive code when blocking is cheap</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-16</code></td><td>Demand Lab</td><td>A publisher and a slow subscriber on java.util.concurrent.Flow</td></tr>
    <tr><td><code>RF-17</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-18</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Counter**: How many elements the reader still wants
- [L1] **Signal**: next, error or complete, never two at once
- [L2] **Operator**: A stage with its own small buffer
- [L3] **Pipeline**: Demand flows up, data flows down
- [L4] **Network**: HTTP/2 windows and TCP as the same idea

## Reference stream
1 million rows from a database at 80,000 per second to a client that takes 5,000

## Running example
Row 5,001 is ready, and nobody has asked for it
