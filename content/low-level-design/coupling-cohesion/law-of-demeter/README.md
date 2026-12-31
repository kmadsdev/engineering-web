<!-- HP-05.33 | plan | S -->
# Law of Demeter
`HP-05.33` [Low-Level Design](../../README.md) › Design Principles › Coupling & Cohesion

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Each dot in a chain ties your code to one more class. The page goes from the four pointer loads behind a.b().c().d() to the null crash and the service call hidden in them.

**Needs**: [Encapsulation](../../four-pillars/encapsulation/README.md). **Leads to**: [Tell, Don't Ask](../tell-dont-ask/README.md), [Facade](../../structural-patterns/facade/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Structural Coupling -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Structural Coupling</h3></td>
    <td><code>SC-01</code></td><td>Pointer Chasing & Null Checks</td><td>What the machine does for one line with four hops</td></tr>
    <tr><td><code>SC-02</code></td><td>Structural Knowledge</td><td>The classes that the invoice now depends on</td></tr>
    <tr><td><code>SC-03</code></td><td>Fluent Interfaces</td><td>Why the dots of builders and streams don't break the rule</td></tr>
    <!-- Chain Shortening -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Chain Shortening</h3></td>
    <td><code>CS-04</code></td><td>Delegating Accessors</td><td>Moving the question, and the price in extra methods</td></tr>
    <tr><td><code>CS-05</code></td><td>Value Parameters</td><td>When the caller should hand over the value instead</td></tr>
    <tr><td><code>CS-06</code></td><td>Plain Data Structures</td><td>Why a JSON path through a record is allowed</td></tr>
    <!-- Evidence & Remote Calls -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Evidence & Remote Calls</h3></td>
    <td><code>ER-07</code></td><td>Empirical Studies</td><td>Whether the rule predicts bugs</td></tr>
    <tr><td><code>ER-08</code></td><td>Chatty Service Calls</td><td>Four hops at 2 ms each, one after the other</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-09</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-10</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Load**: Each hop is a pointer that may miss the cache
- [L1] **Null check**: Four places where the chain can break
- [L2] **Knowledge**: The caller knows the shape of four classes
- [L3] **Module**: A renamed method breaks 90 files
- [L4] **Network**: A hop that has become a remote call

## Reference chain
order.customer().address().country().vatRate(), four hops from Order to a number

## Running example
A guest order without a customer reaches the invoice code
