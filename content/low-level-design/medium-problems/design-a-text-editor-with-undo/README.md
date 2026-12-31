<!-- HP-05.130 | plan | L -->
# Design a Text Editor with Undo
`HP-05.130` [Low-Level Design](../../README.md) › LLD Practice Problems › Medium Problems

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

An editor must change the middle of a huge text 60 times per second and remember every step. The page goes from one byte moved in a gap to two people who type in the same sentence.

**Needs**: [Command](../../behavioral-patterns/command/README.md), [Memento](../../behavioral-patterns/memento/README.md), [Character Encoding (UTF-8)](../../../languages-compilers/data-representation/character-encoding/README.md). **Leads to**: [Design a Spreadsheet (Excel)](../../hard-problems/design-a-spreadsheet/README.md), [Immutable Objects](../../building-blocks/immutable-objects/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Text Buffers -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Text Buffers</h3></td>
    <td><code>TB-01</code></td><td>Contiguous String</td><td>50 MB moved per letter, and how long that takes</td></tr>
    <tr><td><code>TB-02</code></td><td>Gap Buffer</td><td>Why Emacs is fast until you jump</td></tr>
    <tr><td><code>TB-03</code></td><td>Piece Table</td><td>How the original never changes, step by step</td></tr>
    <tr><td><code>TB-04</code></td><td>Ropes</td><td>Balanced trees with counts of letters and lines</td></tr>
    <tr><td><code>TB-05</code></td><td>VS Code Piece Tree</td><td>Pieces in a red-black tree since 2018, and the array of lines it replaced</td></tr>
    <!-- Position Lookup -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Position Lookup</h3></td>
    <td><code>PL-06</code></td><td>Line Index</td><td>Counting line breaks in a tree</td></tr>
    <tr><td><code>PL-07</code></td><td>Bytes, Code Points & Columns</td><td>Which "column 7" the cursor means</td></tr>
    <tr><td><code>PL-08</code></td><td>Grapheme Clusters</td><td>One family of four in 25 bytes, and where the cursor may stand</td></tr>
    <tr><td><code>PL-09</code></td><td>Anchors & Markers</td><td>Selections, breakpoints and errors after an insert</td></tr>
    <!-- Undo History -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Undo History</h3></td>
    <td><code>UH-10</code></td><td>Edit Records</td><td>Three fields that make undo exact</td></tr>
    <tr><td><code>UH-11</code></td><td>Undo Grouping</td><td>When letters join into a step</td></tr>
    <tr><td><code>UH-12</code></td><td>Linear Undo vs Undo Tree</td><td>Losing the future, or keeping a tree as Vim does</td></tr>
    <tr><td><code>UH-13</code></td><td>Selection Restore</td><td>What a step must remember besides text</td></tr>
    <tr><td><code>UH-14</code></td><td>Compound Edits</td><td>One step with many edits, applied from the end</td></tr>
    <tr><td><code>UH-15</code></td><td>Undo Memory Limit</td><td>A limit in bytes, not in steps</td></tr>
    <!-- Rendering -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Rendering</h3></td>
    <td><code>RE-16</code></td><td>Viewport Rendering</td><td>What is computed for a file of 1.2 million</td></tr>
    <tr><td><code>RE-17</code></td><td>Background Highlighting</td><td>Colors, search and checks on an old version of the text</td></tr>
    <!-- File Persistence -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>File Persistence</h3></td>
    <td><code>FP-18</code></td><td>Atomic Save</td><td>How a crash can't take the file</td></tr>
    <tr><td><code>FP-19</code></td><td>Dirty Indicator</td><td>When the dot in the title disappears</td></tr>
    <tr><td><code>FP-20</code></td><td>External File Changes</td><td>Three versions and a question</td></tr>
    <!-- Implementation -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Implementation</h3></td>
    <td><code>IM-21</code></td><td>Text Editor in Java & Python</td><td>Piece table, history and line index</td></tr>
    <tr><td><code>IM-22</code></td><td>Randomized Edit Test</td><td>A test that finds every wrong offset</td></tr>
    <tr><td><code>IM-23</code></td><td>Buffer Benchmark</td><td>Local typing and random jumps in 100 MB</td></tr>
    <!-- Extensions -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Extensions</h3></td>
    <td><code>EX-24</code></td><td>Multiple Cursors</td><td>Edits that shift each other</td></tr>
    <tr><td><code>EX-25</code></td><td>Collaborative Undo</td><td>Undo only my own change, and where shared editing has its own page</td></tr>
    <tr><td><code>EX-26</code></td><td>Macros & Plugins</td><td>Commands that others write</td></tr>
    <tr><td><code>EX-27</code></td><td>Huge Files</td><td>Files that shouldn't be loaded at all</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-28</code></td><td>Buffer Comparison Table</td><td>Cost of insert, jump, line lookup and memory for 5 structures</td></tr>
    <tr><td><code>RF-29</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-30</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Byte**: One letter, or a quarter of an emoji
- [L1] **Buffer**: Where text lies so that inserting is cheap
- [L2] **Line**: A number that must be found in a million
- [L3] **Edit**: A position, a removed text and an inserted text
- [L4] **History**: A stack that may become a tree
- [L5] **Screen**: 60 lines in 16.7 ms
- [L6] **Shared document**: Two histories in one text

## Reference text
server.log with 100 MB and 1.2 million lines, plus a source file of 40 KB

## Running example
Insert "not " at line 600,000, delete a word, undo twice, redo once, undo and type something else
