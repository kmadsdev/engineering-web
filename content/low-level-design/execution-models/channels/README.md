<!-- HP-05.79 | plan | M -->
# Channels (CSP)
`HP-05.79` [Low-Level Design](../../README.md) › Concurrency & Multithreading › Execution Models

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A channel moves a value and synchronizes two tasks in one step. The page goes from the lock and ring buffer inside Go's channel to pipelines that must shut down without losing or leaking anything.

**Needs**: [Condition Variables](../../synchronization-primitives/condition-variables/README.md). **Leads to**: [Actor Model](../actor-model/README.md), [Producer-Consumer Pattern](../../concurrency-patterns/producer-consumer-pattern/README.md), [Structured Concurrency](../structured-concurrency/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Channel Internals -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Channel Internals</h3></td>
    <td><code>CI-01</code></td><td>hchan Structure</td><td>The ring buffer, the lock and the two waiting lists</td></tr>
    <tr><td><code>CI-02</code></td><td>Direct Stack-to-Stack Send</td><td>How an unbuffered send skips the buffer</td></tr>
    <tr><td><code>CI-03</code></td><td>Channel Operation Cost</td><td>Against a mutex and against an atomic, by number of senders</td></tr>
    <tr><td><code>CI-04</code></td><td>nil & Closed Channels</td><td>Block for ever, panic or return zero</td></tr>
    <!-- Channel Capacity -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Channel Capacity</h3></td>
    <td><code>CC-05</code></td><td>Unbuffered, Single-Slot & Buffered Channels</td><td>Meeting point, last value and shock absorber</td></tr>
    <tr><td><code>CC-06</code></td><td>Buffers & Slow Readers</td><td>How long 64 slots last at 1,000 values per second</td></tr>
    <!-- select Statement -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>select Statement</h3></td>
    <td><code>SS-07</code></td><td>Random Case Selection</td><td>Why Go chooses at random, and what a fixed order would starve</td></tr>
    <tr><td><code>SS-08</code></td><td>Timeout & Cancellation Channels</td><td>Everything becomes something you can wait for</td></tr>
    <tr><td><code>SS-09</code></td><td>Channel Lock Ordering</td><td>What select does inside to avoid deadlock</td></tr>
    <!-- Channel Shutdown -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Channel Shutdown</h3></td>
    <td><code>CS-10</code></td><td>Channel Closing Rules</td><td>Why only the sender closes, and what to do with four senders</td></tr>
    <tr><td><code>CS-11</code></td><td>Goroutine Leaks</td><td>How an early return leaks its sender</td></tr>
    <tr><td><code>CS-12</code></td><td>Pipeline Cancellation</td><td>How the stop signal walks back when the writer fails on line 9,000</td></tr>
    <!-- Comparisons -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Comparisons</h3></td>
    <td><code>CO-13</code></td><td>Channels vs Mutexes</td><td>When a mutex is the simpler program</td></tr>
    <tr><td><code>CO-14</code></td><td>Go Concurrency Bug Study</td><td>What a study of 171 bugs found about channels and locks</td></tr>
    <tr><td><code>CO-15</code></td><td>Channels in Go, Clojure, Rust & Kotlin</td><td>The same name with other rules</td></tr>
    <tr><td><code>CO-16</code></td><td>Hoare's CSP</td><td>What the 1978 paper could prove that a channel library can't</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-17</code></td><td>Channel Lab</td><td>A bounded channel with select in Python, and a leak made visible</td></tr>
    <tr><td><code>RF-18</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-19</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Copy**: From one stack straight into another
- [L1] **Channel**: A ring, a lock and two queues of waiting tasks
- [L2] **select**: Waiting for the first of several events
- [L3] **Pipeline**: Stages with their own speed
- [L4] **Program**: Who closes what, and when everyone goes home

## Reference pipeline
read, then 4 parsers, then write, joined by two Go channels with buffers of 0 and 64

## Running example
The writer fails on line 9,000, and every goroutine has to end
