<!-- HP-05.54 | plan | S -->
# Command
`HP-05.54` [Low-Level Design](../../README.md) › Design Patterns › Behavioral Patterns

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A call happens and is gone, a command can wait, be sent, be repeated and be undone. The page goes from a function pointer with its arguments in a struct to logs that rebuild a database.

**Needs**: [Command-Query Separation](../../coupling-cohesion/command-query-separation/README.md). **Leads to**: [Memento](../memento/README.md), [Design a Text Editor with Undo](../../medium-problems/design-a-text-editor-with-undo/README.md), [Event Sourcing](../../../system-design/event-patterns/event-sourcing/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Reified Calls -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reified Calls</h3></td>
    <td><code>RC-01</code></td><td>Argument Capture</td><td>Why the command must copy what may change before it runs</td></tr>
    <tr><td><code>RC-02</code></td><td>Runnable, Closures & io_uring Entries</td><td>Three commands you already use</td></tr>
    <tr><td><code>RC-03</code></td><td>Serializable Commands</td><td>What survives a queue, a restart and a deploy</td></tr>
    <!-- Undo & Redo -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Undo & Redo</h3></td>
    <td><code>UR-04</code></td><td>Inverse Operations vs Saved State</td><td>How undo of "delete" gets the shape back</td></tr>
    <tr><td><code>UR-05</code></td><td>Undo Stack & Undo Tree</td><td>Why history is a stack and when it's a tree</td></tr>
    <tr><td><code>UR-06</code></td><td>Command Coalescing</td><td>How four hundred mouse moves become one undo</td></tr>
    <tr><td><code>UR-07</code></td><td>Compensating Actions</td><td>What compensating means when undo is impossible</td></tr>
    <!-- Replay -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Replay</h3></td>
    <td><code>RE-08</code></td><td>Command Logging</td><td>How Redis replays commands from its append-only file</td></tr>
    <tr><td><code>RE-09</code></td><td>Deterministic Commands</td><td>Why logged commands must be deterministic</td></tr>
    <tr><td><code>RE-10</code></td><td>Duplicate Commands</td><td>What an id on the command prevents</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-11</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-12</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Struct**: A function pointer and its frozen arguments
- [L1] **Queue**: Calls that wait for another thread
- [L2] **History**: A stack that remembers how to go back
- [L3] **Log**: Commands on disk, replayed after a crash
- [L4] **Agent**: A plan of calls that a person approves first

## Reference command
MoveShape(id 12, dx 30, dy 0) in a drawing program, with a history of 100 entries

## Running example
Move, delete, undo, undo, redo, and then a new move
