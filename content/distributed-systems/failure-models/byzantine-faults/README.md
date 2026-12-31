<!-- AD-08.08 | plan | M -->
# Byzantine Faults
`AD-08.08` [Distributed Systems](../../README.md) › Theory › Failure Models

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A server that tells one peer yes and another peer no is worse than a dead one. It happens without any attacker: a bit flip, a half-dead switch, a CPU core that computes wrongly. The page goes from one flipped bit to aircraft computers, cloud outages and public blockchains.

**Needs**: [Crash-Stop & Crash-Recovery](../crash-stop-crash-recovery/README.md). **Leads to**: [Byzantine Fault Tolerance (PBFT)](../../consensus/byzantine-fault-tolerance/README.md), [Error-Correcting Memory (ECC)](../../../hardware-silicon/memory-hierarchy/error-correcting-memory/README.md), [Digital Signatures (Ed25519)](../../../security/cryptographic-primitives/digital-signatures/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Fault Sources -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Fault Sources</h3></td>
    <td><code>FS-01</code></td><td>Equivocation</td><td>Why equivocation is worse than silence</td></tr>
    <tr><td><code>FS-02</code></td><td>Bit Flips</td><td>How one wrong bit gets past a checksum made too early, with a link to S3 in 2008</td></tr>
    <tr><td><code>FS-03</code></td><td>Silent CPU Errors (Mercurial Cores)</td><td>What Google and Meta found in their fleets</td></tr>
    <tr><td><code>FS-04</code></td><td>Partial Switch Failure (Cloudflare, 2020)</td><td>How etcd saw three different networks at Cloudflare in 2020</td></tr>
    <!-- Bounds -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Bounds</h3></td>
    <td><code>BO-05</code></td><td>Byzantine Generals Problem</td><td>Why 3 can't tolerate 1 liar, by drawing both worlds</td></tr>
    <tr><td><code>BO-06</code></td><td>3f + 1 Bound</td><td>Why two quorums must share an honest member</td></tr>
    <tr><td><code>BO-07</code></td><td>Signed Messages</td><td>When a liar can be caught with proof</td></tr>
    <!-- Mitigation -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Mitigation</h3></td>
    <td><code>MI-08</code></td><td>End-to-End Checksums</td><td>Where to add them so that a flip becomes a crash</td></tr>
    <tr><td><code>MI-09</code></td><td>Fail-Stop Conversion (Assertions)</td><td>Assertions and self-checks that turn one model into the other</td></tr>
    <tr><td><code>MI-10</code></td><td>Triple Modular Redundancy</td><td>How flight computers compare three or more channels</td></tr>
    <tr><td><code>MI-11</code></td><td>Byzantine Tolerance Criteria</td><td>Mutual distrust, aerospace and money, against a data center you own</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-12</code></td><td>Incident List</td><td>Real Byzantine faults with cause and cost</td></tr>
    <tr><td><code>RF-13</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-14</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Bit**: One flip that passes no checksum
- [L1] **Core**: A CPU that multiplies wrongly once in a million
- [L2] **Server**: Different answers to different peers
- [L3] **Group**: 3f + 1 members to outvote f liars
- [L4] **Organization**: Parties that don't trust each other
- [L5] **Public network**: Anyone may join, so votes must cost something

## Reference group
4 servers that tolerate 1 liar, against 3 servers that tolerate 1 crash

## Running example
Server B tells A that account 7 holds 100 and tells C that it holds 900
