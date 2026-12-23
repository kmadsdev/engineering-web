<!-- AD-07.37 | plan | S -->
# Twelve-Factor App
`AD-07.37` [System Design](../../README.md) › Architecture Styles › Code Organization Styles

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Heroku wrote down in 2011 what makes a program run on machines that nobody names. The page starts with one environment variable and ends in Kubernetes, where some of the twelve became laws and some became mistakes.

**Needs**: [Stateless vs Stateful Services](../../core-trade-offs/stateless-vs-stateful-services/README.md). **Leads to**: [Externalized Configuration](../../../apis-backend/request-handling/externalized-configuration/README.md), [Images & Layers](../../../devops-platform/container-basics/images-layers/README.md), [Graceful Shutdown](../../../reliability-performance/resilience-patterns/graceful-shutdown/README.md), [Immutable Infrastructure](../../../devops-platform/provisioning/immutable-infrastructure/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Factors -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Factors</h3></td>
    <td><code>FA-01</code></td><td>Twelve Factors with Failures</td><td>What each prevents, with the failure it comes from</td></tr>
    <tr><td><code>FA-02</code></td><td>Build, Release & Run</td><td>Why the tested bytes must be the shipped bytes</td></tr>
    <tr><td><code>FA-03</code></td><td>Disposability (SIGTERM)</td><td>SIGTERM, open requests and half-done jobs</td></tr>
    <tr><td><code>FA-04</code></td><td>Log Streams</td><td>Why the program shouldn't know where they go</td></tr>
    <!-- Revisions -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Revisions</h3></td>
    <td><code>RE-05</code></td><td>Secrets in Environment Variables</td><td>A rule that leaks into crash reports and child processes</td></tr>
    <tr><td><code>RE-06</code></td><td>Missing Factors</td><td>Health checks, telemetry, identity, contracts</td></tr>
    <tr><td><code>RE-07</code></td><td>Dev/Prod Parity</td><td>How a database that was almost the same hid a bug</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-08</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-09</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Variable**: A setting that isn't in the code
- [L1] **Process**: Starts fast, dies clean
- [L2] **Image**: Built once, run everywhere
- [L3] **Release**: Image plus settings, with a number
- [L4] **Platform**: Runs programs it knows nothing about

## Reference service
Maré's catalog service, 24 pods, 1 image, 31 settings, PostgreSQL 17 and Redis

## Running example
One image, from a laptop to production, with only its environment changed
