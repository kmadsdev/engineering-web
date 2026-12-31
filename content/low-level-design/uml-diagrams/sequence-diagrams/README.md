<!-- HP-05.17 | plan | S -->
# Sequence Diagrams
`HP-05.17` [Low-Level Design](../../README.md) › Object-Oriented Design › UML Diagrams

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A sequence diagram puts time on the page, so that a missing answer becomes visible. The page goes from one call and its stack frame to a trace view that draws the same picture from production.

**Needs**: [Class Diagrams](../class-diagrams/README.md). **Leads to**: [State Machine Diagrams](../state-machine-diagrams/README.md), [Activity Diagrams](../activity-diagrams/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Message Notation -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Message Notation</h3></td>
    <td><code>MN-01</code></td><td>Synchronous & Asynchronous Messages</td><td>Filled or open arrowhead, and whether the sender waits</td></tr>
    <tr><td><code>MN-02</code></td><td>Activation Bars</td><td>What it shows about nesting and recursion</td></tr>
    <tr><td><code>MN-03</code></td><td>Combined Fragments (alt, loop, par)</td><td>Three frames that cover nearly every flow</td></tr>
    <!-- Design Analysis -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Design Analysis</h3></td>
    <td><code>DE-04</code></td><td>Lost Responses</td><td>What the shop knows after 2 s of silence</td></tr>
    <tr><td><code>DE-05</code></td><td>Interleaving Diagrams</td><td>Drawing the race of two clients for one seat</td></tr>
    <tr><td><code>DE-06</code></td><td>Round-Trip Count</td><td>How the drawing predicts latency before the code exists</td></tr>
    <!-- Other Views of Interaction -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Other Views of Interaction</h3></td>
    <td><code>OV-07</code></td><td>Distributed Traces</td><td>What the real order shows that the drawing missed</td></tr>
    <tr><td><code>OV-08</code></td><td>State Machine vs Sequence Diagram</td><td>Too many sequences for one lifecycle</td></tr>
    <tr><td><code>OV-09</code></td><td>RFC Ladder Diagrams</td><td>How the TCP handshake is specified with arrows and states</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-10</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-11</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Call**: A frame on the stack that waits for a return
- [L1] **Message**: A call or an event without an answer
- [L2] **Exchange**: Four participants and nine messages
- [L3] **Failure path**: The same picture with one arrow missing
- [L4] **Trace**: Real calls drawn from production spans

## Reference exchange
Checkout with 4 lifelines: App, Shop, Payments and Bank, and one timeout of 2 s

## Running example
The bank charges the card, but its answer arrives after the timeout
