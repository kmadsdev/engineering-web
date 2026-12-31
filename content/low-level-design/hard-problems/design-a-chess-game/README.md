<!-- HP-05.134 | plan | L -->
# Design a Chess Game
`HP-05.134` [Low-Level Design](../../README.md) › LLD Practice Problems › Hard Problems

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Moving pieces is simple, but legality depends on the king, on history and on the clock. The page goes from one bit on a 64-bit board to a site with a million games per hour.

**Needs**: [Polymorphism](../../four-pillars/polymorphism/README.md), [Design Tic-Tac-Toe](../../easy-problems/design-tic-tac-toe/README.md). **Leads to**: [Command](../../behavioral-patterns/command/README.md), [Memento](../../behavioral-patterns/memento/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Board Representation -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Board Representation</h3></td>
    <td><code>BR-01</code></td><td>Mailbox Board</td><td>One array of 64 squares and how pieces walk off its edge</td></tr>
    <tr><td><code>BR-02</code></td><td>Bitboards</td><td>Twelve 64-bit numbers, and all pawn pushes in two instructions</td></tr>
    <tr><td><code>BR-03</code></td><td>Position State</td><td>The five facts a picture of the board doesn't show</td></tr>
    <tr><td><code>BR-04</code></td><td>Zobrist Hashing</td><td>One 64-bit key that changes with a few XORs per move</td></tr>
    <tr><td><code>BR-05</code></td><td>FEN Notation</td><td>A whole position in one line of text</td></tr>
    <!-- Move Generation -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Move Generation</h3></td>
    <td><code>MG-06</code></td><td>Pseudo-Legal Moves</td><td>Steps, slides and jumps before anyone asks about the king</td></tr>
    <tr><td><code>MG-07</code></td><td>Sliding Pieces</td><td>Rays, blockers and what magic bitboards look up</td></tr>
    <tr><td><code>MG-08</code></td><td>Attack Detection</td><td>Whether a square is attacked, asked from the square outwards</td></tr>
    <tr><td><code>MG-09</code></td><td>Pins and Checks</td><td>Why a legal-looking rook move may expose the king</td></tr>
    <!-- Special Rules -->
    <tr><td rowspan="7" align="left" valign="middle">
    <h3>Special Rules</h3></td>
    <td><code>SR-10</code></td><td>Castling</td><td>Five conditions, of which two depend on the past</td></tr>
    <tr><td><code>SR-11</code></td><td>En Passant</td><td>A right that lives for one move, and the pin nobody tests</td></tr>
    <tr><td><code>SR-12</code></td><td>Promotion</td><td>One pawn step that is four moves</td></tr>
    <tr><td><code>SR-13</code></td><td>Threefold Repetition</td><td>When two positions count as the same</td></tr>
    <tr><td><code>SR-14</code></td><td>Fifty-Move Rule</td><td>A counter that every capture resets</td></tr>
    <tr><td><code>SR-15</code></td><td>Checkmate and Stalemate</td><td>No legal move, with two very different results</td></tr>
    <tr><td><code>SR-16</code></td><td>Dead Positions</td><td>Draws that follow from the material alone</td></tr>
    <!-- Object Model -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Object Model</h3></td>
    <td><code>OM-17</code></td><td>Piece Hierarchy</td><td>Why Bishop as a subclass can't answer whether its move is legal</td></tr>
    <tr><td><code>OM-18</code></td><td>Move Object</td><td>What make and unmake need, and what notation adds</td></tr>
    <tr><td><code>OM-19</code></td><td>Rules, Game and Clock</td><td>Three responsibilities that beginners put in one class</td></tr>
    <!-- Implementation -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Implementation</h3></td>
    <td><code>IM-20</code></td><td>Chess Rules Engine Implementation</td><td>A complete rule engine in Java and Python</td></tr>
    <tr><td><code>IM-21</code></td><td>Perft Tests</td><td>Counting positions, 20, 400, 8,902, 197,281, against known totals</td></tr>
    <tr><td><code>IM-22</code></td><td>Make and Unmake</td><td>Changing one board against copying it, measured</td></tr>
    <tr><td><code>IM-23</code></td><td>Algebraic Notation</td><td>Why "Nbd2" needs all other knights</td></tr>
    <!-- Playing -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Playing</h3></td>
    <td><code>PL-24</code></td><td>Chess Clocks</td><td>Increment, network delay and who loses on time</td></tr>
    <tr><td><code>PL-25</code></td><td>Computer Opponent</td><td>Alpha-beta search in 60 lines, and where strength comes from</td></tr>
    <tr><td><code>PL-26</code></td><td>UCI Protocol</td><td>How a program talks to Stockfish</td></tr>
    <!-- Online Service -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Online Service</h3></td>
    <td><code>OS-27</code></td><td>Server-Side Validation</td><td>Why the client is never believed</td></tr>
    <tr><td><code>OS-28</code></td><td>Reconnects and Premoves</td><td>Moves that arrive late, twice or early</td></tr>
    <tr><td><code>OS-29</code></td><td>Game Storage</td><td>Bytes per game with one byte per move, and a million games per hour</td></tr>
    <tr><td><code>OS-30</code></td><td>Cheat Detection</td><td>What move choice and timing reveal</td></tr>
    <!-- Extensions -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Extensions</h3></td>
    <td><code>EX-31</code></td><td>Chess960</td><td>What random starting positions do to castling code</td></tr>
    <tr><td><code>EX-32</code></td><td>Variant Rules</td><td>Which parts change for three-check or atomic chess</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-33</code></td><td>Perft Lab</td><td>Node counts and speed on an M1, with output</td></tr>
    <tr><td><code>RF-34</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-35</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Bit**: One square in a 64-bit number
- [L1] **Piece**: A pattern of steps, not a class with secrets
- [L2] **Move**: From, to, and what must be restored
- [L3] **Position**: Board, turn, castling rights, en passant square, counters
- [L4] **Game**: Positions, clocks and a result
- [L5] **Engine**: Millions of positions per second
- [L6] **Site**: Games, spectators and cheaters

## Reference position
The starting position and Kiwipete, a test position with castling, pins and en passant

## Running example
White castles in Kiwipete, Black answers with a capture en passant, and both are taken back
