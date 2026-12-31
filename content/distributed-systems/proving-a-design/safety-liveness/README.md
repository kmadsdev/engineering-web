<!-- AD-08.107 | plan | S -->
# Safety & Liveness
`AD-08.107` [Distributed Systems](../../README.md) › Correctness › Proving a Design

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

"Never two leaders in one term" can be broken at one instant that you can point to. "Every request gets an answer" can never be broken by a finite log, because the answer might still come. The page sorts the promises of one lock into those two kinds and turns each into something a program can check.

**Needs**: [Loop Invariants](../../../data-structures-algorithms/working-method/loop-invariants/README.md). **Leads to**: [TLA+ & Model Checking](../tla-plus-model-checking/README.md), [FLP Impossibility](../../fundamental-limits/flp-impossibility/README.md), [Deadlock](../../../low-level-design/concurrency-challenges/deadlock/README.md), [Service Level Objectives (SLOs)](../../../reliability-performance/reliability-targets/service-level-objectives/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Property Types -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Property Types</h3></td>
    <td><code>PT-01</code></td><td>Safety Properties</td><td>Why a safety violation has a first instant and a finite proof</td></tr>
    <tr><td><code>PT-02</code></td><td>Liveness Properties</td><td>Why no finite log refutes liveness</td></tr>
    <tr><td><code>PT-03</code></td><td>Lock Property Classification</td><td>The lock's rules, each with the trace that would break it</td></tr>
    <tr><td><code>PT-04</code></td><td>Trivially Safe Designs</td><td>The design that never gives it to anyone</td></tr>
    <tr><td><code>PT-05</code></td><td>Alpern-Schneider Decomposition</td><td>The split that was proved in 1985</td></tr>
    <!-- Application -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Application</h3></td>
    <td><code>AP-06</code></td><td>Fairness Assumptions</td><td>What must be assumed about the scheduler before waiting ends</td></tr>
    <tr><td><code>AP-07</code></td><td>Bounded Liveness</td><td>How "within 5 s" becomes safety and an alert</td></tr>
    <tr><td><code>AP-08</code></td><td>Safety vs Liveness Under Faults</td><td>What consensus, CAP and locks sacrifice when the network fails</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-09</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-10</code></td><td>Sources</td><td>Where every claim comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **State**: All variables at one instant
- [L1] **Trace**: A row of states, one after another
- [L2] **Property**: A set of allowed traces
- [L3] **Protocol**: Safe always, live under conditions
- [L4] **Contract**: Promises that a customer can hold you to

## Reference lock
2 clients, 1 lock, states idle, waiting and holding, 5 stated promises

## Running example
The lock on file 42 with the promises one holder, no waiting forever and first come first served
