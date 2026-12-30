<!-- ENG-14.47 | plan | M -->
# Webhook Signatures & Retries
`ENG-14.47` [Backend & APIs](../../README.md) › API Contracts › Developer-Facing APIs

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Anyone can post JSON to a public URL, so the receiver has to check a signature, a time and an id before it ships a teapot. The page goes from the exact bytes under a 32-byte signature to a receiver that survives six hours of delayed events in the wrong order.

**Needs**: [Webhooks](../../push-streaming-styles/webhooks/README.md), [Message Authentication (HMAC)](../../../security/cryptographic-primitives/message-authentication/README.md). **Leads to**: [Idempotency](../../correctness-patterns/idempotency/README.md), [Reconciliation](../../correctness-patterns/reconciliation/README.md), [Transactional Inbox](../../../distributed-systems/transaction-protocols/transactional-inbox/README.md), [Key Rotation](../../../security/cryptography-in-practice/key-rotation/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Authenticity -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Authenticity</h3></td>
    <td><code>AU-01</code></td><td>Signed Payload</td><td>Why id, time and raw body are joined, and what one space does</td></tr>
    <tr><td><code>AU-02</code></td><td>Raw Body Access</td><td>How five frameworks destroy the bytes you need</td></tr>
    <tr><td><code>AU-03</code></td><td>Constant-Time Comparison</td><td>What an early exit in a comparison gives away</td></tr>
    <tr><td><code>AU-04</code></td><td>Timestamp Tolerance</td><td>What it stops, and why retries need a fresh signature</td></tr>
    <tr><td><code>AU-05</code></td><td>Secret Rotation</td><td>How a rotation accepts both for a day</td></tr>
    <tr><td><code>AU-06</code></td><td>HMAC vs Asymmetric Signatures</td><td>Who can forge what when the receiver is broken into</td></tr>
    <!-- Event Processing -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Event Processing</h3></td>
    <td><code>EP-07</code></td><td>Asynchronous Processing</td><td>Why a 2xx must come before the slow part</td></tr>
    <tr><td><code>EP-08</code></td><td>Event Deduplication</td><td>How a unique index beats two deliveries at the same moment</td></tr>
    <tr><td><code>EP-09</code></td><td>Out-of-Order Events</td><td>What to do with a refund for an order that isn't paid yet</td></tr>
    <tr><td><code>EP-10</code></td><td>State Refetch</td><td>When fetching the order again is the simplest answer</td></tr>
    <!-- Retry Schedule -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Retry Schedule</h3></td>
    <td><code>RS-11</code></td><td>Backoff Schedule</td><td>A typical row of attempts over three days, added up</td></tr>
    <tr><td><code>RS-12</code></td><td>Response Code Handling</td><td>How 410, 429, 500 and a time-out change the next attempt</td></tr>
    <tr><td><code>RS-13</code></td><td>Missed Event Recovery</td><td>How a nightly list call finds what never came</td></tr>
    <!-- Production -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Production</h3></td>
    <td><code>PR-14</code></td><td>Receiver Implementation</td><td>From socket to shipped teapot, with every check in order</td></tr>
    <tr><td><code>PR-15</code></td><td>Failures</td><td>Signature checks switched off, clocks that drifted, a queue full of old events</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-16</code></td><td>Code Lab</td><td>A receiver that is attacked with copies, changes and delays</td></tr>
    <tr><td><code>RF-17</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-18</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Byte**: The raw body, before any parser touches it
- [L1] **Signature**: 32 bytes, written as 64 hex digits
- [L2] **Timestamp**: A number that makes an old copy worthless
- [L3] **Event id**: The name under which this event is handled once
- [L4] **Receiver**: A handler that stores first and works later
- [L5] **Secret**: A key that must change without a lost event
- [L6] **Integration**: A shop that ships because it believes a request

## Reference delivery
order.paid with a timestamped HMAC-SHA256 signature and a tolerance of 300 s

## Running example
order.paid arrives twice, and order.refunded arrives before both
