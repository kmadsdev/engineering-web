<!-- NW-13.18 | plan | M -->
# Cold Starts
`NW-13.18` [Cloud](../../README.md) › Cloud Services › Compute

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A cold start is a boot, a download and an initialization that a user happens to wait for. The page takes one start apart, from the creation of a microVM to the class loader and the first TLS handshake, and ends at the share of customers who meet it and at what it costs to make that share zero.

**Needs**: [Functions (Lambda, Cloud Run Functions)](../functions/README.md), [MicroVMs](../../../operating-systems-virtualization/machine-virtualization/microvms/README.md), [Tail Latency (p95, p99)](../../../reliability-performance/performance-laws/tail-latency/README.md). **Leads to**: [Isolates vs Containers at the Edge](../../cloud-internals/isolates-vs-containers-at-the-edge/README.md), [Autoscaling Groups](../autoscaling-groups/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Cold Start Phases -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Cold Start Phases</h3></td>
    <td><code>CS-01</code></td><td>Cold Start Timeline</td><td>Every phase in milliseconds, and who can change it</td></tr>
    <tr><td><code>CS-02</code></td><td>Block-Level Image Loading</td><td>How block sharing and lazy reads hide the size of an image</td></tr>
    <tr><td><code>CS-03</code></td><td>Import Time</td><td>Why 40 packages cost more than the code that uses them</td></tr>
    <tr><td><code>CS-04</code></td><td>JIT Warm-Up & Connection Setup</td><td>Just-in-time compilers, pools and DNS after the start</td></tr>
    <!-- Cold Start Frequency -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Cold Start Frequency</h3></td>
    <td><code>CO-05</code></td><td>Cold Start Probability</td><td>From arrival rate, duration and idle limit to a probability</td></tr>
    <tr><td><code>CO-06</code></td><td>Low-Traffic Functions</td><td>Why the function with 3 calls per hour is always cold</td></tr>
    <tr><td><code>CO-07</code></td><td>Cold Starts in Call Chains</td><td>What 5 functions in a row make of a 1 % chance</td></tr>
    <!-- Cold Start Reduction -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Cold Start Reduction</h3></td>
    <td><code>CL-08</code></td><td>Snapshot Restore (SnapStart)</td><td>How a memory snapshot skips init, and which pages come first</td></tr>
    <tr><td><code>CL-09</code></td><td>Uniqueness After Restore</td><td>What uniqueness breaks after a restore, and how it's repaired</td></tr>
    <tr><td><code>CL-10</code></td><td>Cold Starts by Runtime</td><td>Measured starts, and what decides the order</td></tr>
    <!-- Cold Start Avoidance -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Cold Start Avoidance</h3></td>
    <td><code>CD-11</code></td><td>Provisioned Concurrency Cost</td><td>The monthly price of provisioned concurrency for ticket-pdf</td></tr>
    <tr><td><code>CD-12</code></td><td>Keep-Warm Pings</td><td>Why the folk remedy keeps exactly one sandbox warm</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-13</code></td><td>Cold Start Probability Formula</td><td>Derivation with a simulation next to it</td></tr>
    <tr><td><code>RF-14</code></td><td>Glossary</td><td>Init, restore, provisioned, idle reclaim</td></tr>
    <tr><td><code>RF-15</code></td><td>Sources</td><td>Papers and measurements behind each number</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Page fault**: Memory of a snapshot that is read only when touched
- [L1] **MicroVM**: Created in about 125 ms, or taken from a pool
- [L2] **Package**: Megabytes that arrive in blocks, on demand
- [L3] **Runtime**: An interpreter, a virtual machine or nothing
- [L4] **Init code**: Your imports, clients and secrets
- [L5] **First request**: Cold caches, a new connection, code that isn't compiled yet
- [L6] **Percentile**: 1 % of calls, but the first call of many sessions

## Reference start
ticket-pdf in Java with 1,024 MB and an 85 MB package, and the same function in Python, Go and JavaScript

## Running example
The first ticket at 06:12, after a night in which every sandbox was removed
