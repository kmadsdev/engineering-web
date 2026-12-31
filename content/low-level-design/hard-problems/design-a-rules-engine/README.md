<!-- HP-05.143 | plan | M -->
# Design a Rules Engine
`HP-05.143` [Low-Level Design](../../README.md) › LLD Practice Problems › Hard Problems

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Moving rules out of the code moves the bugs too, unless order, conflicts and tests move with them. The page goes from one condition to 2,000 rules that decide about credit.

**Needs**: [Interpreter](../../behavioral-patterns/interpreter/README.md), [Specification](../../application-patterns/specification/README.md). **Leads to**: [Chain of Responsibility](../../behavioral-patterns/chain-of-responsibility/README.md), [Strategy](../../behavioral-patterns/strategy/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Rule Model -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Rule Model</h3></td>
    <td><code>RM-01</code></td><td>Facts</td><td>60 inputs, their types and what a missing one means</td></tr>
    <tr><td><code>RM-02</code></td><td>Rule Representation</td><td>Trees as data, with an exact JSON example</td></tr>
    <tr><td><code>RM-03</code></td><td>Decision Tables</td><td>When rows are better than expressions, and gaps that a tool can find</td></tr>
    <tr><td><code>RM-04</code></td><td>Conflict Resolution</td><td>Allow against review, by priority, by strictness or by score</td></tr>
    <!-- Evaluation -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Evaluation</h3></td>
    <td><code>EV-05</code></td><td>Linear Evaluation</td><td>400 rules times 500 payments, computed</td></tr>
    <tr><td><code>EV-06</code></td><td>Condition Indexing</td><td>Skipping rules whose country can't match</td></tr>
    <tr><td><code>EV-07</code></td><td>Rete Algorithm</td><td>Remembering partial matches, and the memory it takes</td></tr>
    <tr><td><code>EV-08</code></td><td>Forward Chaining</td><td>Rules that create facts for other rules, and when it ends</td></tr>
    <tr><td><code>EV-09</code></td><td>Lazy Facts</td><td>Not asking a 15 ms service until a rule needs it</td></tr>
    <!-- Safe Execution -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Safe Execution</h3></td>
    <td><code>SE-10</code></td><td>Sandboxed Expressions</td><td>What a rule must not be able to call</td></tr>
    <tr><td><code>SE-11</code></td><td>Evaluation Budget</td><td>A limit on steps, and the answer when it's reached</td></tr>
    <!-- Rule Life Cycle -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Rule Life Cycle</h3></td>
    <td><code>RL-12</code></td><td>Versioned Rule Sets</td><td>Which 400 rules decided on 3 March</td></tr>
    <tr><td><code>RL-13</code></td><td>Shadow Evaluation</td><td>Running new rules beside the old ones on live payments</td></tr>
    <tr><td><code>RL-14</code></td><td>Backtesting</td><td>Last month's payments against tomorrow's rules</td></tr>
    <tr><td><code>RL-15</code></td><td>Decision Trace</td><td>Reasons that a customer and an auditor can read</td></tr>
    <!-- Implementation -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Implementation</h3></td>
    <td><code>IM-16</code></td><td>Rules Engine Implementation</td><td>Parser, index, conflicts and trace in Java and Python</td></tr>
    <tr><td><code>IM-17</code></td><td>Index Equivalence Test</td><td>Fast and slow evaluation must always agree</td></tr>
    <!-- Ownership -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Ownership</h3></td>
    <td><code>OW-18</code></td><td>Rule Sprawl</td><td>2,000 rules, of which 700 never fire</td></tr>
    <tr><td><code>OW-19</code></td><td>Rules or Code</td><td>The point at which a table has become a programming language</td></tr>
    <tr><td><code>OW-20</code></td><td>Bad Rule Rollback</td><td>One comma that blocks all payments, and how fast it can be undone</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-21</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-22</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Condition**: One comparison on one fact
- [L1] **Rule**: Conditions, a result and a priority
- [L2] **Rule set**: A version that was tested as a whole
- [L3] **Network**: Shared conditions computed once
- [L4] **Decision**: A result with its reasons
- [L5] **Organization**: Analysts who write rules, and people who answer for them

## Reference engine
Fraud check with 400 rules, 60 facts per payment, 500 payments per second, 20 ms allowed

## Running example
Payment 9001 of 840 euros from a new device matches 3 rules, one says allow, two say review
