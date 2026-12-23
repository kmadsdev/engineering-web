<!-- NW-13.06 | plan | S -->
# Well-Architected Reviews
`NW-13.06` [Cloud](../../README.md) › Cloud Fundamentals › Cloud Models

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A review is a list of questions where "we don't know" is the most valuable answer. The page starts at one question about one backup, turns the answer into a risk with an owner, and ends at an organization with 100 services that must choose which five risks to pay for.

**Needs**: [Regions & Availability Zones](../regions-availability-zones/README.md). **Leads to**: [Production Readiness Reviews](../../../reliability-performance/resilience-testing/production-readiness-reviews/README.md), [Rightsizing](../../finops/rightsizing/README.md), [Failure Mode & Effects Analysis (FMEA)](../../../reliability-performance/resilience-testing/failure-mode-effects-analysis/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Review Questions -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Review Questions</h3></td>
    <td><code>RQ-01</code></td><td>Restore Evidence</td><td>How to ask about the last restore so that a guess can't pass for an answer</td></tr>
    <tr><td><code>RQ-02</code></td><td>Workload Boundary</td><td>What belongs to checkout when it calls 12 other services</td></tr>
    <tr><td><code>RQ-03</code></td><td>Pillar Trade-Offs</td><td>Which of the 6 pillars loses when a third zone is added</td></tr>
    <!-- Findings & Follow-Up -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Findings & Follow-Up</h3></td>
    <td><code>FF-04</code></td><td>Risk Ranking</td><td>Ranking risk in money per year</td></tr>
    <tr><td><code>FF-05</code></td><td>Checkbox Reviews</td><td>Signs that the form is filled in for the auditor or for credits</td></tr>
    <tr><td><code>FF-06</code></td><td>Automated Checks</td><td>Which findings belong in automated checks instead</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-07</code></td><td>Question Set</td><td>Twenty questions that found something, and what they found</td></tr>
    <tr><td><code>RF-08</code></td><td>Sources</td><td>The three providers' frameworks, compared</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Question**: One sentence that can be answered with evidence
- [L1] **Evidence**: A log line, a restore time, a bill
- [L2] **Risk**: Likelihood, damage, and a name next to it
- [L3] **Workload**: The thing under review, with a border
- [L4] **Portfolio**: 100 workloads compared by the same questions

## Reference review
Marola's checkout, 6 pillars, 2 hours, 5 people, 14 findings

## Running example
The question "When did you last restore the orders database?" and the silence after it
