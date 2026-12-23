<!-- AD-07.124 | plan | M -->
# Design a Git Hosting Service (GitHub)
`AD-07.124` [System Design](../../README.md) › System Design Practice Problems › Infrastructure & Platform Problems

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

What only this problem teaches is a program from the outside that you can't change, wrapped into a distributed system. The page starts with one branch name that moves from one hash to another and ends with a build farm that clones the same repository 20,000 times per hour.

**Needs**: [Git Objects (Blobs, Trees, Commits)](../../../engineering-craft/git-internals/git-objects/README.md), [Quorums (R + W > N)](../../../distributed-systems/replication-mechanics/quorums/README.md). **Leads to**: [Packfiles & Delta Compression](../../../engineering-craft/git-internals/packfiles-delta-compression/README.md), [Merge Queues](../../../devops-platform/continuous-integration/merge-queues/README.md), [Webhooks](../../../apis-backend/push-streaming-styles/webhooks/README.md), [Content Addressing & Deduplication](../../../data-storage/object-storage-features/content-addressing-deduplication/README.md), [Artifact Registries](../../../devops-platform/continuous-integration/artifact-registries/README.md).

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
    <td><code>LE-01</code></td><td>Push, Fetch & Clone Rates</td><td>231 pushes per second, and reads by machines</td></tr>
    <tr><td><code>LE-02</code></td><td>Repository Size Distribution</td><td>Most are tiny, a few decide the design</td></tr>
    <!-- Repository Storage -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Repository Storage</h3></td>
    <td><code>RS-03</code></td><td>Object Store or File System</td><td>Why Git over a remote disk is slow, counted in small reads</td></tr>
    <tr><td><code>RS-04</code></td><td>Replicated Repositories</td><td>Three folders on three machines, and who is behind</td></tr>
    <tr><td><code>RS-05</code></td><td>Reference Update Agreement</td><td>Two of three move <code>main</code>, or nobody does</td></tr>
    <tr><td><code>RS-06</code></td><td>Fork Deduplication</td><td>90,000 forks with one shared past, and a secret in it</td></tr>
    <tr><td><code>RS-07</code></td><td>Repack & Maintenance</td><td>Cleaning a house in which people live</td></tr>
    <!-- Serving Git -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Serving Git</h3></td>
    <td><code>SG-08</code></td><td>Push Request Path</td><td>From SSH to three disks and a yes, with times</td></tr>
    <tr><td><code>SG-09</code></td><td>Clone Storms from CI</td><td>The same answer computed 400 times, or once</td></tr>
    <tr><td><code>SG-10</code></td><td>Pack Reuse & Bitmaps</td><td>Finding what a client lacks without walking the past</td></tr>
    <tr><td><code>SG-11</code></td><td>Monorepo Limits</td><td>90 GB, partial clones, and one folder of it</td></tr>
    <!-- Around the Repository -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Around the Repository</h3></td>
    <td><code>AR-12</code></td><td>Pull Request Merge Check</td><td>A trial merge for every open request, again after every push</td></tr>
    <tr><td><code>AR-13</code></td><td>Hooks & Event Fan-Out</td><td>One push, and 40 things that start</td></tr>
    <tr><td><code>AR-14</code></td><td>Protected Branch Rules</td><td>Who may move <code>main</code>, checked within the push</td></tr>
    <tr><td><code>AR-15</code></td><td>Code Search Index</td><td>300 M repositories, one regular expression, and an index of three-letter pieces</td></tr>
    <!-- Architecture -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Architecture</h3></td>
    <td><code>AC-16</code></td><td>Repository Routing</td><td>From a name to three machines</td></tr>
    <tr><td><code>AC-17</code></td><td>Repository, Reference & Pull Request Tables</td><td>Rows with real values and calls</td></tr>
    <tr><td><code>AC-18</code></td><td>Git Host Diagram</td><td>Front, routing, file servers, database, events</td></tr>
    <!-- Failures & Scale -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Failures & Scale</h3></td>
    <td><code>FS-19</code></td><td>GitHub Incident, 21 October 2018</td><td>43 seconds without a link, 24 hours of repair</td></tr>
    <tr><td><code>FS-20</code></td><td>Corrupt Object</td><td>One wrong byte in one copy, found by its name</td></tr>
    <tr><td><code>FS-21</code></td><td>Cost per Active Repository</td><td>Idle folders and busy ones</td></tr>
    <tr><td><code>FS-22</code></td><td>Agent-Generated Pushes</td><td>What 100 times the commits changes when programs write them</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-23</code></td><td>Code Lab</td><td>Push to three local copies with one of them down</td></tr>
    <tr><td><code>RF-24</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Reference**: `main`, 40 letters, moved in one step
- [L1] **Pack**: Thousands of objects in one file
- [L2] **Repository**: A folder that Git expects to own
- [L3] **Push**: Three disks that agree, or none
- [L4] **Fork network**: 90,000 copies that share their past
- [L5] **Monday**: Builds that clone more than people do

## Reference host
300 M repositories, 20 M pushes per day, 3 copies each, the largest repository 90 GB, 60 % of reads from build systems

## Running example
`git push` of two commits to `main`, while 400 build machines clone and one file server dies
