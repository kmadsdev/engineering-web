<!-- AD-07.52 | plan | M -->
# Distributed Monolith
`AD-07.52` [System Design](../../README.md) › Service Boundaries › Microservice Patterns

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

It has the network of services and the freedom of a monolith, the worst half of each. The page starts with one deploy on a Tuesday that needs four others and ends with a team that untied the bonds one by one, or put the pieces back together.

**Needs**: [Service Decomposition](../service-decomposition/README.md). **Leads to**: [Backward Compatibility](../../../apis-backend/contract-design/backward-compatibility/README.md), [Expand & Contract](../../system-evolution/expand-contract/README.md), [High Cohesion & Low Coupling](../../../low-level-design/coupling-cohesion/high-cohesion-low-coupling/README.md), [Breaking-Change Checks](../../../apis-backend/binary-contracts/breaking-change-checks/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Symptoms -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Symptoms</h3></td>
    <td><code>SM-01</code></td><td>Co-Deployment</td><td>Pairs of services in the same hour, from the deploy log</td></tr>
    <tr><td><code>SM-02</code></td><td>Repositories per Feature</td><td><code>gift_message</code> and its nine pull requests</td></tr>
    <tr><td><code>SM-03</code></td><td>Correlated Service Failures</td><td>Which failure takes which neighbor with it</td></tr>
    <tr><td><code>SM-04</code></td><td>Shared Test Environment</td><td>Why nobody can test alone</td></tr>
    <!-- Coupling Types -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Coupling Types</h3></td>
    <td><code>CT-05</code></td><td>Shared Tables</td><td>The strongest and the most common one</td></tr>
    <tr><td><code>CT-06</code></td><td>Shared Model Library</td><td>One class, 23 services, one version</td></tr>
    <tr><td><code>CT-07</code></td><td>Synchronous Query Chains</td><td>A service that can't answer without asking three</td></tr>
    <tr><td><code>CT-08</code></td><td>Lockstep Contract Changes</td><td>Requests and answers that only fit one version</td></tr>
    <!-- Repair -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Repair</h3></td>
    <td><code>RE-09</code></td><td>Repair Priority</td><td>Ordering by pain per week</td></tr>
    <tr><td><code>RE-10</code></td><td>Tell, Don't Ask between Services</td><td>Turning five questions into one instruction</td></tr>
    <tr><td><code>RE-11</code></td><td>Optional Fields & Tolerant Readers</td><td>Making a field optional to end the release train</td></tr>
    <tr><td><code>RE-12</code></td><td>Service Merge</td><td>When a merge is the cheapest repair</td></tr>
    <!-- Prevention -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Prevention</h3></td>
    <td><code>PR-13</code></td><td>Co-Deployment Budget</td><td>One number to look at every month</td></tr>
    <tr><td><code>PR-14</code></td><td>Second-System Coupling</td><td>How version 2 copied the coupling of version 1</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-15</code></td><td>Code Lab</td><td>Find coupled services in a deploy log</td></tr>
    <tr><td><code>RF-16</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Deploy**: That can't go alone
- [L1] **Bond**: A table, a library, a call, a version
- [L2] **Feature**: The number of repositories it touches
- [L3] **Request**: A chain where everybody must be up
- [L4] **Release train**: The monolith's calendar, back again
- [L5] **Decision**: Cut the bond or merge the pieces

## Reference company
Maré's sister shop, 23 services, 1 release train every two weeks, 9 repositories per feature

## Running example
The field `gift_message`, which needs five services, five reviews and one night of deploys
