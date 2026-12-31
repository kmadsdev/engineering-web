<!-- HP-05.142 | plan | L -->
# Design a Spreadsheet (Excel)
`HP-05.142` [Low-Level Design](../../README.md) › LLD Practice Problems › Hard Problems

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A spreadsheet is the most used programming language there is, and its runtime is a graph. The page goes from one 8-byte number to a workbook with a million formulas edited by 50 people.

**Needs**: [Topological Sort](../../../data-structures-algorithms/graph-algorithms/topological-sort/README.md), [Interpreter](../../behavioral-patterns/interpreter/README.md), [Observer](../../behavioral-patterns/observer/README.md). **Leads to**: [Design a Text Editor with Undo](../../medium-problems/design-a-text-editor-with-undo/README.md), [Design a Rules Engine](../design-a-rules-engine/README.md), [Directed Acyclic Graphs (DAGs)](../../../data-structures-algorithms/graphs/directed-acyclic-graphs/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Cell Storage -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Cell Storage</h3></td>
    <td><code>CS-01</code></td><td>Sparse Grid</td><td>17,179,869,184 places and 60,000 cells</td></tr>
    <tr><td><code>CS-02</code></td><td>Tiled Storage</td><td>Blocks of cells against a hash map, in bytes and in scan speed</td></tr>
    <tr><td><code>CS-03</code></td><td>Value Types</td><td>Number, text, boolean, error, empty, and what 1 + "2" is</td></tr>
    <tr><td><code>CS-04</code></td><td>Shared Formulas</td><td>9,000 copies of one formula stored once</td></tr>
    <!-- Formulas -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Formulas</h3></td>
    <td><code>FO-05</code></td><td>Formula Parsing</td><td>Precedence, ranges, and why -2^2 is 4 in Excel</td></tr>
    <tr><td><code>FO-06</code></td><td>Relative and Absolute References</td><td>What $A1 means after a copy three rows down</td></tr>
    <tr><td><code>FO-07</code></td><td>Reference Rewriting</td><td>Inserting a row in the middle of 9,000 formulas</td></tr>
    <tr><td><code>FO-08</code></td><td>Error Propagation</td><td>How #DIV/0! travels, and who stops it</td></tr>
    <!-- Recalculation -->
    <tr><td rowspan="9" align="left" valign="middle">
    <h3>Recalculation</h3></td>
    <td><code>RE-09</code></td><td>Dependency Graph</td><td>Edges from A1 to B1, C1 and D1, and where they are stored</td></tr>
    <tr><td><code>RE-10</code></td><td>Dirty Marking</td><td>Which cells may be wrong after one change</td></tr>
    <tr><td><code>RE-11</code></td><td>Topological Evaluation</td><td>Why C1 must not run before B1</td></tr>
    <tr><td><code>RE-12</code></td><td>Glitches</td><td>What a naive notification computes twice or wrong</td></tr>
    <tr><td><code>RE-13</code></td><td>Early Cutoff</td><td>Stopping when B1 comes out the same</td></tr>
    <tr><td><code>RE-14</code></td><td>Range Dependencies</td><td>One SUM over 100,000 cells without 100,000 edges</td></tr>
    <tr><td><code>RE-15</code></td><td>Circular References</td><td>Finding the circle, showing it, or iterating on purpose</td></tr>
    <tr><td><code>RE-16</code></td><td>Volatile Functions</td><td>NOW, RAND and formulas whose references move</td></tr>
    <tr><td><code>RE-17</code></td><td>Dynamic Arrays</td><td>A formula that fills its neighbors, and #SPILL!</td></tr>
    <!-- Numbers and Dates -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Numbers and Dates</h3></td>
    <td><code>ND-18</code></td><td>Floating-Point Display</td><td>Why 0.1 + 0.2 looks right and isn't</td></tr>
    <tr><td><code>ND-19</code></td><td>Excel 1900 Leap Year Bug</td><td>A copied bug that can't be fixed any more</td></tr>
    <tr><td><code>ND-20</code></td><td>Automatic Conversion</td><td>How genes became dates in published research</td></tr>
    <!-- Editing -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Editing</h3></td>
    <td><code>ED-21</code></td><td>Undo Records</td><td>What to store when one paste changes 5,000 cells</td></tr>
    <tr><td><code>ED-22</code></td><td>Fill and Paste</td><td>Copying a formula tree with shifted references</td></tr>
    <tr><td><code>ED-23</code></td><td>Structural Edits</td><td>Deleting column B while others point at it</td></tr>
    <!-- Implementation -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Implementation</h3></td>
    <td><code>IM-24</code></td><td>Spreadsheet Implementation</td><td>Parser, graph and recalculation in Java and Python</td></tr>
    <tr><td><code>IM-25</code></td><td>Full-Recalculation Oracle</td><td>Random edits compared with computing everything</td></tr>
    <tr><td><code>IM-26</code></td><td>Recalculation Benchmark</td><td>Chains, fans and ranges of 100,000 cells, measured</td></tr>
    <!-- Interaction -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Interaction</h3></td>
    <td><code>IN-27</code></td><td>Viewport Rendering</td><td>Drawing 40 rows of a million while the rest computes</td></tr>
    <tr><td><code>IN-28</code></td><td>Background Recalculation</td><td>Typing during a 3 s calculation</td></tr>
    <tr><td><code>IN-29</code></td><td>Parallel Recalculation</td><td>Running independent parts of the graph on 8 cores</td></tr>
    <!-- Collaboration -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Collaboration</h3></td>
    <td><code>CO-30</code></td><td>Concurrent Edits</td><td>Ana inserts a row while Bruno writes a formula below it</td></tr>
    <tr><td><code>CO-31</code></td><td>Server or Client Evaluation</td><td>Whose result counts with 50 people</td></tr>
    <!-- Incidents -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Incidents</h3></td>
    <td><code>IC-32</code></td><td>London Whale Model</td><td>A sum where a mean should have been, and what it hid</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-33</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-34</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Value**: A number of 8 bytes, a text, an error or nothing
- [L1] **Cell**: A value and perhaps a formula
- [L2] **Formula**: A small tree with references as leaves
- [L3] **Graph**: Who has to be computed again
- [L4] **Sheet**: 17 billion places, almost all empty
- [L5] **Workbook**: A program that nobody calls a program
- [L6] **Shared document**: 50 people in one graph

## Reference sheet
Budget with 1,048,576 rows by 16,384 columns, 60,000 filled cells and 9,000 formulas

## Running example
A1 changes from 10 to 12, with B1 = A1*2, C1 = A1+B1 and D1 = SUM(A1:C1)
