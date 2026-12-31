<!-- HP-05.67 | plan | S -->
# Specification
`HP-05.67` [Low-Level Design](../../README.md) › Design Patterns › Application Patterns

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A rule written as an object can be combined, translated and shown. The page goes from a predicate function to a loan refusal that must name its reasons.

**Needs**: [Repository](../repository/README.md), [Composite](../../structural-patterns/composite/README.md). **Leads to**: [Design a Rules Engine](../../hard-problems/design-a-rules-engine/README.md), [Interpreter](../../behavioral-patterns/interpreter/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Rule Reuse -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Rule Reuse</h3></td>
    <td><code>RR-01</code></td><td>Expression Trees vs Lambdas</td><td>Why code hides its meaning and can't become SQL</td></tr>
    <tr><td><code>RR-02</code></td><td>Query Translation</td><td>How LINQ and Django's Q build a query</td></tr>
    <tr><td><code>RR-03</code></td><td>Three-Valued Logic</td><td>NULL, or when memory says no and SQL says unknown</td></tr>
    <tr><td><code>RR-04</code></td><td>Refusal Reasons</td><td>Collecting reasons from the branches that failed</td></tr>
    <!-- Specification Limits -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Specification Limits</h3></td>
    <td><code>SL-05</code></td><td>Untranslatable Predicates</td><td>What to do with a check that calls a service</td></tr>
    <tr><td><code>SL-06</code></td><td>OR Conditions & Indexes</td><td>How a well-composed rule loses its index</td></tr>
    <tr><td><code>SL-07</code></td><td>Predicate Functions</td><td>When a named function is all you need</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-08</code></td><td>Rule Lab</td><td>One rule that filters a list and prints its SQL, compared on the same data</td></tr>
    <tr><td><code>RF-09</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Predicate**: A function from object to yes or no
- [L1] **Expression tree**: And, or and not as nodes
- [L2] **Query**: The same tree written as a WHERE clause
- [L3] **Explanation**: Which branch said no
- [L4] **Policy**: Rules that a regulator reads

## Reference rule
Eligible for free shipping: total of 50 or more, and domestic, and not on a blacklist

## Running example
The rule checks one order in memory and then finds 9,000 orders in SQL
