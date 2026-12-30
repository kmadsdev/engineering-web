<!-- ENG-14.25 | plan | S -->
# 1xx Informational
`ENG-14.25` [Backend & APIs](../../README.md) › API Contracts › HTTP Status Codes

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A 1xx is an answer before the answer. It can save a large upload, switch the protocol or use the server's thinking time. The page goes from a client waiting for permission to send 200 MB to browsers that load styles before the page exists.

**Needs**: [Headers](../../http-messages/headers/README.md). **Leads to**: [2xx Success](../2xx-success/README.md), [WebSockets](../../push-streaming-styles/websockets/README.md), [File Uploads & Streaming](../../request-handling/file-uploads-streaming/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Status Codes -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Status Codes</h3></td>
    <td><code>SC-01</code></td><td>100 Continue</td><td>How Expect saves 200 MB, and how long a client waits for silence</td></tr>
    <tr><td><code>SC-02</code></td><td>101 Switching Protocols</td><td>The last HTTP bytes on a connection that becomes something else</td></tr>
    <tr><td><code>SC-03</code></td><td>103 Early Hints</td><td>How 400 ms of server time start the download of styles</td></tr>
    <tr><td><code>SC-04</code></td><td>102 Processing & Upload Progress</td><td>Why one code was dropped and a new one was proposed</td></tr>
    <!-- Interim Responses -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Interim Responses</h3></td>
    <td><code>IR-05</code></td><td>Interim Response Parsing</td><td>How a parser reads 103, 103 and 200</td></tr>
    <tr><td><code>IR-06</code></td><td>Proxy Forwarding</td><td>Who may create, forward or drop an interim answer</td></tr>
    <tr><td><code>IR-07</code></td><td>Failures</td><td>Clients that took 100 for the end, a second of delay on every large POST</td></tr>
    <!-- Reference -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-08</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Status line**: An answer without a body, followed by another answer
- [L1] **Client parser**: A loop that must read on until the final status
- [L2] **Wait**: The time a client gives the server to say yes
- [L3] **Proxy**: A box that forwards, invents or swallows it
- [L4] **Browser**: Styles requested while the server still thinks
- [L5] **Ecosystem**: A rule from 1997 that some clients still get wrong

## Reference exchange
An upload of 200 MB with Expect, and a page that takes 400 ms to compute

## Running example
A client with an expired key learns it before sending 200 MB instead of after
