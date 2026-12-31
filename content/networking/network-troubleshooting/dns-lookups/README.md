<!-- NW-11.83 | plan | S -->
# DNS Lookups (dig)
`NW-11.83` [Networking](../../README.md) › Traffic Delivery › Network Troubleshooting

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Users say the site is down, and it's one old record in one cache. The page reads an answer of dig line by line, asks each server on the way the same question, and shows the cases in which dig is right and the application still fails.

**Needs**: [DNS Resolution](../../dns/dns-resolution/README.md), [DNS Record Types](../../dns/dns-record-types/README.md). **Leads to**: [DNS TTL & Propagation](../../dns/dns-ttl-propagation/README.md), [Request Timing (curl)](../request-timing/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- dig Output -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>dig Output</h3></td>
    <td><code>DO-01</code></td><td>Header, Sections & Footer</td><td>Status, flags, sections, time and size of a real answer</td></tr>
    <tr><td><code>DO-02</code></td><td>Remaining TTL</td><td>Cache or source, told by asking twice</td></tr>
    <tr><td><code>DO-03</code></td><td>NODATA vs NXDOMAIN</td><td>Missing name, missing type and failed validation kept apart</td></tr>
    <!-- Fault Isolation -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Fault Isolation</h3></td>
    <td><code>FI-04</code></td><td>Name Server Inconsistency</td><td>Both name servers, their serial numbers, and the transfer that stopped</td></tr>
    <tr><td><code>FI-05</code></td><td>+trace</td><td>What +trace skips, and why it can disagree with your resolver</td></tr>
    <tr><td><code>FI-06</code></td><td>SERVFAIL Diagnosis</td><td>Three questions that separate a broken signature from a dead server</td></tr>
    <!-- dig vs Application -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>dig vs Application</h3></td>
    <td><code>DV-07</code></td><td>System Resolver Path</td><td>hosts file, search list and local caches that dig ignores</td></tr>
    <tr><td><code>DV-08</code></td><td>Client Subnet Queries</td><td>Asking with another client subnet, and from another country</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-09</code></td><td>Sample Answers</td><td>Eight real outputs with cause and next step</td></tr>
    <tr><td><code>RF-10</code></td><td>Sources</td><td>The dig manual, RFC 1035, 8914 and resolver documentation</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Flag**: Two letters that say who is speaking
- [L1] **Answer line**: Name, remaining seconds, class, type and value
- [L2] **Server**: The one you asked, which may not be the one that knows
- [L3] **Chain**: Parent, zone, resolver, host and process
- [L4] **User**: A cache that dig never looks at
- [L5] **World**: Different answers in different countries, on purpose

## Reference name
www.photos.example, moved at 12:00 from 192.0.2.80 to 203.0.113.80, TTL 300 s, two name servers, one of them old

## Running example
At 12:20 half of the users still reach the old address
