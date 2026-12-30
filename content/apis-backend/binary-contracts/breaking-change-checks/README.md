<!-- ENG-14.43 | plan | M -->
# Breaking-Change Checks
`ENG-14.43` [Backend & APIs](../../README.md) › API Contracts › Binary Contracts

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A checker compares today's contract with the one your clients were built on, and refuses the merge when an old reader would fail. The page goes from one renumbered field to a gate for every repository, and to the breaks that no file shows.

**Needs**: [Backward Compatibility](../../contract-design/backward-compatibility/README.md), [Field Numbers & the Wire Format](../field-numbers-the-wire-format/README.md). **Leads to**: [Contract Tests](../../../engineering-craft/test-levels/contract-tests/README.md), [Quality Gates](../../../devops-platform/continuous-integration/quality-gates/README.md), [Schema Registry & Evolution](../../../data-engineering/serialization-formats/schema-registry-evolution/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Contract Comparison -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Contract Comparison</h3></td>
    <td><code>CC-01</code></td><td>Schema Diff</td><td>How a tool finds a rename when all it sees is a removal and an addition</td></tr>
    <tr><td><code>CC-02</code></td><td>Strictness Levels</td><td>Wire, JSON, package and file, and what each protects</td></tr>
    <tr><td><code>CC-03</code></td><td>Baseline Selection</td><td>Main branch, last release or whatever is still running</td></tr>
    <tr><td><code>CC-04</code></td><td>OpenAPI Rules</td><td>Why the same change is safe in an answer and breaking in a request</td></tr>
    <!-- Blind Spots -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Blind Spots</h3></td>
    <td><code>BS-05</code></td><td>Semantic Changes</td><td>Why cents that become euros pass every check</td></tr>
    <tr><td><code>BS-06</code></td><td>Behavioral Changes</td><td>Tighter validation, new errors, slower answers</td></tr>
    <tr><td><code>BS-07</code></td><td>Traffic Replay</td><td>What replaying recorded requests finds that the file doesn't</td></tr>
    <tr><td><code>BS-08</code></td><td>Consumer-Driven Contracts</td><td>When the callers' expectations are the better gate</td></tr>
    <!-- Pipeline Gate -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Pipeline Gate</h3></td>
    <td><code>PG-09</code></td><td>Pull Request Walkthrough</td><td>The pull request from first run to merge</td></tr>
    <tr><td><code>PG-10</code></td><td>Approved Exceptions</td><td>How to sign, announce and expire an exception</td></tr>
    <tr><td><code>PG-11</code></td><td>Legacy Contract Adoption</td><td>How to switch it on when 200 rules fail on the first day</td></tr>
    <tr><td><code>PG-12</code></td><td>Failures</td><td>A baseline that moved with the break, a check that everybody skipped</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-13</code></td><td>Rule Table</td><td>Which rule of which tool catches which change</td></tr>
    <tr><td><code>RF-14</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-15</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Difference**: One field that changed its number, name or type
- [L1] **Rule**: A statement about which reader fails
- [L2] **Baseline**: The version that clients really use
- [L3] **Pipeline**: A red cross on a pull request
- [L4] **Exception**: A break that somebody signed for
- [L5] **Recorded traffic**: What clients send, beyond what the file says
- [L6] **Organization**: The same rules for 300 repositories

## Reference gate
A pull request with 6 changes to orders.proto and openapi.yaml, 3 of them breaking

## Running example
Someone renames total to amount, which is safe in binary and breaks in JSON
