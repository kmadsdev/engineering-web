<!-- HP-05.114 | plan | S -->
# Design Snakes & Ladders
`HP-05.114` [Low-Level Design](../../README.md) › LLD Practice Problems › Easy Problems

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

There's no decision in this game, so all the design is in the board, the die and the turn. The page goes from an array of 101 numbers to a Markov chain that predicts how long a game lasts.

**Needs**: [Classes & Objects](../../building-blocks/classes-objects/README.md). **Leads to**: [Design a Deck of Cards](../design-a-deck-of-cards/README.md), [Strategy](../../behavioral-patterns/strategy/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Board Model -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Board Model</h3></td>
    <td><code>BM-01</code></td><td>Jump Array</td><td>Why a snake is a number, and two subclasses add nothing to one array</td></tr>
    <tr><td><code>BM-02</code></td><td>Overshoot Rules</td><td>Overshoot rules, and where the variation belongs</td></tr>
    <tr><td><code>BM-03</code></td><td>Board Validation</td><td>Checking a board for loops and unreachable goals</td></tr>
    <!-- Randomness -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Randomness</h3></td>
    <td><code>RA-04</code></td><td>Injectable Die</td><td>How tests replay an exact game</td></tr>
    <tr><td><code>RA-05</code></td><td>Modulo Bias</td><td>Rejection against modulo, and a test for it</td></tr>
    <tr><td><code>RA-06</code></td><td>Expected Game Length</td><td>Expected throws from the chain, against a simulation</td></tr>
    <!-- Implementation -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Implementation</h3></td>
    <td><code>IM-07</code></td><td>Snakes & Ladders in Java & Python</td><td>Board, die and game in 80 lines</td></tr>
    <tr><td><code>IM-08</code></td><td>Scripted-Roll Tests</td><td>Sixes in a row, two players on one square</td></tr>
    <!-- Extensions -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Extensions</h3></td>
    <td><code>EX-09</code></td><td>Rule Variants</td><td>Which rule changes touch which type</td></tr>
    <tr><td><code>EX-10</code></td><td>Server-Side Dice</td><td>Why the server throws the die</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-11</code></td><td>Markov Lab</td><td>Distribution of game length, computed and simulated</td></tr>
    <tr><td><code>RF-12</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Jump**: jump[16] = 6
- [L1] **Die**: A number from a source that a test can replace
- [L2] **Turn**: Throw, move, slide, check
- [L3] **Game**: Four players and one winner
- [L4] **Chain**: 101 states and their probabilities

## Reference board
100 squares, 9 ladders, 10 snakes, 1 die and 4 players

## Running example
Ana stands on 97 and throws a 5
