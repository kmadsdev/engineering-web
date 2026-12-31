<!-- NW-11.79 | plan | M -->
# Route Hijacks & RPKI
`NW-11.79` [Networking](../../README.md) › Traffic Delivery › Edge Networks

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

BGP believes whoever announces the longest prefix. The page repeats the two hours in 2008 when Pakistan Telecom owned YouTube, signs a prefix so that routers can refuse the lie, and ends with an operator cut off by its own stolen password.

**Needs**: [BGP & Autonomous Systems](../../routing/bgp-autonomous-systems/README.md). **Leads to**: [Certificates & PKI](../../../security/cryptography-in-practice/certificates-pki/README.md), [DNSSEC & Encrypted DNS](../../dns/dnssec-encrypted-dns/README.md), [Peering & Transit](../../routing/peering-transit/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Hijack Mechanisms -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Hijack Mechanisms</h3></td>
    <td><code>HM-01</code></td><td>More-Specific Prefixes</td><td>Why a /24 beats your /22 everywhere, and the same length only nearby</td></tr>
    <tr><td><code>HM-02</code></td><td>YouTube Hijack, February 2008</td><td>Announcements on a clock, from the block at home to the world</td></tr>
    <tr><td><code>HM-03</code></td><td>Leaks, Hijacks & Forged Paths</td><td>Leak, hijack and forged path, and how each looks in the data</td></tr>
    <tr><td><code>HM-04</code></td><td>Interception Attacks</td><td>A hijack whose victim notices only the delay</td></tr>
    <tr><td><code>HM-05</code></td><td>Certificate & Cryptocurrency Theft</td><td>Certificates, DNS answers and coins, as in April 2018 and February 2022</td></tr>
    <!-- Route Origin Validation (RPKI) -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Route Origin Validation (RPKI)</h3></td>
    <td><code>RO-06</code></td><td>Route Origin Authorization (ROA)</td><td>AS64500, the /22, maximum length 24 and its dates</td></tr>
    <tr><td><code>RO-07</code></td><td>Validation States</td><td>The decision for six announcements, worked out</td></tr>
    <tr><td><code>RO-08</code></td><td>Maximum Length</td><td>The generous value that helps the attacker</td></tr>
    <tr><td><code>RO-09</code></td><td>RPKI-to-Router Protocol</td><td>Registries, validators, a list in memory, and its delay</td></tr>
    <tr><td><code>RO-10</code></td><td>Invalid Route Rejection</td><td>What a network loses and gains on the day it drops invalids</td></tr>
    <!-- RPKI Limits -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>RPKI Limits</h3></td>
    <td><code>RL-11</code></td><td>Forged-Origin Hijacks</td><td>The right origin at the end of a false road</td></tr>
    <tr><td><code>RL-12</code></td><td>Route Leaks</td><td>June 2019, a small company, an optimizer and a large carrier without filters</td></tr>
    <tr><td><code>RL-13</code></td><td>BGPsec & ASPA</td><td>BGPsec, ASPA and why one is deployed sooner than the other</td></tr>
    <!-- RPKI Failures -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>RPKI Failures</h3></td>
    <td><code>RP-14</code></td><td>Orange España Outage, January 2024</td><td>One weak password, one false ROA, half a network gone</td></tr>
    <tr><td><code>RP-15</code></td><td>Validator Failure</td><td>What routers do when the validator is silent</td></tr>
    <!-- Prefix Defence -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Prefix Defence</h3></td>
    <td><code>PD-16</code></td><td>Hijack Monitoring & Response</td><td>Alarms in seconds, more-specifics, and calls that must be prepared</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-17</code></td><td>Incident Table</td><td>1997 to today with prefix, duration, cause and what would have stopped it</td></tr>
    <tr><td><code>RF-18</code></td><td>Code Lab</td><td>Origin validation in 50 lines against a small ROA list</td></tr>
    <tr><td><code>RF-19</code></td><td>Sources</td><td>RFC 6480, 6482, 6811, 9319, RIPE's YouTube study, NIST monitor and reports</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Prefix length**: Two bits more, and all traffic turns
- [L1] **Announcement**: A claim without proof
- [L2] **ROA**: A signed line with prefix, longest length and AS number
- [L3] **Validator**: Software that turns certificates into a list for routers
- [L4] **Router**: Valid, invalid or not found, and a rule for each
- [L5] **Registry**: One account that can switch a network off
- [L6] **Internet**: Protection that grows with every network that refuses

## Reference victim
AS64500 with 203.0.112.0/22, attacker AS64511 announcing 203.0.113.0/24, 60 % of networks validate origins

## Running example
The false /24 at 18:47, the defense at 20:07, and the same morning again with a signed origin
