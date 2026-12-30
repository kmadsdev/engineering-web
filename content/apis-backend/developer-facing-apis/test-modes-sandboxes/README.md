<!-- ENG-14.46 | plan | S -->
# Test Modes & Sandboxes
`ENG-14.46` [Backend & APIs](../../README.md) › API Contracts › Developer-Facing APIs

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A test mode is the same API with a wall in the data, so that everything works and nothing is real. The page goes from the prefix of one key to the question of how far a fake bank should behave like a true one.

**Needs**: [API Keys](../../../security/authentication/api-keys/README.md). **Leads to**: [Quickstarts & Upgrade Guides](../quickstarts-upgrade-guides/README.md), [Integration Tests](../../../engineering-craft/test-levels/integration-tests/README.md), [Card Tokenization](../../../internet-platforms/card-payments/card-tokenization/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Isolation -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Isolation</h3></td>
    <td><code>IS-01</code></td><td>Shared vs Separate Systems</td><td>A flag in each row against a second copy, and how each one leaks</td></tr>
    <tr><td><code>IS-02</code></td><td>Key Prefixes</td><td>How a prefix prevents the most expensive mistake</td></tr>
    <tr><td><code>IS-03</code></td><td>Side Effect Suppression</td><td>Which emails, webhooks and payouts must stop, and which should run</td></tr>
    <!-- Simulation -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Simulation</h3></td>
    <td><code>SI-04</code></td><td>Magic Test Values</td><td>How fixed inputs trigger 12 kinds of trouble</td></tr>
    <tr><td><code>SI-05</code></td><td>Test Clocks</td><td>How a subscription lives through a year in a test</td></tr>
    <tr><td><code>SI-06</code></td><td>Test Data Isolation</td><td>How parallel test runs avoid each other's data</td></tr>
    <!-- Production Gap -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Production Gap</h3></td>
    <td><code>PG-07</code></td><td>Sandbox & Production Differences</td><td>Limits, delays and odd data that only production has</td></tr>
    <tr><td><code>PG-08</code></td><td>Failures</td><td>Test keys in a live shop, load tests that filled the shared sandbox</td></tr>
    <!-- Reference -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-09</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Key prefix**: Four letters that decide whether money moves
- [L1] **Row**: A livemode flag in every table and every index
- [L2] **Magic value**: A card number that is always declined
- [L3] **Simulated clock**: 60 days that pass in a second
- [L4] **Separate world**: Own data, own limits, own webhooks
- [L5] **Launch**: The day when only the key changes

## Reference modes
sk_test_ and sk_live_ keys on the same Orchard servers, with a simulated bank

## Running example
A developer tests a dispute that in real life takes 60 days
