<!-- HP-05.19 | plan | S -->
# Activity Diagrams
`HP-05.19` [Low-Level Design](../../README.md) › Object-Oriented Design › UML Diagrams

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

An activity diagram shows work that splits and joins, which prose hides. The page goes from a token that moves through a Petri net to workflow engines that run the drawing.

**Needs**: [Sequence Diagrams](../sequence-diagrams/README.md). **Leads to**: [Fork-Join & Work Stealing](../../execution-models/fork-join-work-stealing/README.md), [Sagas](../../../distributed-systems/transaction-protocols/sagas/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Token Semantics -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Token Semantics</h3></td>
    <td><code>TS-01</code></td><td>Petri Nets</td><td>How UML 2 borrowed its meaning from tokens and not from lines of code</td></tr>
    <tr><td><code>TS-02</code></td><td>Merge vs Join Nodes</td><td>How the wrong symbol runs step 8 three times</td></tr>
    <tr><td><code>TS-03</code></td><td>Join Deadlock</td><td>A branch that ends early and leaves two tokens waiting</td></tr>
    <!-- Scheduling & Ownership -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Scheduling & Ownership</h3></td>
    <td><code>SO-04</code></td><td>Critical Path</td><td>Why a faster laptop doesn't shorten the onboarding</td></tr>
    <tr><td><code>SO-05</code></td><td>Swimlanes</td><td>How the picture shows that a request crosses 5 teams</td></tr>
    <!-- Executable Workflows -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Executable Workflows</h3></td>
    <td><code>EW-06</code></td><td>BPMN Engines</td><td>What it takes to execute a diagram that waits for days</td></tr>
    <tr><td><code>EW-07</code></td><td>Workflows as Code</td><td>Why Temporal style workflows are written as functions</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-08</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-09</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Token**: A mark that says "this step may start"
- [L1] **Step**: Work with a duration and an owner
- [L2] **Fork and join**: One token becomes three, three become one
- [L3] **Process**: The longest path sets the total time
- [L4] **Engine**: Software that runs the picture for months

## Reference process
Employee onboarding with 9 steps, 1 decision, 1 fork into 3 branches and 1 join

## Running example
Laptop, account and contract run side by side, and the contract is two days late
