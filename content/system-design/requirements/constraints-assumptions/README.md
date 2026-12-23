<!-- AD-07.03 | plan | S -->
# Constraints & Assumptions
`AD-07.03` [System Design](../../README.md) › Design Process › Requirements

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A constraint is a wall and an assumption is a wall that nobody touched. The page starts at one line in a design document, "users have one address", and ends at a rewrite that this line caused four years later.

**Needs**: [Non-Functional Requirements](../non-functional-requirements/README.md). **Leads to**: [Architecture Decision Records (ADRs)](../../architecture-records/architecture-decision-records/README.md), [Back-of-the-Envelope Math](../../capacity-estimation/back-of-the-envelope-math/README.md), [Service Quotas](../../../cloud/accounts-access/service-quotas/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Definitions -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Definitions</h3></td>
    <td><code>DE-01</code></td><td>Constraint Types</td><td>Physics, law, contract and people, and which of them move</td></tr>
    <tr><td><code>DE-02</code></td><td>Assumption Log</td><td>The three columns that make an assumption testable</td></tr>
    <tr><td><code>DE-03</code></td><td>Fake Constraints</td><td>How to find out that "we must use Oracle" was a habit</td></tr>
    <!-- Validation -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Validation</h3></td>
    <td><code>VA-04</code></td><td>Sensitivity Analysis</td><td>Which assumption changes the design if it's wrong by 10 times</td></tr>
    <tr><td><code>VA-05</code></td><td>Cheap Experiments</td><td>How to test a partner's limit before designing on it</td></tr>
    <tr><td><code>VA-06</code></td><td>Production Tripwires</td><td>The alarm that says an assumption is no longer true</td></tr>
    <!-- Failures -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Failures</h3></td>
    <td><code>FA-07</code></td><td>Expired Assumption in a Primary Key</td><td>How a belief in a table's primary key grew into a migration</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-08</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-09</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Belief**: A sentence without a source
- [L1] **Wall**: Law, contract, physics or a batch window
- [L2] **Design**: The walls and beliefs it stands on
- [L3] **Year**: Beliefs that expired without a sound
- [L4] **Company**: Walls that were only habits

## Reference bank
Ipê, 6 M accounts, a 19 year old core with a nightly batch window from 01:00 to 04:30

## Running example
The belief "the partner's API allows 50 calls/s", from a line in a document to a stopped launch
