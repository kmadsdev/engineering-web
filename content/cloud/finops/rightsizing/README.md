<!-- NW-13.33 | plan | M -->
# Rightsizing
`NW-13.33` [Cloud](../../README.md) › Cloud Cost › FinOps

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Most cloud machines are too large because the size was guessed once and nobody is paged for waste. The page starts at what a CPU average hides inside one minute, finds the resource that really limits a service, and ends at a program that lowers a bill of $420,000 for compute without a single new incident.

**Needs**: [Virtual Machines (EC2, Compute Engine)](../../compute/virtual-machines/README.md), [Queueing & Utilization](../../../reliability-performance/performance-laws/queueing-utilization/README.md). **Leads to**: [Savings Plans & Reserved Capacity](../savings-plans-reserved-capacity/README.md), [Custom Cloud Processors (Graviton, Axion, Cobalt)](../../cloud-internals/custom-cloud-processors/README.md), [Requests & Limits](../../../devops-platform/scheduling-scaling/requests-limits/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Utilization Metrics -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Utilization Metrics</h3></td>
    <td><code>UM-01</code></td><td>CPU Percentiles & Averaging Windows</td><td>Which percentile and which window to size from</td></tr>
    <tr><td><code>UM-02</code></td><td>Memory Working Set</td><td>Why cache, heap and working set need three different readings</td></tr>
    <tr><td><code>UM-03</code></td><td>Hidden Bottlenecks</td><td>Network credits, disk throughput and connections before CPU</td></tr>
    <!-- Size Selection -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Size Selection</h3></td>
    <td><code>SS-04</code></td><td>Instance Families</td><td>When changing the ratio of memory to CPU beats changing the size</td></tr>
    <tr><td><code>SS-05</code></td><td>Horizontal vs Vertical Sizing</td><td>Overhead per machine against the loss of one of them</td></tr>
    <tr><td><code>SS-06</code></td><td>Generation Upgrades</td><td>A cheaper machine that is also faster, and its catch</td></tr>
    <tr><td><code>SS-07</code></td><td>Utilization vs Latency</td><td>Queueing arithmetic for 12 %, 45 % and 70 % utilization</td></tr>
    <!-- Safe Resizing -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Safe Resizing</h3></td>
    <td><code>SR-08</code></td><td>Canary Resizing</td><td>Comparing p99 under real traffic before touching the other 59</td></tr>
    <tr><td><code>SR-09</code></td><td>Database Rightsizing</td><td>Failover, buffer pool and disk that only grows</td></tr>
    <tr><td><code>SR-10</code></td><td>Off-Hours Shutdown</td><td>Which environments may sleep 128 of 168 hours, and what wakes them</td></tr>
    <!-- Rightsizing Program -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Rightsizing Program</h3></td>
    <td><code>RP-11</code></td><td>Savings Prioritization</td><td>Why 40 of 3,000 findings are worth an engineer</td></tr>
    <tr><td><code>RP-12</code></td><td>Performance Risk Ownership</td><td>Why recommendations are ignored, and an agreement that changes it</td></tr>
    <tr><td><code>RP-13</code></td><td>Utilization Drift</td><td>How defaults and templates undo the work</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-14</code></td><td>Sizing Worksheet</td><td>seat-search from raw metrics to the new size, line by line</td></tr>
    <tr><td><code>RF-15</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-16</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Millisecond**: A burst that the average can't show
- [L1] **Resource**: CPU, memory, network or disk, one of them is the limit
- [L2] **Instance**: Sizes that double, so savings come in halves
- [L3] **Service**: A latency promise that must hold after the change
- [L4] **Fleet**: A long list, sorted by dollars
- [L5] **Organization**: Someone gains and someone else carries the risk

## Reference candidates
3,000 instances with 12,000 vCPU in total, median CPU 18 %, median memory 41 %, 100 services

## Running example
seat-search on 60 machines with 16 vCPU each, at 12 % CPU on average and 85 % for 300 ms
