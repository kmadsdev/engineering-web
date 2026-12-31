<!-- HP-05.34 | plan | S -->
# Tell, Don't Ask
`HP-05.34` [Low-Level Design](../../README.md) › Design Principles › Coupling & Cohesion

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Code that asks for data, decides and writes back spreads one rule over many callers, and opens a race. The page goes from a check and a store in two threads to SQL that decides next to the row.

**Needs**: [Encapsulation](../../four-pillars/encapsulation/README.md). **Leads to**: [Command-Query Separation](../command-query-separation/README.md), [Race Conditions & Critical Sections](../../concurrency-basics/race-conditions-critical-sections/README.md), [Actor Model](../../execution-models/actor-model/README.md), [Law of Demeter](../law-of-demeter/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Check-Then-Act -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Check-Then-Act</h3></td>
    <td><code>CT-01</code></td><td>Stale Reads</td><td>How the answer of isFree grows old before you reserve</td></tr>
    <tr><td><code>CT-02</code></td><td>Scattered Decision Logic</td><td>How to find one rule that lives in 12 callers</td></tr>
    <!-- Commanding Objects -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Commanding Objects</h3></td>
    <td><code>CO-03</code></td><td>Result Types for Refusal</td><td>Refusal as a result, not as a surprise</td></tr>
    <tr><td><code>CO-04</code></td><td>Conditional UPDATE Statements</td><td>The same idea one level down</td></tr>
    <tr><td><code>CO-05</code></td><td>Message Passing</td><td>How actors make asking impossible</td></tr>
    <!-- Query Exceptions -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Query Exceptions</h3></td>
    <td><code>QE-06</code></td><td>Read Models</td><td>Why queries are honest work</td></tr>
    <tr><td><code>QE-07</code></td><td>Overloaded Objects</td><td>What happens when an object learns to print, mail and bill</td></tr>
    <tr><td><code>QE-08</code></td><td>Domain Services</td><td>Where a rule goes that belongs to none of them</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-09</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-10</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Two instructions**: A read and a write with a gap between them
- [L1] **Method**: One call that decides and acts
- [L2] **Object**: The only place that knows the rule
- [L3] **Statement**: UPDATE with a WHERE that decides in the database
- [L4] **Service**: A command instead of a read followed by a write

## Reference object
A seat map with 180 seats, asked by callers or told to reserve

## Running example
Two threads want seat 14C, first by asking isFree, then by telling reserve
