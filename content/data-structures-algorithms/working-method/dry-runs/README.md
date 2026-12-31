<!-- HP-04.85 | plan | S -->
# Dry Runs
`HP-04.85` [Data Structures & Algorithms](../../README.md) › Problem Solving › Working Method

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A dry run is a table with one column per variable and one row per step. The page plays the processor on nine lines that froze a music player worldwide on one day in 2008, and shows how tools now do the same thing with thousands of paths at once.

**Needs**: [Loop Invariants](../loop-invariants/README.md). **Leads to**: [Clarifying Inputs & Edge Cases](../clarifying-inputs-edge-cases/README.md), [Fuzz Testing](../../../engineering-craft/test-techniques/fuzz-testing/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Trace Tables -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Trace Tables</h3></td>
    <td><code>TT-01</code></td><td>Variable Tracking</td><td>One row per change, writing what is there, not what should be there</td></tr>
    <tr><td><code>TT-02</code></td><td>Zune Leap Year Bug</td><td>10,593 days, traced from 1980 to 2008 and shortened without cheating</td></tr>
    <tr><td><code>TT-03</code></td><td>Repeated States</td><td>Two equal rows at the same place in the code, so it never ends</td></tr>
    <!-- Input Selection -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Input Selection</h3></td>
    <td><code>IS-04</code></td><td>Boundary Days</td><td>Why day 365 and day 367 pass and day 366 doesn't</td></tr>
    <tr><td><code>IS-05</code></td><td>Minimal Inputs</td><td>Three items and a lie in the middle</td></tr>
    <tr><td><code>IS-06</code></td><td>Loop Boundary Cases</td><td>Zero rounds, one round and the last round find most loop errors</td></tr>
    <!-- Automated Tracing -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Automated Tracing</h3></td>
    <td><code>AT-07</code></td><td>Apple goto fail Bug</td><td>The duplicated line of 2014, seen by anyone who follows the arrows</td></tr>
    <tr><td><code>AT-08</code></td><td>Thread Interleavings</td><td>A race found by choosing the order of rows</td></tr>
    <tr><td><code>AT-09</code></td><td>Record & Replay Debugging</td><td>Recording a run and stepping backwards</td></tr>
    <tr><td><code>AT-10</code></td><td>Symbolic Execution</td><td>Symbolic execution solves for the input that breaks the code</td></tr>
    <!-- Mental Model Errors -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Mental Model Errors</h3></td>
    <td><code>MM-11</code></td><td>Hidden Machine Behavior</td><td>Overflow, evaluation order and optimizers that you didn't draw</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-12</code></td><td>Complete Trace</td><td>Every row for the last two years of the example, from a program</td></tr>
    <tr><td><code>RF-13</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Variable**: One column
- [L1] **Statement**: One row, one change
- [L2] **Branch**: The condition written out with real numbers
- [L3] **Trace**: The whole story of one input
- [L4] **Symbolic trace**: One row for many inputs
- [L5] **Fleet**: Thousands of devices that stop on the same morning

## Reference code
The year loop of the Zune 30, with day number 10,593 counted from 1 January 1980

## Running example
31 December 2008 enters the loop, and the last three rows of the table are equal
