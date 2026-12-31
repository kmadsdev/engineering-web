<!-- NW-11.50 | plan | M -->
# DNSSEC & Encrypted DNS
`NW-11.50` [Networking](../../README.md) › Network Protocols › DNS

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Signatures protect the answer and encryption protects the question, and neither does the other's job. The page follows a chain of keys from the root to one record, and ends with companies that signed themselves off the internet.

**Needs**: [DNS Resolution](../dns-resolution/README.md), [Digital Signatures (Ed25519)](../../../security/cryptographic-primitives/digital-signatures/README.md). **Leads to**: [Certificates & PKI](../../../security/cryptography-in-practice/certificates-pki/README.md), [Route Hijacks & RPKI](../../edge-networks/route-hijacks-rpki/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Chain of Trust -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Chain of Trust</h3></td>
    <td><code>CT-01</code></td><td>RRSIG Records</td><td>What is signed, by which key, and the two dates in it</td></tr>
    <tr><td><code>CT-02</code></td><td>DS & DNSKEY Validation</td><td>Every key and hash for one name, verified step by step</td></tr>
    <tr><td><code>CT-03</code></td><td>Zone-Signing & Key-Signing Keys</td><td>Why one signs records daily and the other signs only keys</td></tr>
    <tr><td><code>CT-04</code></td><td>Root Key Signing Key</td><td>Ceremonies, safes and smart cards, and the rollover of 2018</td></tr>
    <!-- Authenticated Denial -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Authenticated Denial</h3></td>
    <td><code>AU-05</code></td><td>NSEC, NSEC3 & Zone Walking</td><td>How a signed no reveals the neighbors</td></tr>
    <tr><td><code>AU-06</code></td><td>Online Signing</td><td>Black lies, small negative answers signed on the fly</td></tr>
    <!-- DNSSEC Failures -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>DNSSEC Failures</h3></td>
    <td><code>DF-07</code></td><td>Signature Expiry</td><td>How a forgotten date makes a domain vanish for validating users only</td></tr>
    <tr><td><code>DF-08</code></td><td>Slack Outage, September 2021</td><td>Turning DNSSEC on, turning it off, and a day of caches in between</td></tr>
    <tr><td><code>DF-09</code></td><td>Key Rollover</td><td>Order and waiting times for a change without an outage</td></tr>
    <tr><td><code>DF-10</code></td><td>KeyTrap</td><td>One answer that keeps a resolver busy for minutes</td></tr>
    <!-- Encrypted DNS -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Encrypted DNS</h3></td>
    <td><code>ED-11</code></td><td>DoT, DoH & DoQ</td><td>Ports 853 and 443, with round trips and bytes for the first question</td></tr>
    <tr><td><code>ED-12</code></td><td>Query Visibility</td><td>Café, provider, resolver and server, before and after encryption</td></tr>
    <tr><td><code>ED-13</code></td><td>Encrypted Client Hello (ECH)</td><td>Why encrypted DNS leaks through TLS, and what ECH hides</td></tr>
    <tr><td><code>ED-14</code></td><td>Enterprise & Parental Filtering</td><td>What breaks when an application chooses its own resolver</td></tr>
    <!-- Deployment -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Deployment</h3></td>
    <td><code>DE-15</code></td><td>DNSSEC Adoption</td><td>Share of signed zones, and what TLS already protects</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-16</code></td><td>Algorithms & Record Types</td><td>Numbers, signature sizes and status</td></tr>
    <tr><td><code>RF-17</code></td><td>Sources</td><td>RFC 4033 to 4035, 5155, 7858, 8484, 9250, Slack's report and the KeyTrap paper</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Signature**: 64 bytes with a start and an end date
- [L1] **Key**: A key for records and a key for keys
- [L2] **DS record**: A hash in the parent that points to the child's key
- [L3] **Chain**: From one trusted key to every signed name
- [L4] **Resolver**: The place where bad becomes SERVFAIL
- [L5] **Root**: One key, guarded by ceremonies in two buildings
- [L6] **Policy**: Browsers, providers and governments that want to see the question

## Reference chain
Root, example, photos.example with algorithm 13, one resolver that validates, one browser with DNS over HTTPS

## Running example
The address of www.photos.example, verified from the root key down, then asked over HTTPS
