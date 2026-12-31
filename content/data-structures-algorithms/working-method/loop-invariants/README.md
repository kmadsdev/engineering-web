<!-- HP-04.84 | plan | S -->
# Loop Invariants
`HP-04.84` [Data Structures & Algorithms](../../README.md) › Problem Solving › Working Method

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A loop has countless possible rounds, and one sentence can cover them all. The page writes that sentence for four real loops, down to the round where a famous library broke its own, and shows a kernel that refuses programs whose loops it can't understand.

**Leads to**: [Binary Search](../../algorithm-paradigms/binary-search/README.md), [Two Pointers](../../coding-patterns/two-pointers/README.md), [Dry Runs](../dry-runs/README.md), [Merge Sort](../../sorting-selection/merge-sort/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Proof Structure -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Proof Structure</h3></td>
    <td><code>PS-01</code></td><td>Initialization & Maintenance</td><td>True before and true after, three obligations shown on gcd(48, 18)</td></tr>
    <tr><td><code>PS-02</code></td><td>Deriving Invariants</td><td>Weakening the result until it holds at the start</td></tr>
    <tr><td><code>PS-03</code></td><td>Loop Variants & Termination</td><td>A number that only falls, and the 3n + 1 loop where nobody knows</td></tr>
    <!-- Proved Loops -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Proved Loops</h3></td>
    <td><code>PL-04</code></td><td>Partition Invariant</td><td>Three regions in one array, with a picture for every line</td></tr>
    <tr><td><code>PL-05</code></td><td>Binary Search Invariant</td><td>Everything left is smaller, and bounds that follow from the sentence</td></tr>
    <tr><td><code>PL-06</code></td><td>Floating-Point Summation</td><td>What a sum of floats really promises</td></tr>
    <!-- Verified Libraries -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Verified Libraries</h3></td>
    <td><code>VL-07</code></td><td>Java LinkedList Overflow</td><td>More than 2³¹ items, and the counter that turned negative</td></tr>
    <tr><td><code>VL-08</code></td><td>Dual-Pivot Quicksort Proof</td><td>A sort that survived, and the invariant its comments had wrong</td></tr>
    <!-- Invariants in Daily Work -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Invariants in Daily Work</h3></td>
    <td><code>ID-09</code></td><td>Assertions</td><td>Checking in tests what's too slow for production</td></tr>
    <tr><td><code>ID-10</code></td><td>Code Review Questions</td><td>"What's true here?", asked at the top of every loop</td></tr>
    <tr><td><code>ID-11</code></td><td>eBPF Verifier</td><td>How Linux bounds a loop before it runs a loaded program</td></tr>
    <!-- Specification Errors -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Specification Errors</h3></td>
    <td><code>SE-12</code></td><td>Incomplete Postconditions</td><td>The wrong sentence, proved, as a sort that returns zeros is sorted</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-13</code></td><td>Invariant Catalog</td><td>Sentence, exit condition and falling number of 12 loops</td></tr>
    <tr><td><code>RF-14</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Assignment**: One line that breaks the sentence for a moment
- [L1] **Round**: True before, true after
- [L2] **Exit**: The sentence plus the exit condition is the result
- [L3] **Function**: A contract that callers can use
- [L4] **Verifier**: A machine that checks the argument
- [L5] **Kernel**: Code from strangers, accepted only with a proof

## Reference loops
gcd, binary search, partition and a sum, each under 10 lines of C

## Running example
gcd(48, 18), with the sentence checked after every round
