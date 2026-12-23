<!-- AD-07.26 | plan | S -->
# Pipes & Filters
`AD-07.26` [System Design](../../README.md) › Architecture Styles › Single-Deployment Styles

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Ken Thompson put a vertical bar between two programs in 1973, and 50 years later video uploads work the same way. The page starts with a 64 KiB kernel buffer and ends with an upload pipeline whose slowest step sets the speed of all.

**Needs**: [Producer-Consumer Pattern](../../../low-level-design/concurrency-patterns/producer-consumer-pattern/README.md). **Leads to**: [Design a Video Platform (YouTube, Netflix)](../../medium-system-problems/design-a-video-platform/README.md), [Backpressure](../../../reliability-performance/resilience-patterns/backpressure/README.md), [Stream Engines (Flink, Kafka Streams)](../../../data-engineering/stream-processing/stream-engines/README.md), [Chain of Responsibility](../../../low-level-design/behavioral-patterns/chain-of-responsibility/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Mechanism -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Mechanism</h3></td>
    <td><code>ME-01</code></td><td>Unix Pipe Buffer</td><td>64 KiB, two file descriptors and a sleeping writer</td></tr>
    <tr><td><code>ME-02</code></td><td>Uniform Data Format</td><td>Why text lines won in Unix and typed records win now</td></tr>
    <!-- Pipeline Behavior -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Pipeline Behavior</h3></td>
    <td><code>PB-03</code></td><td>Bottleneck Stage</td><td>Six filters, 200 photos/s, and how many copies of each</td></tr>
    <tr><td><code>PB-04</code></td><td>Stateless & Stateful Filters</td><td>What a step must not remember, and sorting that has to</td></tr>
    <tr><td><code>PB-05</code></td><td>Filter Failure & Poison Items</td><td>Skip, stop, repeat, and the photo that poisons the chain</td></tr>
    <!-- Limits -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Limits</h3></td>
    <td><code>LI-06</code></td><td>Copy Overhead</td><td>When copying the bytes costs more than the work</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-07</code></td><td>Code Lab</td><td>Time a shell pipeline and find its bottleneck</td></tr>
    <tr><td><code>RF-08</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Buffer**: 64 KiB in the kernel between two processes
- [L1] **Filter**: Reads, changes, writes, forgets
- [L2] **Chain**: As fast as its slowest link
- [L3] **Branch**: Splitting, merging, skipping
- [L4] **Platform**: Filters on machines, buffers on disk

## Reference pipeline
Praça's photo upload, 6 filters, 200 photos/s, slowest step 45 ms

## Running example
One uploaded photo through six filters, one of which fails on the 40 millionth file
