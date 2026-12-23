<!-- AD-07.119 | plan | M -->
# Design a Code Deployment System
`AD-07.119` [System Design](../../README.md) › System Design Practice Problems › Hard System Problems

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

What only this problem teaches is change as the load, a system whose job is to replace everything while it runs. The page starts with one file and its hash on one machine and ends with 300 deploys per day of which some must be stopped by a program, because no person is fast enough.

**Needs**: [Peer-to-Peer](../../distributed-styles/peer-to-peer/README.md), [Rolling Updates](../../../devops-platform/release-strategies/rolling-updates/README.md). **Leads to**: [Canary Releases](../../../devops-platform/release-strategies/canary-releases/README.md), [Automated Rollback](../../../devops-platform/release-strategies/automated-rollback/README.md), [Artifact Registries](../../../devops-platform/continuous-integration/artifact-registries/README.md), [CrowdStrike Crash (2024)](../../../reliability-performance/outage-case-studies/crowdstrike-crash/README.md), [Supply Chain Security (SBOM, SLSA, Sigstore)](../../../security/secure-development/supply-chain-security/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Load Estimates -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Load Estimates</h3></td>
    <td><code>LE-01</code></td><td>Distribution Bandwidth</td><td>100 TB per deploy, 2.2 hours from one origin at 100 Gbit/s</td></tr>
    <tr><td><code>LE-02</code></td><td>Build Queue & Workers</td><td>2,000 builds of 9 minutes, most of them before lunch</td></tr>
    <!-- Build & Artifact -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Build & Artifact</h3></td>
    <td><code>BA-03</code></td><td>Reproducible & Signed Builds</td><td>Proving that the bytes come from this commit</td></tr>
    <tr><td><code>BA-04</code></td><td>Durable Build Queue</td><td>A worker that dies at minute 8</td></tr>
    <tr><td><code>BA-05</code></td><td>Artifact Naming by Hash</td><td>Why <code>latest</code> can't be rolled back</td></tr>
    <!-- Distribution -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Distribution</h3></td>
    <td><code>DI-06</code></td><td>Regional Caches</td><td>One copy over the ocean, then local</td></tr>
    <tr><td><code>DI-07</code></td><td>Peer-to-Peer Distribution</td><td>Machines that serve each other, computed for 100,000</td></tr>
    <tr><td><code>DI-08</code></td><td>Delta & Layer Reuse</td><td>Sending the 40 MB that changed</td></tr>
    <!-- Rollout Control -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Rollout Control</h3></td>
    <td><code>RC-09</code></td><td>Desired State per Machine</td><td>Pulling a target instead of receiving a command</td></tr>
    <tr><td><code>RC-10</code></td><td>Rollout Waves & Bake Time</td><td>Speed against the number of people hurt</td></tr>
    <tr><td><code>RC-11</code></td><td>Automated Health Gates</td><td>Comparing new with old, and the noise of a small group</td></tr>
    <tr><td><code>RC-12</code></td><td>Atomic Switch on the Host</td><td>A link that changes at once, and requests in flight</td></tr>
    <tr><td><code>RC-13</code></td><td>Rollback Speed</td><td>The old bytes that must still be there</td></tr>
    <tr><td><code>RC-14</code></td><td>Global Stop Switch</td><td>One button, tested every month</td></tr>
    <!-- Architecture -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Architecture</h3></td>
    <td><code>AR-15</code></td><td>Deploy Request Path</td><td>From merge to the last machine, with times</td></tr>
    <tr><td><code>AR-16</code></td><td>Build, Release & Target Tables</td><td>Rows with real values and four calls</td></tr>
    <tr><td><code>AR-17</code></td><td>Deployment Diagram</td><td>Builder, store, control, agents</td></tr>
    <tr><td><code>AR-18</code></td><td>Self-Deployment</td><td>How the deployer ships itself, and starts from nothing</td></tr>
    <!-- Failures & Scale -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Failures & Scale</h3></td>
    <td><code>FS-19</code></td><td>Cloudflare WAF Deploy, 2 July 2019</td><td>A rule that went everywhere at once and used every core</td></tr>
    <tr><td><code>FS-20</code></td><td>Offline Machines</td><td>A server that wakes up with last month's version</td></tr>
    <tr><td><code>FS-21</code></td><td>Cost per Deploy</td><td>Traffic, builders and waiting engineers</td></tr>
    <tr><td><code>FS-22</code></td><td>Million-Machine Fleets</td><td>What Meta and Google published about pushing all day</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-23</code></td><td>Code Lab</td><td>Simulate origin, tree and swarm distribution</td></tr>
    <tr><td><code>RF-24</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Artifact**: 1 GB that is named by its hash
- [L1] **Machine**: Old version, new version, never half
- [L2] **Wave**: 1 % of the machines, and ten minutes of looking
- [L3] **Region**: Never all at the same time
- [L4] **Day**: 300 changes, some of them wrong
- [L5] **Company**: Who may ship, and who can stop everyone

## Reference fleet
100,000 machines in 20 regions, 1 GB per build, 300 deploys per day, 2,000 builds per day

## Running example
Build `a41f9c` of the checkout service, from a merge at 14:02 to the last machine, stopped once at 1 %
