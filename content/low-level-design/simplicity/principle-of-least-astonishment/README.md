<!-- HP-05.24 | plan | S -->
# Principle of Least Astonishment
`HP-05.24` [Low-Level Design](../../README.md) › Design Principles › Simplicity

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

An API that surprises people is a bug even when it follows its documentation. The page goes from what 0 means to a function to a payment screen that sent 900 million dollars by mistake.

**Leads to**: [Command-Query Separation](../../coupling-cohesion/command-query-separation/README.md), [Backward Compatibility & Editions](../../../languages-compilers/language-evolution/backward-compatibility-editions/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- API Surprises -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>API Surprises</h3></td>
    <td><code>AS-01</code></td><td>Lexicographic Array.sort</td><td>Why JavaScript puts 10 before 9, a default nobody would choose twice</td></tr>
    <tr><td><code>AS-02</code></td><td>Mutating vs Copying Methods</td><td>Does sort change my list, and how Python and Ruby names tell you</td></tr>
    <tr><td><code>AS-03</code></td><td>Expensive Getters</td><td>When a property takes 300 ms and cost is the surprise</td></tr>
    <tr><td><code>AS-04</code></td><td>Zero Timeouts</td><td>Never, immediately or forever, depending on the library</td></tr>
    <!-- Caller Expectations -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Caller Expectations</h3></td>
    <td><code>CE-05</code></td><td>API Usability Tests</td><td>Asking five colleagues to guess the output</td></tr>
    <tr><td><code>CE-06</code></td><td>API Consistency</td><td>When to repeat a known mistake inside one API</td></tr>
    <!-- Costly Defaults -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Costly Defaults</h3></td>
    <td><code>CD-07</code></td><td>Citibank Revlon Payment</td><td>How a screen with three checkboxes paid out 900 million dollars in 2020</td></tr>
    <tr><td><code>CD-08</code></td><td>Destructive Commands</td><td>rm -rf with an empty variable, and defaults for what can't be taken back</td></tr>
    <tr><td><code>CD-09</code></td><td>Frozen Misbehaviour</td><td>What to do with a surprise that has a million callers</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-10</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-11</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Value**: Zero, empty and missing, three things that get mixed up
- [L1] **Call**: What a name promises about effects and cost
- [L2] **API**: The same word means the same thing everywhere
- [L3] **Screen**: A default that acts on real money
- [L4] **Ecosystem**: A surprise that can't be fixed because code relies on it

## Reference functions
sort, reverse and sorted in Python, JavaScript and Ruby, applied to the list 10, 9, 1

## Running example
[10, 9, 1].sort() in JavaScript returns 1, 10, 9
