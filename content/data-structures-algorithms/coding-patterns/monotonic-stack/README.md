<!-- HP-04.69 | plan | S -->
# Monotonic Stack
`HP-04.69` [Data Structures & Algorithms](../../README.md) › Problem Solving › Coding Patterns

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

People in a line can't see past someone taller, so the shorter ones in between can be forgotten. The page goes from one pop, which is an answer found, to the sort function of Python, which decides its merges with such a stack.

**Needs**: [Stacks](../../linear-structures/stacks/README.md). **Leads to**: [Sliding Window](../sliding-window/README.md), [Merge Sort](../../sorting-selection/merge-sort/README.md), [Suffix Arrays & Suffix Trees](../../text-algorithms/suffix-arrays-suffix-trees/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Stack Invariant -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Stack Invariant</h3></td>
    <td><code>SI-01</code></td><td>Monotonic Invariant</td><td>Why the stack is always sorted without sorting</td></tr>
    <tr><td><code>SI-02</code></td><td>Amortized Linear Time</td><td>Every value moves twice, the proof that a loop inside a loop is linear</td></tr>
    <tr><td><code>SI-03</code></td><td>Strict vs Non-Strict Comparison</td><td>How equal values decide between &lt; and &lt;=</td></tr>
    <!-- Stack Performance -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Stack Performance</h3></td>
    <td><code>SP-04</code></td><td>Stack Depth & Branches</td><td>A shallow stack in L1, and pops that are hard to predict</td></tr>
    <!-- Next-Greater Problems -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Next-Greater Problems</h3></td>
    <td><code>NG-05</code></td><td>Next Greater Element</td><td>Days until it's warmer, six temperatures, each push and pop</td></tr>
    <tr><td><code>NG-06</code></td><td>Largest Rectangle in a Histogram</td><td>Both borders of every bar in one pass</td></tr>
    <tr><td><code>NG-07</code></td><td>Remove K Digits</td><td>Greedy choice made by a stack</td></tr>
    <!-- Trees, Sorts & Texts -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Trees, Sorts & Texts</h3></td>
    <td><code>TS-08</code></td><td>Cartesian Trees</td><td>The tree inside an array, and range minimum in constant time</td></tr>
    <tr><td><code>TS-09</code></td><td>Powersort Merge Stack</td><td>Python's sort() keeps runs with rising powers until a lower one arrives</td></tr>
    <tr><td><code>TS-10</code></td><td>LCP Intervals</td><td>Finding every repeated phrase from shared prefix lengths</td></tr>
    <!-- Stack vs Deque -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Stack vs Deque</h3></td>
    <td><code>SV-11</code></td><td>Bottom Removal</td><td>When old items must leave too, a deque takes over, as in windows</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-12</code></td><td>Monotonic Stack Variants</td><td>Next or previous, larger or smaller, with the compare for each</td></tr>
    <tr><td><code>RF-13</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Compare**: Is the newcomer larger than the top
- [L1] **Pop**: Someone just got an answer and leaves
- [L2] **Stack**: Only those who still wait, in falling order
- [L3] **Pass**: At most 2n moves for n values
- [L4] **Tree**: The same pops draw a hierarchy of minima
- [L5] **Library**: A sort that chooses its merge order this way

## Reference input
1,000,000 daily temperatures of 4 bytes, on REF-M

## Running example
Temperatures 21, 19, 18, 22, 20, 25, and how many days until a warmer one
