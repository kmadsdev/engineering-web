<!-- ENG-14.61 | plan | M -->
# File Uploads & Streaming
`ENG-14.61` [Backend & APIs](../../README.md) › Server-Side Engineering › Request Handling

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

An upload is a body that is larger than the memory you want to give it, sent by someone you don't trust over a link that breaks. The page goes from one 64 KiB buffer to clients that send straight to object storage and only tell you when they're done.

**Needs**: [Body](../../http-messages/body/README.md), [Range & Chunked Transfers](../../http-messages/range-chunked-transfers/README.md). **Leads to**: [Multipart Uploads](../../../data-storage/object-storage-features/multipart-uploads/README.md), [Object Storage (S3)](../../../data-storage/files-blocks-objects/object-storage/README.md), [Backpressure](../../../reliability-performance/resilience-patterns/backpressure/README.md), [Small-File Storage at Scale (Haystack)](../../../internet-platforms/social-platforms/small-file-storage-at-scale/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Server-Side Streaming -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Server-Side Streaming</h3></td>
    <td><code>SS-01</code></td><td>Upload Memory</td><td>20 GB held whole against 6.6 MB in buffers</td></tr>
    <tr><td><code>SS-02</code></td><td>Multipart Parsing</td><td>How a multipart parser finds a boundary split over two buffers</td></tr>
    <tr><td><code>SS-03</code></td><td>Backpressure on Slow Senders</td><td>How the disk, the socket and the phone agree on a speed</td></tr>
    <tr><td><code>SS-04</code></td><td>Proxy Request Buffering</td><td>Which proxies store the whole body before you see the first byte</td></tr>
    <!-- Direct Uploads -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Direct Uploads</h3></td>
    <td><code>DU-05</code></td><td>Presigned URLs</td><td>What exactly you sign so that a link can't be abused</td></tr>
    <tr><td><code>DU-06</code></td><td>Upload Completion</td><td>How the order and the file find each other when one of them is missing</td></tr>
    <tr><td><code>DU-07</code></td><td>Resumable Uploads</td><td>How offset requests continue after a change of network</td></tr>
    <tr><td><code>DU-08</code></td><td>Orphaned Files</td><td>Who deletes files that no order ever mentioned</td></tr>
    <!-- Untrusted Files -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Untrusted Files</h3></td>
    <td><code>UF-09</code></td><td>File Name & Type Spoofing</td><td>What ../ in a name and a false image/png can do</td></tr>
    <tr><td><code>UF-10</code></td><td>Streaming Size Limits</td><td>How to stop at 201 MB when no length was given</td></tr>
    <tr><td><code>UF-11</code></td><td>Malware Quarantine</td><td>How a file stays invisible until it has been checked</td></tr>
    <tr><td><code>UF-12</code></td><td>User Content Domains</td><td>Why user files belong on another domain</td></tr>
    <!-- Production -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Production</h3></td>
    <td><code>PR-13</code></td><td>Upload Capacity & Cost</td><td>Bytes that pass twice, connections and servers for 10,000 uploads an hour</td></tr>
    <tr><td><code>PR-14</code></td><td>Failures</td><td>A full temp disk, pictures that exploded on decoding, half files taken as whole</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-15</code></td><td>Code Lab</td><td>One upload held in memory and one streamed, with memory over time</td></tr>
    <tr><td><code>RF-16</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-17</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Buffer**: 64 KiB that are filled and emptied 3,052 times
- [L1] **Part**: A boundary, a file name and bytes from a stranger
- [L2] **Handler**: Code that must not wait for the whole
- [L3] **Connection**: 160 s during which a server is occupied
- [L4] **Object store**: The place where the bytes should have gone directly
- [L5] **Scanner**: A check before anybody else may open it
- [L6] **Product**: Photos and videos of millions of users

## Reference upload
A 200 MB video of a broken teapot over a 10 Mbit/s link, which takes 160 s

## Running example
The phone changes from Wi-Fi to mobile data after 120 MB
