<!-- HP-05.153 | plan | S -->
# Dining Philosophers
`HP-05.153` [Low-Level Design](../../README.md) › LLD Practice Problems › Concurrency Problems

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Everyone takes the left fork, and nobody ever eats again. The page goes from five lock words in a circle to a comparison of cures by meals per second and by who goes hungry.

**Needs**: [Deadlock](../../concurrency-challenges/deadlock/README.md), [Semaphores](../../synchronization-primitives/semaphores/README.md). **Leads to**: [Livelock](../../concurrency-challenges/livelock/README.md), [Starvation](../../concurrency-challenges/starvation/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Problem -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Problem</h3></td>
    <td><code>PR-01</code></td><td>Circular Wait</td><td>Five steps to a table where nothing moves</td></tr>
    <tr><td><code>PR-02</code></td><td>Dijkstra's Tape Drives</td><td>What the exam question of 1965 was about</td></tr>
    <!-- Cures -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Cures</h3></td>
    <td><code>CU-03</code></td><td>Resource Ordering</td><td>The one philosopher who starts on the right</td></tr>
    <tr><td><code>CU-04</code></td><td>Waiter Semaphore</td><td>Four at the table, and why four is enough</td></tr>
    <tr><td><code>CU-05</code></td><td>Try and Back Off</td><td>How five polite people starve together</td></tr>
    <tr><td><code>CU-06</code></td><td>State Array with Monitor</td><td>Eating only when both neighbors don't</td></tr>
    <tr><td><code>CU-07</code></td><td>Chandy-Misra</td><td>Clean forks, dirty forks and messages instead of locks</td></tr>
    <!-- Comparison -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Comparison</h3></td>
    <td><code>CO-08</code></td><td>Meals per Second</td><td>Five cures measured, against the best possible of two at a time</td></tr>
    <tr><td><code>CO-09</code></td><td>Fairness per Seat</td><td>Who eats least under each cure</td></tr>
    <tr><td><code>CO-10</code></td><td>Neighbor Starvation</td><td>Two who take turns around the one in the middle</td></tr>
    <!-- Real Shapes -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Real Shapes</h3></td>
    <td><code>RS-11</code></td><td>Two-Account Transfers</td><td>The same circle in a bank, and the page that owns it</td></tr>
    <tr><td><code>RS-12</code></td><td>Thousand Philosophers</td><td>What happens to each cure when the table grows</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-13</code></td><td>Complete Solutions</td><td>Java and C, with meals per philosopher</td></tr>
    <tr><td><code>RF-14</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Fork**: One mutex shared by two neighbors
- [L1] **Philosopher**: A thread that needs two at once
- [L2] **Table**: A circle of five
- [L3] **Solution**: One broken link in the circle
- [L4] **System**: Transfers, sockets and tape drives with the same shape

## Reference table
5 philosophers, 5 forks, 10 µs to eat, 10 µs to think, 10 s per run

## Running example
All five pick up their left fork in the same microsecond
