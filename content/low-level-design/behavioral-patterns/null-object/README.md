<!-- HP-05.62 | plan | S -->
# Null Object
`HP-05.62` [Low-Level Design](../../README.md) › Design Patterns › Behavioral Patterns

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

An object that does nothing can replace a hundred null checks. The page goes from address 0 to a payment system where the harmless stand-in was used in production.

**Needs**: [Null Safety](../../../languages-compilers/safety-guarantees/null-safety/README.md). **Leads to**: [Strategy](../strategy/README.md), [Algebraic Data Types](../../../languages-compilers/types-paradigms/algebraic-data-types/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Neutral Behaviour -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Neutral Behaviour</h3></td>
    <td><code>NB-01</code></td><td>Null Page</td><td>How the hardware catches a null, and when it can't</td></tr>
    <tr><td><code>NB-02</code></td><td>Identity Elements</td><td>Why NoDiscount must return 0 and not "none"</td></tr>
    <tr><td><code>NB-03</code></td><td>Null Check Elimination</td><td>Which branches disappear and where</td></tr>
    <tr><td><code>NB-04</code></td><td>Nil Receivers</td><td>A method that works on nothing at all</td></tr>
    <!-- Silent Failures -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Silent Failures</h3></td>
    <td><code>SF-05</code></td><td>No-Op Payment Client</td><td>How a missing setting made every charge succeed</td></tr>
    <tr><td><code>SF-06</code></td><td>Missing vs Unknown vs Failed</td><td>Three nothings that need three answers</td></tr>
    <tr><td><code>SF-07</code></td><td>Stand-In Visibility</td><td>Counting and naming the no-op at start-up so that it's loud</td></tr>
    <!-- Alternatives to Null Object -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Alternatives to Null Object</h3></td>
    <td><code>AT-08</code></td><td>Option Types</td><td>What a type gives that a silent object can't</td></tr>
    <tr><td><code>AT-09</code></td><td>/dev/null & Empty Collections</td><td>The null objects everyone uses</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-10</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-11</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Address 0**: A page that is never mapped, so that a mistake traps
- [L1] **Empty method**: A call that returns at once
- [L2] **Neutral value**: 0 for a sum, 1 for a product, an empty list for a loop
- [L3] **Service**: A stand-in that production may be using right now

## Reference stand-in
NoOpMetrics with 4 empty methods, used in tests and when metrics are switched off

## Running example
A discount lookup finds nothing and returns NoDiscount instead of null
