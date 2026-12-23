<!-- AD-07.19 | plan | M -->
# Architecture Decision Records (ADRs)
`AD-07.19` [System Design](../../README.md) › Design Process › Architecture Records

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A new hire asks why orders are stored twice, and nobody in the room knows. The page starts at that question, shows the one page that would have answered it, and ends with 200 records that let a company change its mind on purpose.

**Leads to**: [Quality Attribute Scenarios (ATAM)](../quality-attribute-scenarios/README.md), [Constraints & Assumptions](../../requirements/constraints-assumptions/README.md), [C4 Model](../c4-model/README.md), [Simplicity vs Flexibility](../../core-trade-offs/simplicity-vs-flexibility/README.md), [Reference Architectures](../reference-architectures/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Purpose -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Purpose</h3></td>
    <td><code>PU-01</code></td><td>Lost Rationale</td><td>What it costs when nobody knows</td></tr>
    <tr><td><code>PU-02</code></td><td>Architecturally Significant Decisions</td><td>The test of expensive to change</td></tr>
    <!-- Record Structure -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Record Structure</h3></td>
    <td><code>RS-03</code></td><td>Complete ADR Example</td><td>A complete record with its real reasoning</td></tr>
    <tr><td><code>RS-04</code></td><td>Context & Forces</td><td>Writing the context so that the answer isn't obvious yet</td></tr>
    <tr><td><code>RS-05</code></td><td>Rejected Alternatives</td><td>The half of the record that readers need most</td></tr>
    <tr><td><code>RS-06</code></td><td>Negative Consequences</td><td>A record without a downside is an advertisement</td></tr>
    <!-- Lifecycle -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Lifecycle</h3></td>
    <td><code>LI-07</code></td><td>Status & Supersession</td><td>Why records are replaced and never edited</td></tr>
    <tr><td><code>LI-08</code></td><td>Revisit Conditions</td><td>"Until 5,000 orders/min", written on the first day</td></tr>
    <tr><td><code>LI-09</code></td><td>Decision Makers & Dissent</td><td>Authors, reviewers, and the disagreement that must be written down</td></tr>
    <!-- Adoption -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Adoption</h3></td>
    <td><code>AO-10</code></td><td>Discoverability</td><td>Links from code, from alarms and from other records</td></tr>
    <tr><td><code>AO-11</code></td><td>ADR vs RFC vs Design Doc</td><td>Which one argues, which one decides, which one explains</td></tr>
    <tr><td><code>AO-12</code></td><td>Retrospective ADRs</td><td>How to recover the decisions of a system you inherited</td></tr>
    <tr><td><code>AO-13</code></td><td>Stale Decision</td><td>How a limit from 2019 blocked a team after its reason was gone</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-14</code></td><td>Template</td><td>A record you can copy, with one filled in</td></tr>
    <tr><td><code>RF-15</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Question**: "Why is it like this?" and silence
- [L1] **Force**: A fact that pushed towards one option
- [L2] **Record**: A page with context, decision, consequences
- [L3] **Chain**: A record that replaces a record
- [L4] **Repository**: 140 decisions next to the code
- [L5] **Company**: Decisions that outlive the people who made them

## Reference shop
Maré, 40 engineers, 140 records in 4 years, 31 of them replaced

## Running example
ADR-0042, "orders are copied into the search index", from the argument to the day it's replaced
