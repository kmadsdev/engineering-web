<!-- HP-05.100 | plan | S -->
# Signaling Pattern
`HP-05.100` [Low-Level Design](../../README.md) › Concurrency & Multithreading › Concurrency Patterns

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A signal is easy to send too early, twice, or to the wrong thread. The page goes from a flag and a wake-up to services that must know when they are ready.

**Needs**: [Condition Variables](../../synchronization-primitives/condition-variables/README.md), [Semaphores](../../synchronization-primitives/semaphores/README.md). **Leads to**: [Barriers & Latches](../../synchronization-primitives/barriers-latches/README.md), [Print FooBar Alternately](../../concurrency-problems/print-foobar-alternately/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Signal Memory -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Signal Memory</h3></td>
    <td><code>SM-01</code></td><td>Lost Signals</td><td>Which tools keep the news for worker 6</td></tr>
    <tr><td><code>SM-02</code></td><td>Edge vs Level Signals</td><td>"It happened" against "it is so"</td></tr>
    <tr><td><code>SM-03</code></td><td>Signal Coalescing</td><td>When merging is fine and when it loses work</td></tr>
    <!-- Signal Targets -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Signal Targets</h3></td>
    <td><code>ST-04</code></td><td>Signal vs Broadcast</td><td>A new task against a finished load</td></tr>
    <tr><td><code>ST-05</code></td><td>Manual- & Auto-Reset Events</td><td>An event that stays open and one that closes behind you</td></tr>
    <tr><td><code>ST-06</code></td><td>Error Signaling</td><td>Why the signal needs room for an error</td></tr>
    <!-- Cross-Domain Signals -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Cross-Domain Signals</h3></td>
    <td><code>CD-07</code></td><td>eventfd & Self-Pipe</td><td>The pipe trick and eventfd</td></tr>
    <tr><td><code>CD-08</code></td><td>Signal Handler Flags</td><td>What is allowed inside it</td></tr>
    <tr><td><code>CD-09</code></td><td>Readiness & Draining</td><td>The same pattern in a service and its orchestrator</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-10</code></td><td>Signaling Primitive Table</td><td>One table over 8 primitives</td></tr>
    <tr><td><code>RF-11</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Flag**: The fact itself
- [L1] **Wake-up**: A hint to look at the flag
- [L2] **Event object**: Both of them in one type
- [L3] **Service**: Ready, stopping and reload as signals

## Reference pair
A loader that reads a 300 MB model and 8 workers that wait for it

## Running example
The loader finishes before worker 6 has even started to wait
