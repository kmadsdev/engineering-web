<!-- HP-05.35 | plan | S -->
# Command-Query Separation
`HP-05.35` [Low-Level Design](../../README.md) › Design Principles › Coupling & Cohesion

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

If asking is free of effects, you can ask twice, cache, log and retry. The page goes from pop() in a stack to HTTP methods, where the same rule decides what a proxy may repeat.

**Leads to**: [Command](../../behavioral-patterns/command/README.md), [CQRS](../../../system-design/event-patterns/cqrs/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Query Purity -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Query Purity</h3></td>
    <td><code>QP-01</code></td><td>Repeatable Queries</td><td>The one test for a query</td></tr>
    <tr><td><code>QP-02</code></td><td>Hidden Side Effects</td><td>Lazy loading, counters and caches inside a getter</td></tr>
    <tr><td><code>QP-03</code></td><td>Observable State</td><td>Whether a cache fill counts as a change</td></tr>
    <!-- Combined Operations -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Combined Operations</h3></td>
    <td><code>CO-04</code></td><td>Atomic pop</td><td>Why a separate peek and remove loses items with 8 threads</td></tr>
    <tr><td><code>CO-05</code></td><td>Compare-and-Swap & INSERT RETURNING</td><td>Useful operations that answer and change at once</td></tr>
    <tr><td><code>CO-06</code></td><td>Command Return Values</td><td>How to return an id or an error without breaking the idea</td></tr>
    <!-- HTTP Semantics -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>HTTP Semantics</h3></td>
    <td><code>HS-07</code></td><td>Google Web Accelerator</td><td>How prefetching followed delete links in 2005</td></tr>
    <tr><td><code>HS-08</code></td><td>Safe & Idempotent Methods</td><td>How HTTP writes this rule down</td></tr>
    <tr><td><code>HS-09</code></td><td>CQS vs CQRS</td><td>One principle for methods, another for data stores</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-10</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-11</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Store**: The instruction that makes a call a command
- [L1] **Method**: Returns a value or changes something
- [L2] **Test**: Calling a query twice gives one answer
- [L3] **Protocol**: GET may be repeated, POST may not
- [L4] **System**: Reads and writes that scale on their own

## Reference class
A queue with size, peek, push and pop, used by 1 thread and then by 8

## Running example
A crawler follows a link to /delete?id=7, because GET was a command
