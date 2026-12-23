<!-- NW-13.28 | plan | M -->
# Workload Identity Federation
`NW-13.28` [Cloud](../../README.md) › Cloud Services › Accounts & Access

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

The workload shows a short token signed by its own platform, and the cloud exchanges it for a key that lives an hour. The page starts at the claims of one JWT and the public key that checks them, writes the trust policy line by line, and ends at a company that deletes its last 340 long-lived keys.

**Needs**: [JSON Web Tokens (JWT)](../../../security/authentication/json-web-tokens/README.md), [Cloud IAM Roles & Policies](../cloud-iam-roles-policies/README.md), [Digital Signatures (Ed25519)](../../../security/cryptographic-primitives/digital-signatures/README.md). **Leads to**: [Service Identity (mTLS, SPIFFE)](../../../security/authentication/service-identity/README.md), [Pipelines as Code (GitHub Actions, GitLab CI)](../../../devops-platform/continuous-integration/pipelines-as-code/README.md), [Key Rotation](../../../security/cryptography-in-practice/key-rotation/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- OIDC Token Exchange -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>OIDC Token Exchange</h3></td>
    <td><code>OT-01</code></td><td>Token Claims (sub, aud, exp)</td><td>Which claims GitHub signs, and what each proves</td></tr>
    <tr><td><code>OT-02</code></td><td>Signature Verification (JWKS)</td><td>Discovery document, key set, caching and rotation</td></tr>
    <tr><td><code>OT-03</code></td><td>Security Token Service (STS)</td><td>What the token service returns, and how long it lives</td></tr>
    <!-- Trust Policies -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Trust Policies</h3></td>
    <td><code>TP-04</code></td><td>Wildcard Subjects</td><td>How a loose subject let any repository assume a role</td></tr>
    <tr><td><code>TP-05</code></td><td>Audience</td><td>Why a token meant for one cloud must be useless at another</td></tr>
    <tr><td><code>TP-06</code></td><td>Subject Claim Scoping</td><td>Which part of the subject to bind for a deploy to production</td></tr>
    <!-- Identity Providers -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Identity Providers</h3></td>
    <td><code>IP-07</code></td><td>Projected Service Account Tokens</td><td>How a projected token replaces the role of the node</td></tr>
    <tr><td><code>IP-08</code></td><td>Cross-Cloud Federation</td><td>A job in Google Cloud that reads one bucket in AWS</td></tr>
    <tr><td><code>IP-09</code></td><td>X.509 Workload Certificates</td><td>Certificates for the warehouse server that no issuer knows</td></tr>
    <!-- Migration from Static Keys -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Migration from Static Keys</h3></td>
    <td><code>MF-10</code></td><td>Static Key Removal</td><td>Finding, replacing and disabling them in an order that breaks nothing</td></tr>
    <tr><td><code>MF-11</code></td><td>Identity Provider Outage</td><td>What a deploy can still do when the token can't be had</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-12</code></td><td>Token Exchange Comparison</td><td>Endpoints, claims and lifetimes at AWS, Google, Azure and Kubernetes</td></tr>
    <tr><td><code>RF-13</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-14</code></td><td>Sources</td><td>Specifications and incident reports behind each claim</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Claim**: sub, aud and exp, strings that decide everything
- [L1] **Signature**: Checked with a key that anyone may download
- [L2] **Trust policy**: Which strings are good enough for this role
- [L3] **Exchange**: A foreign token in, a cloud session out
- [L4] **Platform**: A build system, a cluster or another cloud as issuer
- [L5] **Company**: Hundreds of static keys that can go

## Reference trust
GitHub Actions in marola/checkout deploys to 1 role, 200 runs per day, tokens valid 5 minutes

## Running example
One deploy job that asks for a token, trades it, and pushes an image
