<!-- AD-08.06 | plan | S -->
# End-to-End Argument
`AD-08.06` [Distributed Systems](../../README.md) › Theory › Fundamental Limits

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A file crosses five hops with a perfect checksum on each, and arrives corrupt because a router flipped a bit in its own memory. Only the two ends can say that the job is done. The page follows one bit through the layers and up to deduplication in payments and encryption in chat apps.

**Needs**: [Fallacies of Distributed Computing](../fallacies-of-distributed-computing/README.md). **Leads to**: [Exactly-Once Processing](../../delivery-guarantees/exactly-once-processing/README.md), [Transactional Inbox](../../transaction-protocols/transactional-inbox/README.md), [Snapshots & Checksums (ZFS, Btrfs)](../../../operating-systems-virtualization/file-systems/snapshots-checksums/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Argument -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Argument</h3></td>
    <td><code>AR-01</code></td><td>Corruption Between Link Checksums</td><td>Why five clean links deliver a corrupt file</td></tr>
    <tr><td><code>AR-02</code></td><td>End-to-End Checks</td><td>What only the application knows about being done</td></tr>
    <tr><td><code>AR-03</code></td><td>Hop-by-Hop Retries</td><td>When a retry per hop beats a retry of 1 GB, computed</td></tr>
    <!-- Applications -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Applications</h3></td>
    <td><code>AP-04</code></td><td>Duplicate Suppression Above TCP</td><td>Why a reliable stream still creates two purchases</td></tr>
    <tr><td><code>AP-05</code></td><td>Broker vs Application Acknowledgments</td><td>Received, stored and processed are three different facts</td></tr>
    <tr><td><code>AP-06</code></td><td>End-to-End Encryption</td><td>What a server in the middle of a chat can and can't see</td></tr>
    <tr><td><code>AP-07</code></td><td>TCP Checksum Failures</td><td>Measured rates of bad segments with a valid checksum</td></tr>
    <tr><td><code>AP-08</code></td><td>Middleboxes & Counterarguments</td><td>Firewalls, caches and accelerators that live in the middle for good reasons</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-09</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-10</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Bit**: Flipped in memory between two correct checksums
- [L1] **Hop**: Checks the wire, not itself
- [L2] **Path**: Five promises that don't add up to one
- [L3] **Endpoint**: The only place that knows what correct means
- [L4] **System**: Duplicate orders, private messages, verified backups

## Reference transfer
1 GB file over 5 hops, a CRC-32 on every link, one bad memory chip in hop 3

## Running example
One flipped bit in an invoice file that every link reported as clean
