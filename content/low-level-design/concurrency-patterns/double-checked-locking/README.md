<!-- HP-05.105 | plan | S -->
# Double-Checked Locking
`HP-05.105` [Low-Level Design](../../README.md) › Concurrency & Multithreading › Concurrency Patterns

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Check without the lock, then with it, and create only once. The page goes from a pointer that became visible before the object behind it to the one-line replacements in every modern language.

**Needs**: [Memory Models & Happens-Before](../../concurrency-basics/memory-models-happens-before/README.md), [Mutex (Mutual Exclusion)](../../synchronization-primitives/mutex/README.md). **Leads to**: [Singleton](../../creational-patterns/singleton/README.md), [Atomics & Memory Barriers](../../synchronization-primitives/atomics-memory-barriers/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Check-Lock-Check -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Check-Lock-Check</h3></td>
    <td><code>CL-01</code></td><td>Fast Path Savings</td><td>A lock per call against one ordinary load</td></tr>
    <tr><td><code>CL-02</code></td><td>Second Check</td><td>Two threads that both saw null</td></tr>
    <!-- Broken Publication -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Broken Publication</h3></td>
    <td><code>BP-03</code></td><td>Constructor Reordering</td><td>Allocate, fill, publish, and the order nobody promised</td></tr>
    <tr><td><code>BP-04</code></td><td>"Double-Checked Locking is Broken" Declaration</td><td>What a group of experts said about it in 2000</td></tr>
    <tr><td><code>BP-05</code></td><td>x86 Masking</td><td>Why x86 and luck hid it</td></tr>
    <!-- Correct Versions -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Correct Versions</h3></td>
    <td><code>CV-06</code></td><td>volatile in Java 5</td><td>Which edge the word adds</td></tr>
    <tr><td><code>CV-07</code></td><td>Acquire/Release Version in C++</td><td>The correct version, line by line</td></tr>
    <tr><td><code>CV-08</code></td><td>Local Variable Optimization</td><td>A small copy that halves the volatile reads</td></tr>
    <!-- Simpler Replacements -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Simpler Replacements</h3></td>
    <td><code>SR-09</code></td><td>Initialization-on-Demand Holder</td><td>The holder idiom</td></tr>
    <tr><td><code>SR-10</code></td><td>sync.Once & call_once</td><td>The same trick, written once by someone careful</td></tr>
    <tr><td><code>SR-11</code></td><td>Failed Initialization</td><td>Exceptions, retries and a Once that is used up</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-12</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-13</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Store order**: The pointer before the fields
- [L1] **Pointer**: Not null, but not ready
- [L2] **Method**: Two checks and a lock
- [L3] **Memory model**: The rule that was missing until 2004
- [L4] **Library**: sync.Once, call_once and lazy holders

## Reference code
getHelper() with a Helper of 3 fields, in Java before 2004, Java today and C++11

## Running example
Thread B gets a pointer to a Helper whose fields are still 0
