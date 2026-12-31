<!-- NW-11.48 | plan | M -->
# DNS Record Types
`NW-11.48` [Networking](../../README.md) › Network Protocols › DNS

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Every record is a name, a type, a class, a timer and some bytes. The page writes the zone of one company line by line, from the address to the policy for its mail, and ends with domains lost to a record that nobody deleted.

**Needs**: [DNS Resolution](../dns-resolution/README.md). **Leads to**: [DNS TTL & Propagation](../dns-ttl-propagation/README.md), [Email (SMTP, IMAP, SPF, DKIM, DMARC)](../../other-protocols/email/README.md), [Service Discovery](../../../system-design/microservice-patterns/service-discovery/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Address Records -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Address Records</h3></td>
    <td><code>AR-01</code></td><td>Address Records (A, AAAA)</td><td>The record in bytes, and what several addresses in one set mean</td></tr>
    <tr><td><code>AR-02</code></td><td>CNAME</td><td>Why it tolerates no neighbors, and what broke when MX stood next to it</td></tr>
    <tr><td><code>AR-03</code></td><td>CNAME at the Zone Apex</td><td>Why photos.example can't be a CNAME, and what providers do instead</td></tr>
    <tr><td><code>AR-04</code></td><td>HTTPS & SVCB</td><td>One answer with protocol, port, address hints and keys</td></tr>
    <tr><td><code>AR-05</code></td><td>PTR & Reverse DNS</td><td>An address read backwards, and why mail servers insist on it</td></tr>
    <!-- Zone Structure -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Zone Structure</h3></td>
    <td><code>ZS-06</code></td><td>SOA</td><td>Seven fields, of which the serial and the last one bite</td></tr>
    <tr><td><code>ZS-07</code></td><td>NS & Glue</td><td>The record that lives in two zones</td></tr>
    <tr><td><code>ZS-08</code></td><td>Wildcards</td><td>What the asterisk matches, and the empty names it doesn't</td></tr>
    <!-- Service & Policy Records -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Service & Policy Records</h3></td>
    <td><code>SP-09</code></td><td>MX & SRV</td><td>Priority, weight and port, with the choice worked out</td></tr>
    <tr><td><code>SP-10</code></td><td>TXT</td><td>255-byte strings, and the junk drawer of the internet</td></tr>
    <tr><td><code>SP-11</code></td><td>CAA</td><td>Who may issue a certificate, checked by the issuer only</td></tr>
    <!-- Common Errors -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Common Errors</h3></td>
    <td><code>CE-12</code></td><td>Subdomain Takeover</td><td>A deleted bucket, a living CNAME, and a stranger on your subdomain</td></tr>
    <tr><td><code>CE-13</code></td><td>Trailing Dot Errors</td><td>How one character sent www.photos.example.photos.example into the world</td></tr>
    <tr><td><code>CE-14</code></td><td>Name & Record Size Limits</td><td>255 bytes per name, 63 per label, and answers too large for UDP</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-15</code></td><td>Type Table</td><td>Number, data format and typical TTL for 20 types</td></tr>
    <tr><td><code>RF-16</code></td><td>Sources</td><td>RFC 1035, 1912, 2782, 8659, 9460 and the IANA registry</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **RDATA**: 4 bytes for A, 16 for AAAA, a name for CNAME
- [L1] **Record**: Name, type, class, TTL, length and data
- [L2] **Set**: All records of one name and type, always answered together
- [L3] **Zone**: A file that starts with SOA and has one owner
- [L4] **Parent**: Copies of NS and glue that can disagree with yours
- [L5] **Company**: Proof of ownership for mail, certificates and dozens of vendors

## Reference zone
photos.example with 24 records, two name servers, one CDN, one mail provider, one forgotten subdomain

## Running example
The zone file of photos.example, built record by record as the company grows
