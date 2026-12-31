<!-- HP-05.81 | plan | S -->
# Structured Concurrency
`HP-05.81` [Low-Level Design](../../README.md) › Concurrency & Multithreading › Execution Models

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A task that is started and forgotten is the goto of concurrent programs. The page goes from a parent stack frame that waits to servers that can prove nothing runs after the answer is sent.

**Needs**: [Futures & Async/Await](../futures-async-await/README.md). **Leads to**: [Thread Confinement](../../concurrency-patterns/thread-confinement/README.md), [Reactive Streams](../reactive-streams/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Task Scoping -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Task Scoping</h3></td>
    <td><code>TS-01</code></td><td>Unstructured Task Launch</td><td>Why "go" is compared with goto, and what it does to reasoning</td></tr>
    <tr><td><code>TS-02</code></td><td>Lexical Task Scopes</td><td>What a caller may assume once the block has ended</td></tr>
    <!-- Failure Handling -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Failure Handling</h3></td>
    <td><code>FH-03</code></td><td>Sibling Cancellation</td><td>What happens to 1 and 3 when subtask 2 fails after 40 ms</td></tr>
    <tr><td><code>FH-04</code></td><td>Exception Groups</td><td>Why Python needed except*</td></tr>
    <tr><td><code>FH-05</code></td><td>Uncooperative Tasks</td><td>What a scope does with code that ignores cancellation</td></tr>
    <tr><td><code>FH-06</code></td><td>First-Success Scopes</td><td>A scope that ends on success instead</td></tr>
    <!-- Language Support -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Language Support</h3></td>
    <td><code>LS-07</code></td><td>coroutineScope, TaskGroup, StructuredTaskScope & errgroup</td><td>Four languages with the same block side by side</td></tr>
    <tr><td><code>LS-08</code></td><td>Background Job Ownership</td><td>Where work goes that must outlive the request</td></tr>
    <tr><td><code>LS-09</code></td><td>Orphan Task Detection</td><td>Leak detectors and what they find in old services</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-10</code></td><td>Orphan Lab</td><td>A leak in asyncio with create_task and its end with TaskGroup</td></tr>
    <tr><td><code>RF-11</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Frame**: The parent can't return while children use its locals
- [L1] **Scope**: A block that waits for everything it started
- [L2] **Tree**: Errors go up, cancellation goes down
- [L3] **Request**: Nothing left when the answer is out
- [L4] **Language**: Kotlin, Swift, Java and Python with the same block

## Reference scope
A handler that starts 3 subtasks and must return within 300 ms with none left behind

## Running example
Subtask 2 fails after 40 ms while subtasks 1 and 3 are still running
