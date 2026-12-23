<!-- AD-07.95 | plan | M -->
# Design a File Sync Service (Dropbox)
`AD-07.95` [System Design](../../README.md) › System Design Practice Problems › Medium System Problems

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

What only this problem teaches is agreement between a disk that you don't control and a server, with weeks offline in between. The page starts with one block of 4 MB and its hash and ends with a client that must never delete the wrong file.

**Needs**: [Content Addressing & Deduplication](../../../data-storage/object-storage-features/content-addressing-deduplication/README.md). **Leads to**: [Merkle Trees](../../../data-structures-algorithms/trees/merkle-trees/README.md), [Multipart Uploads](../../../data-storage/object-storage-features/multipart-uploads/README.md), [Siblings & Application Merges](../../../distributed-systems/conflict-handling/siblings-application-merges/README.md), [Delta Patching](../../../internet-platforms/game-distribution/delta-patching/README.md), [Design a Collaborative Editor (Google Docs)](../../hard-system-problems/design-a-collaborative-editor/README.md).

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
    <td><code>LE-01</code></td><td>File Change Rate</td><td>From 100 M users to block writes and metadata</td></tr>
    <tr><td><code>LE-02</code></td><td>Block-Level Delta</td><td>1 block of 256 travels</td></tr>
    <!-- Block Storage -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Block Storage</h3></td>
    <td><code>BS-03</code></td><td>Block List per File</td><td>Upload what the server doesn't know</td></tr>
    <tr><td><code>BS-04</code></td><td>Content-Defined Chunking</td><td>Why fixed blocks fail and content-defined ones don't</td></tr>
    <tr><td><code>BS-05</code></td><td>Cross-User Deduplication</td><td>Savings, and what it reveals to an attacker</td></tr>
    <!-- Metadata -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Metadata</h3></td>
    <td><code>ME-06</code></td><td>Account Journal & Cursors</td><td>Rows with real values, and a cursor per device</td></tr>
    <tr><td><code>ME-07</code></td><td>Commit after Block Upload</td><td>The order that never shows half a file</td></tr>
    <tr><td><code>ME-08</code></td><td>Folder Rename Cost</td><td>One row or 90,000</td></tr>
    <!-- Sync Client -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Sync Client</h3></td>
    <td><code>SC-09</code></td><td>Three-Tree Sync Model</td><td>Local, remote and the last state both agreed on</td></tr>
    <tr><td><code>SC-10</code></td><td>File Watchers & Full Scans</td><td>A file watcher that misses events, and a full scan</td></tr>
    <tr><td><code>SC-11</code></td><td>Conflicted Copies</td><td>Why nobody merges for you</td></tr>
    <tr><td><code>SC-12</code></td><td>Change Notification Channel</td><td>A held connection that says only "something changed"</td></tr>
    <!-- Architecture -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Architecture</h3></td>
    <td><code>AR-13</code></td><td>File Save Path</td><td>From Ctrl+S to the second laptop, with times</td></tr>
    <tr><td><code>AR-14</code></td><td>Sync Service Diagram & API</td><td>Metadata path and block path, kept apart</td></tr>
    <tr><td><code>AR-15</code></td><td>Mass Delete Protection</td><td>Undelete, versions, and checks before a mass delete</td></tr>
    <!-- Failures & Scale -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Failures & Scale</h3></td>
    <td><code>FS-16</code></td><td>Dropbox Selective Sync Bug, 2014</td><td>How a bug in Dropbox's client deleted files that people wanted to keep</td></tr>
    <tr><td><code>FS-17</code></td><td>Storage Cost per User</td><td>Free gigabytes, shared blocks and cold storage</td></tr>
    <tr><td><code>FS-18</code></td><td>Dropbox Magic Pocket & Nucleus</td><td>What they published about their own storage and sync engine</td></tr>
    <tr><td><code>FS-19</code></td><td>Journal Sharding & Shared Folders</td><td>Journals in pieces and shared folders across them</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-20</code></td><td>Code Lab</td><td>Cut a file in fixed and content-defined blocks, then insert a byte</td></tr>
    <tr><td><code>RF-21</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Block**: 4 MB and a hash of 32 bytes
- [L1] **File**: A list of hashes
- [L2] **Journal**: Every change of an account, numbered
- [L3] **Device**: A folder, a local database, a cursor
- [L4] **Conflict**: Two true versions
- [L5] **Store**: Blocks that many people share

## Reference service
100 M users, 200 files changed per user and month, blocks of 4 MB, 3 devices per user

## Running example
The file `thesis.docx`, edited on a laptop in a plane and on a desktop at home
