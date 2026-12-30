<!-- ENG-14.34 | plan | M -->
# API Versioning (v1, v2, ...)
`ENG-14.34` [Backend & APIs](../../README.md) › API Contracts › Contract Design

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A version is a name for what a client expects, and its real cost is every year that the old answer must still be produced. The page goes from one date in a header to a chain of small translations that lets the core forget the past.

**Needs**: [Backward Compatibility](../backward-compatibility/README.md). **Leads to**: [Deprecation & Sunset](../../../system-design/system-evolution/deprecation-sunset/README.md), [Quickstarts & Upgrade Guides](../../developer-facing-apis/quickstarts-upgrade-guides/README.md), [SDK Design & Generation](../../developer-facing-apis/sdk-design-generation/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Version Selection -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Version Selection</h3></td>
    <td><code>VS-01</code></td><td>Path, Header & Date Versions</td><td>What each does to caches, logs, links and SDKs</td></tr>
    <tr><td><code>VS-02</code></td><td>Default Version</td><td>Why a default of latest breaks people, and pinning doesn't</td></tr>
    <tr><td><code>VS-03</code></td><td>Version Pinning</td><td>How a customer upgrades once for all of its servers</td></tr>
    <tr><td><code>VS-04</code></td><td>Webhook Versions</td><td>Which year an event is written in</td></tr>
    <!-- Version Maintenance -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Version Maintenance</h3></td>
    <td><code>VM-05</code></td><td>Parallel Codebases</td><td>Why v1 and v2 side by side double each fix</td></tr>
    <tr><td><code>VM-06</code></td><td>Version Transformers</td><td>How 22 small steps keep the core on one version</td></tr>
    <tr><td><code>VM-07</code></td><td>Untranslatable Changes</td><td>What to do when the old answer needs data that is gone</td></tr>
    <tr><td><code>VM-08</code></td><td>Maintenance Cost</td><td>Tests, docs and bugs for 23 versions</td></tr>
    <!-- Retirement -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Retirement</h3></td>
    <td><code>RE-09</code></td><td>Usage Tracking</td><td>How usage by key turns "deprecated" into 41 phone calls</td></tr>
    <tr><td><code>RE-10</code></td><td>Deprecation & Sunset Headers</td><td>What the two headers say, and who reads them</td></tr>
    <tr><td><code>RE-11</code></td><td>Brownouts</td><td>How a planned hour of errors finds the owners of forgotten scripts</td></tr>
    <!-- Strategy -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Strategy</h3></td>
    <td><code>ST-12</code></td><td>Global vs Resource Versions</td><td>When one new field shouldn't move the whole API</td></tr>
    <tr><td><code>ST-13</code></td><td>Public Versioning Schemes</td><td>Stripe dates, GitHub headers, Google majors and Kubernetes stages</td></tr>
    <tr><td><code>ST-14</code></td><td>Additive Evolution</td><td>How far additions alone can carry an API</td></tr>
    <tr><td><code>ST-15</code></td><td>Failures</td><td>A v2 nobody moved to, a default that changed overnight</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-16</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-17</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Selector**: A path segment, a header or the setting of an API key
- [L1] **Change**: One named difference between two versions
- [L2] **Translation**: A function that turns a new answer into an older one
- [L3] **Chain**: All steps from today back to the caller's year
- [L4] **Test matrix**: Every version that must still pass
- [L5] **Usage**: Who still calls which version, by name
- [L6] **Policy**: How many years a promise lasts, and what it costs

## Reference versions
Orchard with 23 dated versions from 2016-03-01 to 2026-09-15, chosen by key or header

## Running example
The client from 2016-03-01 reads ord_7Q2M9KX4 through 22 translation steps
