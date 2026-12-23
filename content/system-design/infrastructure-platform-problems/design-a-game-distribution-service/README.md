<!-- AD-07.127 | plan | M -->
# Design a Game Distribution Service (Steam)
`AD-07.127` [System Design](../../README.md) › System Design Practice Problems › Infrastructure & Platform Problems

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

What only this problem teaches is a flood with a date, more bytes than the internet has room for, so you send them before anyone may use them. The page starts with one chunk of 1 MB and its hash and ends with a release evening of 93 Tbit/s that was won five days earlier.

**Needs**: [Content Addressing & Deduplication](../../../data-storage/object-storage-features/content-addressing-deduplication/README.md), [Content Delivery Networks (CDNs)](../../../networking/proxies-cdns/content-delivery-networks/README.md). **Leads to**: [Delta Patching](../../../internet-platforms/game-distribution/delta-patching/README.md), [Purchases & Game Libraries](../../../internet-platforms/game-distribution/purchases-game-libraries/README.md), [Digital Rights Management (DRM)](../../../internet-platforms/video-streaming/digital-rights-management/README.md), [CDN Servers Inside Internet Providers](../../../networking/edge-networks/cdn-servers-inside-internet-providers/README.md), [Design a File Sync Service (Dropbox)](../../medium-system-problems/design-a-file-sync-service/README.md).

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
    <td><code>LE-01</code></td><td>Release Egress</td><td>1 EB within a day is 93 Tbit/s</td></tr>
    <tr><td><code>LE-02</code></td><td>Download Time per Player</td><td>2.2 hours at 100 Mbit/s, and what the disk adds</td></tr>
    <!-- Content Format -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Content Format</h3></td>
    <td><code>CF-03</code></td><td>Chunks & Manifests</td><td>A version as a list of hashes</td></tr>
    <tr><td><code>CF-04</code></td><td>Patch Size & Chunk Alignment</td><td>How moving one file inside an archive makes 40 GB of patch</td></tr>
    <tr><td><code>CF-05</code></td><td>Depot Branches</td><td>Beta, old version and language packs that share chunks</td></tr>
    <!-- Release Evening -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Release Evening</h3></td>
    <td><code>RE-06</code></td><td>Encrypted Preload</td><td>Everyone has the bytes, nobody has the key</td></tr>
    <tr><td><code>RE-07</code></td><td>Unlock at 18:00</td><td>A key of 32 bytes for 10 M people, instead of 100 GB</td></tr>
    <tr><td><code>RE-08</code></td><td>Cache Fill & Regional Hot Sets</td><td>The same 100 GB in every city</td></tr>
    <tr><td><code>RE-09</code></td><td>Download Throttling</td><td>Asking players to wait, in a friendly way</td></tr>
    <!-- Client -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Client</h3></td>
    <td><code>CL-10</code></td><td>Download, Verify & Install Path</td><td>From chunk to playable file, with times</td></tr>
    <tr><td><code>CL-11</code></td><td>Interrupted Update</td><td>Power off at 73 %, and a game that still starts</td></tr>
    <tr><td><code>CL-12</code></td><td>Local Network Transfers</td><td>The second computer in the house as a server</td></tr>
    <!-- Store & Ownership -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Store & Ownership</h3></td>
    <td><code>SO-13</code></td><td>Purchase & Entitlement Records</td><td>Rows with real values, and calls</td></tr>
    <tr><td><code>SO-14</code></td><td>Offline Play</td><td>A license that works in a train</td></tr>
    <tr><td><code>SO-15</code></td><td>Refund & Revocation</td><td>Taking back what is already on a disk</td></tr>
    <tr><td><code>SO-16</code></td><td>Store Traffic at Sale Start</td><td>The minute when everyone reloads</td></tr>
    <!-- Architecture -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Architecture</h3></td>
    <td><code>AR-17</code></td><td>Distribution Diagram</td><td>Publisher, builder, store, license, content</td></tr>
    <tr><td><code>AR-18</code></td><td>Publisher Upload & Build</td><td>100 GB in, only new chunks kept</td></tr>
    <!-- Failures & Scale -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Failures & Scale</h3></td>
    <td><code>FS-19</code></td><td>Silksong Launch, September 2025</td><td>A small game of a few gigabytes that took down several stores</td></tr>
    <tr><td><code>FS-20</code></td><td>Bad Patch Rollback</td><td>4 M players who already have it</td></tr>
    <tr><td><code>FS-21</code></td><td>Cost per Installed Game</td><td>Traffic against a price of 60 dollars</td></tr>
    <tr><td><code>FS-22</code></td><td>Terabyte Games</td><td>What 100 times the bytes means, and playing before it's complete</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-23</code></td><td>Code Lab</td><td>Chunk two versions of a folder and measure the patch</td></tr>
    <tr><td><code>RF-24</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Chunk**: 1 MB, squeezed, encrypted, named by its hash
- [L1] **Depot**: 100,000 chunks and a list of them
- [L2] **License**: A row that says who may play
- [L3] **Disk**: A game that must be whole or old, never mixed
- [L4] **Evening**: 10 M people at 18:00
- [L5] **Internet provider**: A copy inside is worth more than a link

## Reference release
A game of 100 GB for 10 M buyers, 1 EB in total, chunks of 1 MB, preload 5 days before, patch of 300 MB

## Running example
One player with 100 Mbit/s who preloads on Monday, unlocks on Friday at 18:00, and patches on Tuesday
