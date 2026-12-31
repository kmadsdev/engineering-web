<!-- HP-05.87 | plan | S -->
# Reentrant Locks
`HP-05.87` [Low-Level Design](../../README.md) › Concurrency & Multithreading › Synchronization Primitives

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A reentrant lock remembers its owner and counts. The page goes from two extra fields to the argument that a second lock by the same thread is a design error.

**Needs**: [Mutex (Mutual Exclusion)](../mutex/README.md). **Leads to**: [Try-Lock & Timed Locking](../try-lock-timed-locking/README.md), [Deadlock](../../concurrency-challenges/deadlock/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Recursion Count -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Recursion Count</h3></td>
    <td><code>RC-01</code></td><td>Recursive Acquisition</td><td>Deadlock, error or counter</td></tr>
    <tr><td><code>RC-02</code></td><td>Owner Check</td><td>Why a racy read is safe here</td></tr>
    <tr><td><code>RC-03</code></td><td>Unbalanced Unlocks</td><td>The unlock that is missing after an exception</td></tr>
    <!-- Reentrancy Debate -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reentrancy Debate</h3></td>
    <td><code>RE-04</code></td><td>Broken Invariants in Nested Calls</td><td>What the inner call sees</td></tr>
    <tr><td><code>RE-05</code></td><td>Non-Reentrant Locks in Go & Rust</td><td>The arguments of the people who left it out</td></tr>
    <tr><td><code>RE-06</code></td><td>Lock-Held Internal Methods</td><td>Splitting withdraw into two methods</td></tr>
    <!-- Reentrant Lock Features -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reentrant Lock Features</h3></td>
    <td><code>RL-07</code></td><td>Condition Waits with Recursion</td><td>How the count is saved and restored</td></tr>
    <tr><td><code>RL-08</code></td><td>ReentrantLock vs synchronized</td><td>Try, time, fairness and several conditions</td></tr>
    <tr><td><code>RL-09</code></td><td>Coroutine Lock Ownership</td><td>Who the owner is when tasks move</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-10</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-11</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Owner field**: Whose lock this is
- [L1] **Counter**: One up for each lock, one down for each unlock
- [L2] **Call chain**: A public method that calls a public method
- [L3] **Callback**: Foreign code that comes back in
- [L4] **API**: Whether methods say what they need held

## Reference lock
An owner id, a count and a queue, around an account whose close() calls withdraw()

## Running example
close() holds the lock and calls withdraw(), which takes it again
