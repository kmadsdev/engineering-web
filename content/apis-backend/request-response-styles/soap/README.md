<!-- ENG-14.04 | plan | M -->
# SOAP
`ENG-14.04` [Backend & APIs](../../README.md) › API Contracts › Request-Response Styles

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

SOAP wraps a call in an XML envelope whose headers can be signed, routed and checked on their own, apart from the connection that carries them. The page goes from one namespace prefix to the bank interface that Orchard has to call every day.

**Leads to**: [Anti-Corruption Layer](../../../system-design/domain-driven-design/anti-corruption-layer/README.md), [System Integration (iPaaS, EDI)](../../../internet-platforms/enterprise-systems/system-integration/README.md), [Digital Signatures (Ed25519)](../../../security/cryptographic-primitives/digital-signatures/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Message Format -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Message Format</h3></td>
    <td><code>MF-01</code></td><td>Envelope, Header & Body</td><td>Which part is for whom, and what mustUnderstand forces</td></tr>
    <tr><td><code>MF-02</code></td><td>XML Namespaces</td><td>Why two documents with different prefixes mean the same</td></tr>
    <tr><td><code>MF-03</code></td><td>Message Size</td><td>What tags and namespaces add to an order of 261 JSON bytes</td></tr>
    <tr><td><code>MF-04</code></td><td>Faults</td><td>How code, reason and detail travel, and why the status is often 500</td></tr>
    <!-- Service Contract -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Service Contract</h3></td>
    <td><code>SC-05</code></td><td>WSDL</td><td>From types to port in the order a human should read it</td></tr>
    <tr><td><code>SC-06</code></td><td>Binding Styles</td><td>Which of the four combinations still works between toolkits</td></tr>
    <tr><td><code>SC-07</code></td><td>Attachments (MTOM)</td><td>How a PDF avoids growing by a third in base64</td></tr>
    <!-- Message Security -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Message Security</h3></td>
    <td><code>MS-08</code></td><td>WS-Security</td><td>How a signature survives a proxy that ends TLS</td></tr>
    <tr><td><code>MS-09</code></td><td>XML Canonicalization</td><td>Why one added space can break a signature, and which spaces can't</td></tr>
    <tr><td><code>MS-10</code></td><td>Signature Wrapping & Entity Expansion</td><td>Two attacks that exist because the format is XML</td></tr>
    <!-- Integration -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Integration</h3></td>
    <td><code>IN-11</code></td><td>Bank Integration</td><td>Client certificate, time limits, test system and a maintenance window</td></tr>
    <tr><td><code>IN-12</code></td><td>REST Facade</td><td>What the translation layer keeps, renames and must never retry</td></tr>
    <tr><td><code>IN-13</code></td><td>Failures</td><td>Clock drift, regenerated classes, a namespace that changed by one character</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-14</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-15</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Name**: A prefix bound to a namespace URI
- [L1] **Envelope**: Header blocks for the machines on the way, a body for the last one
- [L2] **Contract**: A WSDL file that lists messages, operations and addresses
- [L3] **Security header**: A signature over chosen parts of the message
- [L4] **Toolkit**: Generated classes that hide the XML until something differs
- [L5] **Institution**: Banks, insurers and governments with 20 years of interfaces

## Reference message
GetOrder as a SOAP 1.1 envelope with a WS-Security signature, sent to the fictional bank Norden

## Running example
Orchard asks Norden for the state of one payment, and a reformatted envelope fails its signature check
