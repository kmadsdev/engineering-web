<!-- HP-05.95 | plan | S -->
# Livelock
`HP-05.95` [Low-Level Design](../../README.md) › Concurrency & Multithreading › Concurrency Challenges

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

In a livelock threads react to each other so politely or so eagerly that no work is done. The page goes from two failed swaps to servers that spend 100 % of their time on work they throw away.

**Needs**: [Deadlock](../deadlock/README.md). **Leads to**: [Starvation](../starvation/README.md), [Try-Lock & Timed Locking](../../synchronization-primitives/try-lock-timed-locking/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Symmetric Retries -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Symmetric Retries</h3></td>
    <td><code>SR-01</code></td><td>Corridor Problem</td><td>The trace of two threads that step aside together for 400 useless rounds</td></tr>
    <tr><td><code>SR-02</code></td><td>Randomized Backoff</td><td>How a delay from 0 to 1 ms ends it, with the expected number of rounds</td></tr>
    <tr><td><code>SR-03</code></td><td>LL/SC Livelock</td><td>Livelock inside one instruction pair</td></tr>
    <tr><td><code>SR-04</code></td><td>Lock-Freedom & Livelock</td><td>Why somebody's failure means another one's success</td></tr>
    <!-- Wasted Work -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Wasted Work</h3></td>
    <td><code>WW-05</code></td><td>Receive Livelock</td><td>How a kernel spent all its time accepting packets in the 1990s</td></tr>
    <tr><td><code>WW-06</code></td><td>Expired Requests</td><td>Answers for nobody, from a queue of 30 s behind a timeout of 10 s</td></tr>
    <tr><td><code>WW-07</code></td><td>Poison Messages</td><td>One broken item that is retried for ever</td></tr>
    <!-- Livelock Detection -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Livelock Detection</h3></td>
    <td><code>LD-08</code></td><td>Progress Counters</td><td>Why no thread looks blocked in the dump, and which counter tells</td></tr>
    <tr><td><code>LD-09</code></td><td>Transaction Abort Rate</td><td>When optimistic transactions defeat each other</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-10</code></td><td>Corridor Lab</td><td>Rounds until success with fixed and random delay</td></tr>
    <tr><td><code>RF-11</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Retry**: A step that undoes itself
- [L1] **Symmetry**: Two threads with the same code and the same clock
- [L2] **Machine**: 100 % busy, 0 % finished
- [L3] **Queue**: Requests answered after the caller has left
- [L4] **Fleet**: Clients that all retry at the same second

## Reference pair
Two threads that take lock A or B, fail at the second, let go and retry after exactly 1 ms

## Running example
Both threads retry in step for 400 rounds, until a random delay breaks the symmetry
