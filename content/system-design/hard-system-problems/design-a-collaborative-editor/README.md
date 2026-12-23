<!-- AD-07.106 | plan | L -->
# Design a Collaborative Editor (Google Docs)
`AD-07.106` [System Design](../../README.md) › System Design Practice Problems › Hard System Problems

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

What only this problem teaches is optimism, every keystroke is applied before anyone agreed to it. The page starts with two letters typed at position 5 in the same moment and ends with a document of nine years and 4 million edits that still opens in a second.

**Needs**: [Operational Transformation](../../../distributed-systems/conflict-handling/operational-transformation/README.md), [Conflict-Free Replicated Data Types (CRDTs)](../../../distributed-systems/conflict-handling/conflict-free-replicated-data-types/README.md), [WebSockets](../../../apis-backend/push-streaming-styles/websockets/README.md). **Leads to**: [Presence & Typing Indicators](../../../internet-platforms/social-platforms/presence-typing-indicators/README.md), [Actor Model](../../../low-level-design/execution-models/actor-model/README.md), [Design a Text Editor with Undo](../../../low-level-design/medium-problems/design-a-text-editor-with-undo/README.md), [Snapshots & Append-Only Files](../../../data-storage/in-memory-engines/snapshots-append-only-files/README.md), [Event Sourcing](../../event-patterns/event-sourcing/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Load Estimates -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Load Estimates</h3></td>
    <td><code>LE-01</code></td><td>Session & Message Rates</td><td>100 editors produce 500 batches in and 50,000 out per second</td></tr>
    <tr><td><code>LE-02</code></td><td>Editing Latency Budget</td><td>16 ms for me, 200 ms for you</td></tr>
    <tr><td><code>LE-03</code></td><td>Edit History Growth</td><td>4 M edits of 40 bytes, and what is worth keeping</td></tr>
    <!-- Edit Model -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Edit Model</h3></td>
    <td><code>EM-04</code></td><td>Text Operations</td><td>Insert, delete, retain, and positions that shift</td></tr>
    <tr><td><code>EM-05</code></td><td>Concurrent Edits</td><td><code>cats</code> or <code>cart</code>, and the wrong answer <code>carst</code> or <code>catrs</code></td></tr>
    <tr><td><code>EM-06</code></td><td>Transform or Merge</td><td>Two families, OT and CRDT, by server, memory and offline use</td></tr>
    <tr><td><code>EM-07</code></td><td>Central Order per Document</td><td>How one sequencer makes the easy half of OT enough</td></tr>
    <tr><td><code>EM-08</code></td><td>Rich Text & Tables</td><td>Two people who format and split the same line</td></tr>
    <!-- Editing Session -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Editing Session</h3></td>
    <td><code>ES-09</code></td><td>Optimistic Local Apply</td><td>Three states of a client, sent, waiting and shown</td></tr>
    <tr><td><code>ES-10</code></td><td>Revision Numbers & Acknowledgments</td><td>One batch in flight, and what is rebased</td></tr>
    <tr><td><code>ES-11</code></td><td>Keystroke Request Path</td><td>From Ana's key to Rui's screen, with times</td></tr>
    <tr><td><code>ES-12</code></td><td>Document Session Ownership</td><td>One process per open document, and finding it</td></tr>
    <tr><td><code>ES-13</code></td><td>Session Takeover</td><td>The owner dies with 3 edits that nobody saved</td></tr>
    <tr><td><code>ES-14</code></td><td>Cursors & Presence</td><td>Positions that move when others type, and may be lost</td></tr>
    <!-- Storage -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Storage</h3></td>
    <td><code>ST-15</code></td><td>Edit Log & Snapshots</td><td>Tables with real rows, and how often to fold</td></tr>
    <tr><td><code>ST-16</code></td><td>Fast Document Open</td><td>Snapshot plus tail in one second, for nine years of edits</td></tr>
    <tr><td><code>ST-17</code></td><td>Named Versions & Undo</td><td>My undo mustn't undo you</td></tr>
    <tr><td><code>ST-18</code></td><td>Editor Architecture Diagram</td><td>Gateway, session, log, snapshot store</td></tr>
    <!-- Hard Edges -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Hard Edges</h3></td>
    <td><code>HE-19</code></td><td>Offline Reconnect</td><td>900 edits against a paragraph that was deleted</td></tr>
    <tr><td><code>HE-20</code></td><td>Interleaved Insertions</td><td>Two sentences typed at one spot, mixed letter by letter</td></tr>
    <tr><td><code>HE-21</code></td><td>Permission Changes During Editing</td><td>A right removed while a batch is on its way</td></tr>
    <tr><td><code>HE-22</code></td><td>Large Meeting Documents</td><td>100 editors and 3,000 readers of one page</td></tr>
    <!-- Failures & Scale -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Failures & Scale</h3></td>
    <td><code>FS-23</code></td><td>Replica Divergence</td><td>Checksums that find two different texts, and the repair</td></tr>
    <tr><td><code>FS-24</code></td><td>Google Docs Outage, 2011</td><td>A change for faster collaboration, a memory bug, and restarts in a chain</td></tr>
    <tr><td><code>FS-25</code></td><td>Google Docs, Figma & Notion Designs</td><td>Three published answers to who decides the order</td></tr>
    <tr><td><code>FS-26</code></td><td>Cost per Open Document</td><td>Memory and connections, computed</td></tr>
    <tr><td><code>FS-27</code></td><td>Session Sharding for 500 M Documents</td><td>Placement, idle documents, regions</td></tr>
    <!-- Reference -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-28</code></td><td>Formulas</td><td>Message fan-out, log size and open time with worked numbers</td></tr>
    <tr><td><code>RF-29</code></td><td>Code Lab</td><td>A tiny sequencer with two clients and random delays</td></tr>
    <tr><td><code>RF-30</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-31</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Keystroke**: On the screen in 16 ms, without asking
- [L1] **Operation**: Insert `r` at position 2
- [L2] **Conflict**: Two edits that didn't know of each other
- [L3] **Session**: A document in the memory of one process
- [L4] **History**: Millions of edits, one snapshot
- [L5] **Offline day**: 900 edits that arrive at once
- [L6] **Fleet**: Documents spread over processes, each with one owner
- [L7] **Company**: Rights, audits, comments, exports

## Reference editor
5 M documents open at once, 2.2 editors on average, 100 at most, one batch of edits per 200 ms

## Running example
The word `cat`, to which Ana adds an `s` while Rui turns it into `cart`
