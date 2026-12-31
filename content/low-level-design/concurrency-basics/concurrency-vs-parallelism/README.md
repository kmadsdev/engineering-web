<!-- HP-05.70 | plan | S -->
# Concurrency vs Parallelism
`HP-05.70` [Low-Level Design](../../README.md) › Concurrency & Multithreading › Concurrency Basics

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Concurrency is about structure, parallelism is about using more hardware at the same instant. The page goes from one core that switches between tasks to the serial 5 % that makes 1,000 cores pointless.

**Needs**: [Introduction to Concurrency](../introduction-to-concurrency/README.md). **Leads to**: [Fork-Join & Work Stealing](../../execution-models/fork-join-work-stealing/README.md), [Event Loop](../../execution-models/event-loop/README.md), [Lock Contention](../../concurrency-challenges/lock-contention/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Overlap vs Simultaneity -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Overlap vs Simultaneity</h3></td>
    <td><code>OV-01</code></td><td>CPU-Bound vs I/O-Bound Work</td><td>200 s of photo work, where downloads overlap on one core and resizing doesn't</td></tr>
    <tr><td><code>OV-02</code></td><td>Single-Core Concurrency</td><td>How one core holds 10,000 connections</td></tr>
    <tr><td><code>OV-03</code></td><td>SIMD & GPU Parallelism</td><td>SIMD and GPUs, where nobody has to take turns</td></tr>
    <!-- Speedup Laws -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Speedup Laws</h3></td>
    <td><code>SL-04</code></td><td>Speedup Laws (Amdahl, Gustafson, USL)</td><td>Why a serial 5 % limits speedup to 20, and where the laws are derived</td></tr>
    <tr><td><code>SL-05</code></td><td>Gustafson's Law</td><td>Gustafson's answer, and when it applies</td></tr>
    <tr><td><code>SL-06</code></td><td>Universal Scalability Law</td><td>The term for coordination that makes curves bend down</td></tr>
    <tr><td><code>SL-07</code></td><td>Memory Bandwidth Limit</td><td>When the cores wait for the same thing</td></tr>
    <!-- Work Partitioning -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Work Partitioning</h3></td>
    <td><code>WP-08</code></td><td>Task vs Data Parallelism</td><td>Two ways to cut the photos among 8 cores</td></tr>
    <tr><td><code>WP-09</code></td><td>Thread Count</td><td>The answer from the ratio of waiting to computing</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-10</code></td><td>Speedup Formulas</td><td>Amdahl, Gustafson and Gunther with worked numbers</td></tr>
    <tr><td><code>RF-11</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Core**: Runs one instruction stream, or two with SMT
- [L1] **Task switch**: Progress without parallelism
- [L2] **Data parallelism**: One instruction on 16 values
- [L3] **Machine**: 8 cores and one memory bus
- [L4] **Cluster**: The serial part that no machine removes

## Reference job
Resizing 1,000 photos, 80 ms of computing and 120 ms of download each, on 8 cores

## Running example
The same 1,000 photos with 1 thread, 100 tasks on 1 core, and 8 cores
