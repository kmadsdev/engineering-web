<!-- HP-05.59 | plan | S -->
# Memento
`HP-05.59` [Low-Level Design](../../README.md) › Design Patterns › Behavioral Patterns

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A memento is a sealed copy that only its owner can read. The page goes from copying 40 bytes to game saves and checkpoints that must still open five years later.

**Needs**: [Immutable Objects](../../building-blocks/immutable-objects/README.md). **Leads to**: [Command](../command/README.md), [Design a Text Editor with Undo](../../medium-problems/design-a-text-editor-with-undo/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- State Capture -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>State Capture</h3></td>
    <td><code>SC-01</code></td><td>Consistent Snapshots</td><td>How to copy 3,000 entities while the game moves</td></tr>
    <tr><td><code>SC-02</code></td><td>Full, Delta & Shared Snapshots</td><td>40 saves of 1.2 MB, computed three ways</td></tr>
    <tr><td><code>SC-03</code></td><td>Opaque Mementos</td><td>How the owner keeps the right to change its fields</td></tr>
    <!-- State Restoration -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>State Restoration</h3></td>
    <td><code>SR-04</code></td><td>Excluded State</td><td>Sockets, threads, passwords and the clock</td></tr>
    <tr><td><code>SR-05</code></td><td>Atomic Restore</td><td>Why loading builds a new state and then swaps</td></tr>
    <tr><td><code>SR-06</code></td><td>Snapshot Undo vs Inverse Undo</td><td>When each one is smaller</td></tr>
    <!-- Save Compatibility -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Save Compatibility</h3></td>
    <td><code>SA-07</code></td><td>Save Format Migration</td><td>A chain of small migrations</td></tr>
    <tr><td><code>SA-08</code></td><td>Corrupted Autosaves</td><td>Why one slot isn't enough</td></tr>
    <tr><td><code>SA-09</code></td><td>Training Checkpoints</td><td>The same pattern with terabytes and a price per minute</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-10</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-11</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Bytes**: A copy of 40 or of 1,200,000 bytes
- [L1] **Token**: An object with no readable field
- [L2] **History**: A list with a limit on memory
- [L3] **File**: A format with a version number
- [L4] **Cluster**: A checkpoint of 10,000 workers at one instant

## Reference save
A game state of 1.2 MB with 3,000 entities, saved every 30 s

## Running example
The player saves in version 1.0 and loads in version 1.4
