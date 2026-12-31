<!-- HP-05.145 | plan | S -->
# Print Zero Even Odd
`HP-05.145` [Low-Level Design](../../README.md) › LLD Practice Problems › Concurrency Problems

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

One thread prints zeros, one even and one odd numbers, and the output must be 0102030405. The page goes from a schedule on paper to controllers that decide who runs next.

**Needs**: [Print FooBar Alternately](../print-foobar-alternately/README.md). **Leads to**: [Fizz Buzz Multithreaded](../fizz-buzz-multithreaded/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Schedule -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Schedule</h3></td>
    <td><code>SC-01</code></td><td>State Sequence</td><td>Four states that repeat, written down before any code</td></tr>
    <tr><td><code>SC-02</code></td><td>Loop Bounds</td><td>How many zeros, odds and evens for n = 5 and n = 6</td></tr>
    <!-- Solutions -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Solutions</h3></td>
    <td><code>SO-03</code></td><td>Semaphore per Role</td><td>The zero thread as a switch</td></tr>
    <tr><td><code>SO-04</code></td><td>Single Condition with Broadcast</td><td>Three threads, one wake-up too many</td></tr>
    <tr><td><code>SO-05</code></td><td>Targeted Wake-Up</td><td>One condition per role, and counted wake-ups</td></tr>
    <!-- Faults -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Faults</h3></td>
    <td><code>FA-06</code></td><td>Termination</td><td>The thread that waits after the last number</td></tr>
    <tr><td><code>FA-07</code></td><td>Notify the Wrong Thread</td><td>How notify() makes all three sleep</td></tr>
    <tr><td><code>FA-08</code></td><td>Counter Ownership</td><td>Who may raise the number, and why no lock is needed</td></tr>
    <!-- Generalisation -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Generalisation</h3></td>
    <td><code>GE-09</code></td><td>Schedule Table</td><td>Any repeating order from one array of permits</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-10</code></td><td>Complete Solutions</td><td>Java and Python, with a test for n from 0 to 1,000</td></tr>
    <tr><td><code>RF-11</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Permit**: The right to print once
- [L1] **Schedule**: zero, odd, zero, even
- [L2] **Router**: The thread that decides who is next
- [L3] **Protocol**: A small state machine shared by three

## Reference run
n = 5, output 0102030405, three threads and three semaphores

## Running example
After the third zero, the odd thread must wake, and only that one
