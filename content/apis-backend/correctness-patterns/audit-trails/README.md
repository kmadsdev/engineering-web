<!-- ENG-14.68 | plan | M -->
# Audit Trails
`ENG-14.68` [Backend & APIs](../../README.md) › Server-Side Engineering › Correctness Patterns

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

An audit trail is evidence, so it must be written with the change, survive the person who made it and show when a line is missing. The page goes from one record about one address to a court or an auditor who doesn't have to believe you.

**Needs**: [Cryptographic Hashes (SHA-256, SHA-3)](../../../security/cryptographic-primitives/cryptographic-hashes/README.md). **Leads to**: [Audit Evidence](../../../security/compliance/audit-evidence/README.md), [Change Data Capture (CDC)](../../../data-engineering/pipelines/change-data-capture/README.md), [Merkle Trees](../../../data-structures-algorithms/trees/merkle-trees/README.md), [Right to Erasure](../../../security/privacy/right-to-erasure/README.md), [Structured Logs](../../../reliability-performance/telemetry/structured-logs/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Record Content -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Record Content</h3></td>
    <td><code>RC-01</code></td><td>Actor & Impersonator</td><td>How "agent as customer" keeps both people</td></tr>
    <tr><td><code>RC-02</code></td><td>Before & After Values</td><td>Whole object or difference, and what each can answer in year 5</td></tr>
    <tr><td><code>RC-03</code></td><td>Denied & Read Access</td><td>Why failed and read-only access belongs in some trails</td></tr>
    <tr><td><code>RC-04</code></td><td>Sensitive Data Exclusion</td><td>How a password or a card number ends up in evidence</td></tr>
    <!-- Capture -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Capture</h3></td>
    <td><code>CA-05</code></td><td>Transactional Capture</td><td>Why a log line after the commit is a hope and not a proof</td></tr>
    <tr><td><code>CA-06</code></td><td>Triggers vs Application Code vs CDC</td><td>Which of them knows the person behind the UPDATE</td></tr>
    <tr><td><code>CA-07</code></td><td>Job & Migration Attribution</td><td>How to name the author when a script changes a million rows</td></tr>
    <!-- Integrity & Retention -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Integrity & Retention</h3></td>
    <td><code>IR-08</code></td><td>Hash Chaining</td><td>How a missing line shows, and what the chain alone can't stop</td></tr>
    <tr><td><code>IR-09</code></td><td>Write-Once Storage</td><td>Why the trail lies where the administrator can't write</td></tr>
    <tr><td><code>IR-10</code></td><td>Retention & Erasure</td><td>Storage and price for 7 years, and the law that wants names erased</td></tr>
    <!-- Access -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Access</h3></td>
    <td><code>AC-11</code></td><td>Customer-Facing Audit Logs</td><td>Which part of the trail is a product feature</td></tr>
    <tr><td><code>AC-12</code></td><td>Audit Indexes</td><td>Which 3 indexes answer nearly all questions</td></tr>
    <tr><td><code>AC-13</code></td><td>Audit Trail vs Log vs Event</td><td>Three streams that look alike and have different promises</td></tr>
    <tr><td><code>AC-14</code></td><td>Failures</td><td>Trails switched off for speed, everyone is "admin", clocks that disagree</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-15</code></td><td>Code Lab</td><td>A chained trail, and a check that finds the removed line</td></tr>
    <tr><td><code>RF-16</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-17</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Record**: Who, what, when, from where and why
- [L1] **Difference**: The value before and the value after
- [L2] **Commit**: Change and record, both or neither
- [L3] **Chain**: A 32-byte hash that covers the line before
- [L4] **Store**: A place where the author can't delete
- [L5] **Search**: One question answered from billions of lines
- [L6] **Auditor**: A stranger who looks for the gap

## Reference trail
Every change to 40,000,000 orders by staff, keys and jobs, kept for 7 years

## Running example
A support agent changes the address of ord_7Q2M9KX4 while logged in as the customer
