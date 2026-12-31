<!-- AD-08.30 | plan | M -->
# Operational Transformation
`AD-08.30` [Distributed Systems](../../README.md) › Replica Consistency › Conflict Handling

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Ana inserts at position 4 while Bruno deletes position 1. Applied as sent, one of them hits the wrong letter, so the edit has to be shifted first. The page derives the transform for two operations, follows them through a server, and explains why Google Docs works and many papers didn't.

**Needs**: [Conflict-Free Replicated Data Types (CRDTs)](../conflict-free-replicated-data-types/README.md). **Leads to**: [Design a Collaborative Editor (Google Docs)](../../../system-design/hard-system-problems/design-a-collaborative-editor/README.md), [WebSockets](../../../apis-backend/push-streaming-styles/websockets/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Transform Function -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Transform Function</h3></td>
    <td><code>TF-01</code></td><td>Index Shift</td><td>What goes wrong when both edits are applied as sent</td></tr>
    <tr><td><code>TF-02</code></td><td>Insert-Delete Transform Table</td><td>Insert and delete against each other, all four cases</td></tr>
    <tr><td><code>TF-03</code></td><td>Convergence Property TP1</td><td>Why both paths must end in the same text, on ABCDE</td></tr>
    <tr><td><code>TF-04</code></td><td>Insert Tie-Breaking</td><td>The tie that needs a rule</td></tr>
    <!-- Client-Server OT -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Client-Server OT</h3></td>
    <td><code>CS-05</code></td><td>Server Revision Order</td><td>How a central order removes the hardest case</td></tr>
    <tr><td><code>CS-06</code></td><td>Client State Machine</td><td>The three states of a client, with the transitions</td></tr>
    <tr><td><code>CS-07</code></td><td>Message Trace</td><td>Each packet, revision and text over 240 ms</td></tr>
    <tr><td><code>CS-08</code></td><td>Undo</td><td>Why taking back your own edit is a transform too</td></tr>
    <!-- Decentralized OT -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Decentralized OT</h3></td>
    <td><code>DO-09</code></td><td>Convergence Property TP2</td><td>What must hold for three editors, and the published algorithms that fail it</td></tr>
    <!-- Comparison -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Comparison</h3></td>
    <td><code>CO-10</code></td><td>Rich Text & Table Operations</td><td>How the number of transform pairs grows with the square of the types</td></tr>
    <tr><td><code>CO-11</code></td><td>OT vs CRDT</td><td>Memory, offline time, server cost and proof, compared</td></tr>
    <tr><td><code>CO-12</code></td><td>OT in Production Editors</td><td>Jupiter, Google Wave, Google Docs, ShareDB and CKEditor</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-13</code></td><td>Code Lab</td><td>Transform and a random test for the diamond</td></tr>
    <tr><td><code>RF-14</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-15</code></td><td>Sources</td><td>Where every claim comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Character**: A letter with a position that others move
- [L1] **Operation**: Insert, delete or retain, made at one revision
- [L2] **Transform**: Two edits rewritten so that both orders give one text
- [L3] **Client**: One edit in flight and one buffer
- [L4] **Server**: The single order of revisions
- [L5] **Product**: Dozens of people in one document

## Reference document
the text ABCDE at revision 7, 2 editors 80 ms from the server, one operation in flight each

## Running example
Ana types X at position 4 while Bruno deletes A
