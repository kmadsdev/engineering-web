<!-- AD-07.128 | plan | M -->
# Design a Model Sharing Platform (Hugging Face)
`AD-07.128` [System Design](../../README.md) › System Design Practice Problems › Infrastructure & Platform Problems

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

What only this problem teaches is versioning for huge files, Git's promises for things that Git can't hold. The page starts with one tensor and its position in a file and ends with a cluster that loads 140 GB on 500 machines, and a platform that must not become a way to spread malware.

**Needs**: [Content Addressing & Deduplication](../../../data-storage/object-storage-features/content-addressing-deduplication/README.md), [Model Weights & File Formats (safetensors, GGUF)](../../../machine-learning/local-ai-inference/model-weights-file-formats/README.md). **Leads to**: [Model Hubs](../../../machine-learning/open-models/model-hubs/README.md), [Model Licenses](../../../machine-learning/open-models/model-licenses/README.md), [Design a Git Hosting Service (GitHub)](../design-a-git-hosting-service/README.md), [Multipart Uploads](../../../data-storage/object-storage-features/multipart-uploads/README.md), [Local Fine-Tuning](../../../machine-learning/local-ai-inference/local-fine-tuning/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Load Estimates -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Load Estimates</h3></td>
    <td><code>LE-01</code></td><td>Storage by Model Family</td><td>Thousands of children that differ a little from one parent</td></tr>
    <tr><td><code>LE-02</code></td><td>Model Load Bandwidth</td><td>500 machines times 140 GB is 70 TB</td></tr>
    <!-- Large File Versioning -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Large File Versioning</h3></td>
    <td><code>LF-03</code></td><td>Git with Pointer Files</td><td>A small text in Git, the weights elsewhere</td></tr>
    <tr><td><code>LF-04</code></td><td>Content-Defined Chunk Dedup</td><td>Uploading the 1 % that changed, and when it's 100 %</td></tr>
    <tr><td><code>LF-05</code></td><td>Chunk Index Size</td><td>2.2 M chunks per model, and finding them quickly</td></tr>
    <tr><td><code>LF-06</code></td><td>Chunk Packing</td><td>Millions of 64 KB pieces as few large objects</td></tr>
    <!-- Upload & Download -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Upload & Download</h3></td>
    <td><code>UD-07</code></td><td>Model Upload Path</td><td>From a folder to a commit, with times</td></tr>
    <tr><td><code>UD-08</code></td><td>Tensor Range Reads</td><td>Taking one layer out of 140 GB</td></tr>
    <tr><td><code>UD-09</code></td><td>Parallel & Resumable Transfers</td><td>Filling a 100 Gbit/s card</td></tr>
    <tr><td><code>UD-10</code></td><td>Cluster-Local Model Cache</td><td>One copy into the data center, 500 inside it</td></tr>
    <tr><td><code>UD-11</code></td><td>Revision Pinning</td><td><code>main</code> that changed under a running service</td></tr>
    <!-- Trust -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Trust</h3></td>
    <td><code>TR-12</code></td><td>Pickle Code Execution</td><td>A weight file that runs a program when opened</td></tr>
    <tr><td><code>TR-13</code></td><td>Malware & Secret Scanning</td><td>10,000 uploads per day, looked at in minutes</td></tr>
    <tr><td><code>TR-14</code></td><td>Gated Models & Licenses</td><td>An agreement before the first byte</td></tr>
    <tr><td><code>TR-15</code></td><td>Repository Takedown</td><td>Removing one model and its thousand children</td></tr>
    <!-- Architecture -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Architecture</h3></td>
    <td><code>AR-16</code></td><td>Hub API & Tables</td><td>Repository, revision, file and chunk with real values</td></tr>
    <tr><td><code>AR-17</code></td><td>Model Hub Diagram</td><td>Git front, chunk store, edge, scanners</td></tr>
    <tr><td><code>AR-18</code></td><td>Dataset Viewer</td><td>The first 100 rows of 2 TB without downloading it</td></tr>
    <tr><td><code>AR-19</code></td><td>Hosted Demos</td><td>Strangers' code beside strangers' secrets</td></tr>
    <!-- Failures & Scale -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Failures & Scale</h3></td>
    <td><code>FS-20</code></td><td>Hugging Face Spaces Secrets Incident, 2024</td><td>Access to stored secrets, and tokens withdrawn</td></tr>
    <tr><td><code>FS-21</code></td><td>Hub Outage & Dependent Builds</td><td>Thousands of services that download at start</td></tr>
    <tr><td><code>FS-22</code></td><td>Cost per Model Download</td><td>Free for users, dollars per 140 GB for the host</td></tr>
    <tr><td><code>FS-23</code></td><td>Ten-Terabyte Models</td><td>What 100 times the size changes in chunks, links and disks</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-24</code></td><td>Code Lab</td><td>Chunk two versions of a weight file and count shared bytes</td></tr>
    <tr><td><code>RF-25</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Tensor**: A name, a shape, a place in the file
- [L1] **Chunk**: About 64 KB, found by its content
- [L2] **File**: 4.7 GB, too large for Git
- [L3] **Commit**: A version of 30 files that belong together
- [L4] **Cold start**: 500 machines, one model, one minute
- [L5] **Community**: Millions of uploads from strangers

## Reference hub
2 M models, 500,000 datasets, one model of 140 GB in 30 files, chunks of 64 KB, 500 machines that load it at once

## Running example
A model of 140 GB, tuned a little and uploaded again, then loaded by 500 machines within the same minute
