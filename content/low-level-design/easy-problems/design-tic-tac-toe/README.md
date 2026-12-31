<!-- HP-05.113 | plan | S -->
# Design Tic-Tac-Toe
`HP-05.113` [Low-Level Design](../../README.md) › LLD Practice Problems › Easy Problems

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A tiny game shows whether someone looks for the right representation. The page goes from 9 bits per player to a server with 100,000 games at once.

**Needs**: [Classes & Objects](../../building-blocks/classes-objects/README.md). **Leads to**: [Design a Chess Game](../../hard-problems/design-a-chess-game/README.md), [Design Snakes & Ladders](../design-snakes-ladders/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Win Detection -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Win Detection</h3></td>
    <td><code>WD-01</code></td><td>Win Bitmasks</td><td>Winning on 3 × 3 with two numbers</td></tr>
    <tr><td><code>WD-02</code></td><td>Line Counters</td><td>One move touches at most 4 of 2n + 2 sums</td></tr>
    <tr><td><code>WD-03</code></td><td>Last-Move Check</td><td>Why only the last stone's neighbors matter</td></tr>
    <!-- Game Rules -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Game Rules</h3></td>
    <td><code>GR-04</code></td><td>Terminal States</td><td>States that make a tenth move impossible</td></tr>
    <tr><td><code>GR-05</code></td><td>Reachable Positions</td><td>Counting the 5,478 that can really happen, and solving the game</td></tr>
    <tr><td><code>GR-06</code></td><td>Minimax</td><td>Minimax over a tree this small</td></tr>
    <!-- Implementation -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Implementation</h3></td>
    <td><code>IM-07</code></td><td>Tic-Tac-Toe in Java & Python</td><td>The board is a value, the game checks the turn</td></tr>
    <tr><td><code>IM-08</code></td><td>Exhaustive Game Test</td><td>255,168 games as a test</td></tr>
    <!-- Online Play -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Online Play</h3></td>
    <td><code>OP-09</code></td><td>Duplicate Moves</td><td>The same player moves twice at once</td></tr>
    <tr><td><code>OP-10</code></td><td>Abandoned Games</td><td>Clocks and games without an end</td></tr>
    <tr><td><code>OP-11</code></td><td>Game Memory Footprint</td><td>Bytes per game and what a server holds</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-12</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-13</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Bit**: One square of one player
- [L1] **Board**: Two 9-bit numbers
- [L2] **Line**: 8 masks, or 2n + 2 counters
- [L3] **Game**: Turns, winner or draw
- [L4] **Server**: 100,000 games and slow players

## Reference game
3 × 3 with two 9-bit boards, then n × n with counters, then five in a row on 1,000 × 1,000

## Running example
X plays the center as move 5 and wins on the diagonal
