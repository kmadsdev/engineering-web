<!-- HP-05.115 | plan | S -->
# Design a Deck of Cards
`HP-05.115` [Low-Level Design](../../README.md) › LLD Practice Problems › Easy Problems

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

52 cards are easy, a fair order isn't. The page goes from 6 bits per card to an online poker room whose shuffle could be predicted.

**Needs**: [Enums](../../building-blocks/enums/README.md). **Leads to**: [Design Snakes & Ladders](../design-snakes-ladders/README.md), [Immutable Objects](../../building-blocks/immutable-objects/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Shuffling -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Shuffling</h3></td>
    <td><code>SH-01</code></td><td>Fisher-Yates Shuffle</td><td>One index in its wrong twin that makes some orders more likely</td></tr>
    <tr><td><code>SH-02</code></td><td>Seed Entropy</td><td>226 bits of order against 32 bits of seed</td></tr>
    <tr><td><code>SH-03</code></td><td>Online Poker Shuffle Exploit</td><td>How players in 1999 could know every card</td></tr>
    <!-- Card Model -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Card Model</h3></td>
    <td><code>CM-04</code></td><td>Card Values & Game Rules</td><td>Why the ace belongs to the game</td></tr>
    <tr><td><code>CM-05</code></td><td>Soft Hands</td><td>Computing a hand with two answers</td></tr>
    <tr><td><code>CM-06</code></td><td>Card Conservation</td><td>52 cards in exactly one place at any time</td></tr>
    <tr><td><code>CM-07</code></td><td>Hidden Information</td><td>Views of the same table</td></tr>
    <!-- Implementation -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Implementation</h3></td>
    <td><code>IM-08</code></td><td>Blackjack in Java & Python</td><td>Deck, hand and one round of blackjack</td></tr>
    <tr><td><code>IM-09</code></td><td>Shuffle Uniformity Test</td><td>24 orders of 4 cards, 1 million times</td></tr>
    <!-- Extensions -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Extensions</h3></td>
    <td><code>EX-10</code></td><td>Multi-Deck Shoes</td><td>What changes for a casino shoe</td></tr>
    <tr><td><code>EX-11</code></td><td>Poker Hand Evaluation</td><td>2,598,960 hands in a table</td></tr>
    <tr><td><code>EX-12</code></td><td>Provably Fair Shuffling</td><td>Commitments published before the game</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-13</code></td><td>Shuffle Lab</td><td>Bias of the wrong loop, counted</td></tr>
    <tr><td><code>RF-14</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Byte**: Suit and rank in 6 bits
- [L1] **Deck**: An order out of 52 factorial
- [L2] **Hand**: Cards that only the owner may see
- [L3] **Game**: Rules that give a card its value
- [L4] **Casino**: Money that depends on the shuffle

## Reference deck
52 cards of 1 byte each, a shuffle, and a table with blackjack or poker

## Running example
An ace and a 6 are 17, and the next card is a 10
