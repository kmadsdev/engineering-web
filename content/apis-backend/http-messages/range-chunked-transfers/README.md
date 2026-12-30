<!-- ENG-14.16 | plan | M -->
# Range & Chunked Transfers
`ENG-14.16` [Backend & APIs](../../README.md) › API Contracts › HTTP Messages

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A range says which bytes are wanted, and a streamed response sends bytes before anyone knows how many there will be. The page goes from the first and last byte of a missing piece to video players and query engines that never read a whole file.

**Needs**: [Body](../body/README.md), [HTTP/1.1](../../../networking/http-versions/http-1-1/README.md). **Leads to**: [File Uploads & Streaming](../../request-handling/file-uploads-streaming/README.md), [Multipart Uploads](../../../data-storage/object-storage-features/multipart-uploads/README.md), [Adaptive Streaming (HLS, DASH)](../../../networking/other-protocols/adaptive-streaming/README.md), [Parquet & ORC](../../../data-engineering/serialization-formats/parquet-orc/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Range Requests -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Range Requests</h3></td>
    <td><code>RR-01</code></td><td>Byte Range Arithmetic</td><td>Why bytes=0-499 is 500 bytes, and what a suffix range means</td></tr>
    <tr><td><code>RR-02</code></td><td>206, 416 & 200</td><td>Three answers to one range, all of them correct</td></tr>
    <tr><td><code>RR-03</code></td><td>If-Range</td><td>What stops the second half from belonging to a newer file</td></tr>
    <tr><td><code>RR-04</code></td><td>Multipart Ranges</td><td>How multipart/byteranges answers, and how it can exceed the whole file</td></tr>
    <tr><td><code>RR-05</code></td><td>Ranges & Compression</td><td>Which bytes are counted when the file travels as gzip</td></tr>
    <!-- Streamed Responses -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Streamed Responses</h3></td>
    <td><code>SR-06</code></td><td>Chunked Coding</td><td>What a chunk adds to a stream, and why HTTP/2 needs none</td></tr>
    <tr><td><code>SR-07</code></td><td>Query Result Streaming</td><td>How 1 GB leaves the server with a few kB in memory</td></tr>
    <tr><td><code>SR-08</code></td><td>Mid-Stream Failures</td><td>How to say no after the status 200 has been sent</td></tr>
    <tr><td><code>SR-09</code></td><td>Checksum Trailers</td><td>How a digest can follow a body that was never in memory</td></tr>
    <!-- Production -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Production</h3></td>
    <td><code>PR-10</code></td><td>Resumable Downloads</td><td>The export from byte 734,003,200 to a checked end</td></tr>
    <tr><td><code>PR-11</code></td><td>Video Seeking</td><td>Which requests a player makes before the first picture</td></tr>
    <tr><td><code>PR-12</code></td><td>Remote Columnar Reads</td><td>How a query reads the footer and 2 columns of a big file</td></tr>
    <tr><td><code>PR-13</code></td><td>Range Caching</td><td>What an edge stores when nobody asks for the whole</td></tr>
    <tr><td><code>PR-14</code></td><td>Failures</td><td>Joined halves of two versions, cut exports taken as complete, wrong last byte</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-15</code></td><td>Code Lab</td><td>A download that breaks, resumes and proves its checksum</td></tr>
    <tr><td><code>RF-16</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-17</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Byte position**: First and last byte, counted from 0 and both included
- [L1] **Part**: 206 and the place of this piece in the whole
- [L2] **Validator**: The proof that both halves are of the same file
- [L3] **Stream**: An answer whose length nobody knows yet
- [L4] **End mark**: What tells a complete export from one that was cut off
- [L5] **Server**: Reading from the middle of a file or of an object store
- [L6] **Product**: Players, download managers and data files read by column

## Reference file
orders-2025.csv, an export of 1,000,000,000 bytes that breaks off at byte 734,003,200

## Running example
The export stops at 73 % on a train, and the client asks only for the rest
