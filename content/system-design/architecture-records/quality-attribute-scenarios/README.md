<!-- AD-07.20 | plan | M -->
# Quality Attribute Scenarios (ATAM)
`AD-07.20` [System Design](../../README.md) › Design Process › Architecture Records

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

"It must be scalable" can't be tested, "at 3 times the orders, p99 stays under 300 ms with no code change" can. The page starts with one such sentence in six parts and ends with a two-day review that finds the risk before the money is spent.

**Needs**: [Non-Functional Requirements](../../requirements/non-functional-requirements/README.md). **Leads to**: [Architecture Decision Records (ADRs)](../architecture-decision-records/README.md), [Failure Mode & Effects Analysis (FMEA)](../../../reliability-performance/resilience-testing/failure-mode-effects-analysis/README.md), [Well-Architected Reviews](../../../cloud/cloud-models/well-architected-reviews/README.md), [Game Days](../../../reliability-performance/resilience-testing/game-days/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Scenarios -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Scenarios</h3></td>
    <td><code>SC-01</code></td><td>Scenario Parts</td><td>Source, stimulus, artifact, environment, response, measure</td></tr>
    <tr><td><code>SC-02</code></td><td>Vague to Measurable</td><td>Rewriting five vague wishes</td></tr>
    <tr><td><code>SC-03</code></td><td>Growth & Exploratory Scenarios</td><td>Asking about the load that nobody expects</td></tr>
    <!-- Utility Tree -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Utility Tree</h3></td>
    <td><code>UT-04</code></td><td>Importance & Difficulty Ranking</td><td>How 23 scenarios become the 6 worth a day</td></tr>
    <tr><td><code>UT-05</code></td><td>Stakeholder Voting</td><td>What changes when the business ranks and not the architect</td></tr>
    <!-- Analysis -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Analysis</h3></td>
    <td><code>AN-06</code></td><td>Scenario Walkthrough</td><td>Payday and a dark data center, step by step</td></tr>
    <tr><td><code>AN-07</code></td><td>Sensitivity Points</td><td>The one timeout that decides the response</td></tr>
    <tr><td><code>AN-08</code></td><td>Trade-Off Points</td><td>Synchronous copies, safer and slower by the same parameter</td></tr>
    <tr><td><code>AN-09</code></td><td>Risks & Non-Risks</td><td>Writing down why something is safe</td></tr>
    <!-- Practice -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Practice</h3></td>
    <td><code>PR-10</code></td><td>Lightweight Review</td><td>The version that a product team really runs</td></tr>
    <tr><td><code>PR-11</code></td><td>Scenarios as Tests</td><td>Which of them become load tests and game days</td></tr>
    <tr><td><code>PR-12</code></td><td>Late Review</td><td>Finding the flaw after the contracts were signed</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-13</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-14</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Stimulus**: A zone dies at 09:12 on payday
- [L1] **Scenario**: Six parts, one measure
- [L2] **Tactic**: The mechanism that answers it
- [L3] **Trade-off point**: A parameter that helps one quality and hurts another
- [L4] **Review**: Scenarios ranked by people who pay for them
- [L5] **Portfolio**: Risks that appear in every system

## Reference bank
Ipê reviews a new payments core, 14 people, 2 days, 23 scenarios, 6 of them analyzed

## Running example
The scenario "a data center goes dark during payroll", through its six parts and to the risk it reveals
