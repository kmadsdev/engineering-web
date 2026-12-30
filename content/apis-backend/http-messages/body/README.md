<!-- ENG-14.11 | plan | M -->
# Body
`ENG-14.11` [Backend & APIs](../../README.md) › API Contracts › HTTP Messages

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A body is a run of bytes, and only the headers say how long it is and how to read it. The page goes from the last byte of an order to the parser that has to survive a gigabyte of brackets from a stranger.

**Needs**: [Headers](../headers/README.md). **Leads to**: [Range & Chunked Transfers](../range-chunked-transfers/README.md), [File Uploads & Streaming](../../request-handling/file-uploads-streaming/README.md), [JSON & CSV](../../../data-engineering/serialization-formats/json-csv/README.md), [Input Validation & Output Encoding](../../../security/web-defenses/input-validation-output-encoding/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Payload Basics -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Payload Basics</h3></td>
    <td><code>PB-01</code></td><td>Content-Length</td><td>What a declared 261 lets a server refuse early, and what a missing length costs</td></tr>
    <tr><td><code>PB-02</code></td><td>Media Types & Charset</td><td>What application/json means without a charset</td></tr>
    <tr><td><code>PB-03</code></td><td>Single-Read Streams</td><td>Why a stream can't be read twice, and what logging and signatures do about it</td></tr>
    <!-- Formats -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Formats</h3></td>
    <td><code>FO-04</code></td><td>JSON Number Precision</td><td>Why 9007199254740993 comes back as 9007199254740992</td></tr>
    <tr><td><code>FO-05</code></td><td>Missing, Null & Empty</td><td>Three ways to say nothing, and what each does in five languages</td></tr>
    <tr><td><code>FO-06</code></td><td>Forms & Multipart</td><td>How a boundary string separates an order from its photo</td></tr>
    <tr><td><code>FO-07</code></td><td>Base64 Overhead</td><td>Why base64 adds a third, and when a second request is cheaper</td></tr>
    <!-- Input Defence -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Input Defence</h3></td>
    <td><code>ID-08</code></td><td>Size, Depth & Time Limits</td><td>What to refuse before parsing, and with which status</td></tr>
    <tr><td><code>ID-09</code></td><td>Unknown & Duplicate Keys</td><td>What two "total" fields mean to two different parsers</td></tr>
    <tr><td><code>ID-10</code></td><td>Validation Order</td><td>Why syntax, schema, permission and business rules answer differently</td></tr>
    <tr><td><code>ID-11</code></td><td>Content-Digest</td><td>How to notice a changed body when TLS ended two hops ago</td></tr>
    <!-- Production -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Production</h3></td>
    <td><code>PR-12</code></td><td>Parsing Cost</td><td>What JSON takes from a core at 4,000 orders/s</td></tr>
    <tr><td><code>PR-13</code></td><td>Failures</td><td>Whole uploads in memory, truncated bodies taken as complete, ids rounded in JavaScript</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-14</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-15</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Byte**: A brace or an accent, under one charset
- [L1] **Length**: The rule that says where this message stops
- [L2] **Media type**: The label that picks the parser
- [L3] **Parser**: Bytes to objects, with depth, size and number rules
- [L4] **Validation**: Objects to an order that the business accepts
- [L5] **Gateway limit**: The largest body anyone may send
- [L6] **Attack surface**: What one stranger can make 1 MiB cost

## Reference body
The 261-byte order as JSON, form fields and multipart, with a limit of 1 MiB at the gateway

## Running example
One order with a photo of a broken teapot arrives as multipart/form-data
