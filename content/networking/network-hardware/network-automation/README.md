<!-- NW-11.28 | plan | M -->
# Network Automation (NETCONF, gNMI)
`NW-11.28` [Networking](../../README.md) › Network Foundations › Network Hardware

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A router's configuration is a tree, and changing it safely is a transaction. The page sends one change to one device, then to 10,000, and ends with outages in which the automation worked perfectly on the wrong input.

**Needs**: [Switches & VLANs](../../local-networks/switches-vlans/README.md), [BGP & Autonomous Systems](../../routing/bgp-autonomous-systems/README.md). **Leads to**: [Software-Defined & Overlay Networks (VXLAN)](../../routing/software-defined-overlay-networks/README.md), [Canary Releases](../../../devops-platform/release-strategies/canary-releases/README.md), [Resource Graphs](../../../devops-platform/iac-internals/resource-graphs/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Device Configuration -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Device Configuration</h3></td>
    <td><code>DC-01</code></td><td>CLI Screen Scraping</td><td>How a new firmware's extra space broke a script</td></tr>
    <tr><td><code>DC-02</code></td><td>YANG Models</td><td>Type, range, key and constraint of the MTU leaf</td></tr>
    <tr><td><code>DC-03</code></td><td>NETCONF edit-config</td><td>XML over SSH port 830, with the reply that says ok</td></tr>
    <tr><td><code>DC-04</code></td><td>Candidate & Confirmed Commit</td><td>A change that undoes itself if you lock yourself out</td></tr>
    <!-- Telemetry -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Telemetry</h3></td>
    <td><code>TE-05</code></td><td>SNMP Polling</td><td>What a counter every 5 minutes hides about a 50 ms burst</td></tr>
    <tr><td><code>TE-06</code></td><td>gNMI Subscriptions</td><td>Set, Get, sample and on-change over one gRPC stream</td></tr>
    <tr><td><code>TE-07</code></td><td>OpenConfig vs Vendor Models</td><td>Why the same counter has three paths</td></tr>
    <!-- Fleet Automation -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Fleet Automation</h3></td>
    <td><code>FA-08</code></td><td>Intent-Based Configuration</td><td>From one row in a database to 48 lines on two devices</td></tr>
    <tr><td><code>FA-09</code></td><td>Manual Changes on Devices</td><td>Who changed it by hand at 03:00, and whether to overwrite it</td></tr>
    <tr><td><code>FA-10</code></td><td>Configuration Verification</td><td>Simulated routing tables from configuration files alone</td></tr>
    <tr><td><code>FA-11</code></td><td>Rollout Rings</td><td>Drain, change, verify, undrain, at 1 %, 10 % and 100 %</td></tr>
    <!-- Automation Failures -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Automation Failures</h3></td>
    <td><code>AF-12</code></td><td>Google Cloud Outage, June 2019</td><td>A maintenance job with a scope larger than its author meant</td></tr>
    <tr><td><code>AF-13</code></td><td>Out-of-Band Management</td><td>The second network you need when the first one is the change</td></tr>
    <tr><td><code>AF-14</code></td><td>Automation Rate Limits</td><td>How many devices may be down before the program must stop</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-15</code></td><td>Protocol Comparison</td><td>CLI, SNMP, NETCONF, RESTCONF and gNMI in transport, model and commit</td></tr>
    <tr><td><code>RF-16</code></td><td>Sources</td><td>RFC 6241, 7950, the gNMI specification, Batfish papers and incident reports</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Leaf**: One typed value in a YANG tree, such as mtu
- [L1] **Path**: /interfaces/interface[name=eth1]/config/mtu
- [L2] **Transaction**: Candidate, validate, commit or roll back
- [L3] **Device**: A server for its own configuration
- [L4] **Source of truth**: A database that says what should be
- [L5] **Fleet**: Rings, checks and stops between them
- [L6] **Outage**: One wrong input, applied everywhere at once

## Reference fleet
10,000 devices from 3 vendors, one YANG interface model, 500 changes per day, canary of 1 %

## Running example
The MTU of one interface goes from 1500 to 9000, first by hand, then as a commit that reaches the fleet
