<!-- HP-05.44 | plan | S -->
# Adapter
`HP-05.44` [Low-Level Design](../../README.md) › Design Patterns › Structural Patterns

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

The easy part of an adapter is renaming methods, the hard part is what the two sides mean. The page goes from a swapped byte order to an anti-corruption layer around a 30-year-old billing system.

**Needs**: [Interfaces](../../building-blocks/interfaces/README.md). **Leads to**: [Facade](../facade/README.md), [Proxy](../proxy/README.md), [Bridge](../bridge/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Translation -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Translation</h3></td>
    <td><code>TR-01</code></td><td>Adapter Inlining</td><td>What the compiler leaves of a thin adapter</td></tr>
    <tr><td><code>TR-02</code></td><td>Error Mapping</td><td>How codes become exceptions without losing the cause</td></tr>
    <tr><td><code>TR-03</code></td><td>Callback & Future Conversion</td><td>When the two sides disagree about who waits</td></tr>
    <tr><td><code>TR-04</code></td><td>Mars Climate Orbiter</td><td>What an untranslated unit did to a mission in 1999</td></tr>
    <!-- Semantic Gaps -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Semantic Gaps</h3></td>
    <td><code>SG-05</code></td><td>Batch-to-Single Mismatch</td><td>Why 1,000 rows take 1,000 round trips now</td></tr>
    <tr><td><code>SG-06</code></td><td>Missing Guarantees</td><td>An adapter can't add atomicity to a system without it</td></tr>
    <!-- System Boundaries -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>System Boundaries</h3></td>
    <td><code>SB-07</code></td><td>Vendor SDK Wrappers</td><td>When wrapping an SDK pays and when it only hides features</td></tr>
    <tr><td><code>SB-08</code></td><td>Parallel-Run Migration</td><td>Running the old and new ledger side by side and comparing</td></tr>
    <tr><td><code>SB-09</code></td><td>Compatibility Shims</td><td>How Windows keeps programs from 1995 alive</td></tr>
    <tr><td><code>SB-10</code></td><td>Anti-Corruption Layer</td><td>How to see that the border leaks</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-11</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-12</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Unit**: Cents or euros, seconds or milliseconds
- [L1] **Signature**: Other names, other order of arguments
- [L2] **Meaning**: Errors, retries, null and time zones
- [L3] **Boundary**: One module that knows the foreign words
- [L4] **Migration**: Two systems that run side by side for a year

## Reference adapter
LegacyLedger with amounts in cents and error codes, behind a modern Ledger interface

## Running example
A charge of 12.50 goes through the adapter, and the old side answers with error 17
