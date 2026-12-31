<!-- HP-05.147 | plan | S -->
# Building H2O Molecule
`HP-05.147` [Low-Level Design](../../README.md) › LLD Practice Problems › Concurrency Problems

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Two hydrogen threads and one oxygen thread must meet and leave together, again and again. The page goes from two counters to services that form batches from different kinds of requests.

**Needs**: [Semaphores](../../synchronization-primitives/semaphores/README.md), [Barriers & Latches](../../synchronization-primitives/barriers-latches/README.md). **Leads to**: [Producer-Consumer Pattern](../../concurrency-patterns/producer-consumer-pattern/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Group Formation -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Group Formation</h3></td>
    <td><code>GF-01</code></td><td>Grouping Invariant</td><td>What every three outputs in a row must contain</td></tr>
    <tr><td><code>GF-02</code></td><td>Admission Permits</td><td>Why counting to 3 isn't enough</td></tr>
    <!-- Solutions -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Solutions</h3></td>
    <td><code>SO-03</code></td><td>Semaphores and Barrier</td><td>Two permits, one permit and a meeting of three</td></tr>
    <tr><td><code>SO-04</code></td><td>Barrier Action</td><td>Giving permits back at the only safe moment</td></tr>
    <tr><td><code>SO-05</code></td><td>Leader Thread</td><td>Oxygen collects two hydrogens and releases them</td></tr>
    <!-- Faults -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Faults</h3></td>
    <td><code>FA-06</code></td><td>Barging Atom</td><td>An early release that puts four atoms in one molecule</td></tr>
    <tr><td><code>FA-07</code></td><td>Leftover Atoms</td><td>201 hydrogens, and a program that has to end</td></tr>
    <tr><td><code>FA-08</code></td><td>Broken Barrier</td><td>One interrupted atom and two that must be told</td></tr>
    <!-- Generalisation -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Generalisation</h3></td>
    <td><code>GE-09</code></td><td>Arbitrary Recipes</td><td>C2H6O with the same code</td></tr>
    <tr><td><code>GE-10</code></td><td>Batch Matching in Services</td><td>Riders and orders, players and teams</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-11</code></td><td>Complete Solutions</td><td>Java and Python, with a checker over 300 outputs</td></tr>
    <tr><td><code>RF-12</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Permit**: Two for hydrogen, one for oxygen
- [L1] **Meeting**: Three threads at one point
- [L2] **Generation**: This molecule and not the next one
- [L3] **Batch**: Groups with a fixed recipe

## Reference run
200 hydrogen and 100 oxygen threads that arrive in random order

## Running example
Arrival H H H O, and the third H must wait for the next molecule
