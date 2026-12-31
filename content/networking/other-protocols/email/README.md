<!-- NW-11.57 | plan | M -->
# Email (SMTP, IMAP, SPF, DKIM, DMARC)
`NW-11.57` [Networking](../../README.md) › Network Protocols › Other Protocols

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

SMTP was built for a network of friends, and three later standards try to prove who really wrote. The page types a message into a server by hand, checks its signatures, and ends with what a sender of a million mails has to get right.

**Needs**: [DNS Record Types](../../dns/dns-record-types/README.md). **Leads to**: [Phishing & Social Engineering](../../../security/hardening/phishing-social-engineering/README.md), [Digital Signatures (Ed25519)](../../../security/cryptographic-primitives/digital-signatures/README.md), [DNSSEC & Encrypted DNS](../../dns/dnssec-encrypted-dns/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Mail Transfer -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Mail Transfer</h3></td>
    <td><code>MT-01</code></td><td>SMTP Dialogue</td><td>EHLO to 250 with every line and round trip</td></tr>
    <tr><td><code>MT-02</code></td><td>Envelope & Header Addresses</td><td>Why From can lie, and where bounces go</td></tr>
    <tr><td><code>MT-03</code></td><td>Mail Queues & Retries</td><td>Which server is next, and what 4xx and 5xx each promise</td></tr>
    <tr><td><code>MT-04</code></td><td>MIME</td><td>How text, picture and attachment share 7-bit lines, with 37 % growth</td></tr>
    <!-- Sender Authentication -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Sender Authentication</h3></td>
    <td><code>SA-05</code></td><td>SPF</td><td>Checking an address against a list, and the limit of 10 lookups</td></tr>
    <tr><td><code>SA-06</code></td><td>DKIM</td><td>What is hashed and signed, and which change in transit breaks it</td></tr>
    <tr><td><code>SA-07</code></td><td>DMARC</td><td>Alignment with the visible From, policy and reports</td></tr>
    <tr><td><code>SA-08</code></td><td>Mail Forwarding & ARC</td><td>Why honest relays fail all three, and what ARC tries</td></tr>
    <tr><td><code>SA-09</code></td><td>STARTTLS, MTA-STS & DANE</td><td>STARTTLS that can be stripped, MTA-STS and DANE</td></tr>
    <!-- Mail Access -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Mail Access</h3></td>
    <td><code>MA-10</code></td><td>IMAP</td><td>Folders, flags, UIDs and a connection that waits for news</td></tr>
    <tr><td><code>MA-11</code></td><td>Push & JMAP</td><td>Why phones no longer poll, and what JMAP changed</td></tr>
    <!-- Deliverability -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Deliverability</h3></td>
    <td><code>DE-12</code></td><td>IP Reputation & Warm-Up</td><td>Why a new address may send hundreds first and millions later</td></tr>
    <tr><td><code>DE-13</code></td><td>Bulk Sender Requirements</td><td>Signatures, one-click unsubscribe and 0.3 % complaints since 2024</td></tr>
    <tr><td><code>DE-14</code></td><td>Bounces & Suppression Lists</td><td>How a dirty list ends a sender</td></tr>
    <!-- Abuse -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Abuse</h3></td>
    <td><code>AB-15</code></td><td>SMTP Smuggling</td><td>Two ideas of end-of-message, and a forged mail that passes SPF</td></tr>
    <tr><td><code>AB-16</code></td><td>Open Mail Relays</td><td>A default of the 1990s that made spam an industry</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-17</code></td><td>Reply Codes & Ports</td><td>25, 465, 587, 993, and the codes you'll see in a queue</td></tr>
    <tr><td><code>RF-18</code></td><td>Sources</td><td>RFC 5321, 5322, 7208, 6376, 7489, 9051 and the large receivers' rules</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Line**: Text with CR LF, and one dot alone that ends the message
- [L1] **Envelope**: Sender and receiver that the reader never sees
- [L2] **Header**: From, Date and a signature, all of it only claims
- [L3] **Server**: A queue that tries again for days
- [L4] **Domain**: Three DNS records that say who may write in its name
- [L5] **Reputation**: What large receivers remember about an address
- [L6] **Mail system**: A few receivers that set the rules for everyone

## Reference message
ana@photos.example to ben@mail.example, 4 KB, sent through a provider at 198.51.100.25

## Running example
One receipt from Ana's shop to Ben, from the first 220 to the folder it lands in
