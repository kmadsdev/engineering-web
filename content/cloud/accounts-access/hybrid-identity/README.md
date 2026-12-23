<!-- NW-13.31 | plan | M -->
# Hybrid Identity (Entra ID, Active Directory)
`NW-13.31` [Cloud](../../README.md) › Cloud Services › Accounts & Access

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Most companies have a directory in a server room that speaks Kerberos and another in the cloud that speaks tokens. The page starts at a password hash that is hashed again and synchronized every 2 minutes, and ends at intrusions that walked over that bridge from a file server to every mailbox.

**Needs**: [Kerberos](../../../security/authentication/kerberos/README.md), [Directory Services (LDAP, SCIM)](../../../security/authentication/directory-services/README.md), [Single Sign-On (SAML, OpenID Connect)](../../../security/authentication/single-sign-on/README.md). **Leads to**: [Microsoft Azure](../../providers/microsoft-azure/README.md), [Zero Trust](../../../security/core-principles/zero-trust/README.md), [Multi-Factor Authentication (MFA)](../../../security/authentication/multi-factor-authentication/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Directory Synchronization -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Directory Synchronization</h3></td>
    <td><code>DS-01</code></td><td>Source Anchor (ImmutableID)</td><td>Which attribute joins two accounts, and what happens when it changes</td></tr>
    <tr><td><code>DS-02</code></td><td>AD Forests vs Entra Tenants</td><td>Why units and group policies don't travel to the cloud</td></tr>
    <!-- Sign-In Methods -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Sign-In Methods</h3></td>
    <td><code>SM-03</code></td><td>Password Hash Sync</td><td>What password hash sync really sends, step by step</td></tr>
    <tr><td><code>SM-04</code></td><td>Pass-Through Authentication</td><td>How pass-through authentication depends on one agent in Hamburg</td></tr>
    <tr><td><code>SM-05</code></td><td>Federated Sign-In (AD FS)</td><td>Who signs, and why a stolen signing key is worse than any password</td></tr>
    <!-- Users & Devices -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Users & Devices</h3></td>
    <td><code>UD-06</code></td><td>User Offboarding</td><td>Every session that outlives a disabled account, in minutes</td></tr>
    <tr><td><code>UD-07</code></td><td>Hybrid Join & Primary Refresh Tokens</td><td>How a device gets a ticket and a token at one login</td></tr>
    <tr><td><code>UD-08</code></td><td>Conditional Access</td><td>How device, place and risk change the answer</td></tr>
    <!-- Hybrid Attack Paths -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Hybrid Attack Paths</h3></td>
    <td><code>HA-09</code></td><td>Sync Server Privileges (Tier 0)</td><td>What its account may do, and how attackers used it</td></tr>
    <tr><td><code>HA-10</code></td><td>Golden SAML</td><td>How tokens forged with a stolen key passed every check in 2020</td></tr>
    <tr><td><code>HA-11</code></td><td>Break-Glass Accounts</td><td>Two logins that need neither bridge nor phone</td></tr>
    <!-- Cloud-Only Identity -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Cloud-Only Identity</h3></td>
    <td><code>CO-12</code></td><td>Domain Controller Retirement</td><td>What still needs it, and in which order it goes away</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-13</code></td><td>Sign-In Method Comparison</td><td>Dependencies, failure behavior and attack surface</td></tr>
    <tr><td><code>RF-14</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-15</code></td><td>Sources</td><td>Where every claim comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Hash**: MD4 of a password, wrapped before it leaves the building
- [L1] **Ticket and token**: Two proofs that can't read each other
- [L2] **Anchor**: The attribute that says both accounts are one person
- [L3] **Sync server**: A small machine with the rights of a domain controller
- [L4] **Tenant**: Every cloud application trusts it
- [L5] **Company**: Joiners, movers, leavers and intruders

## Reference bridge
marola.local with 900 people, 2 domain controllers, 1 sync server, 1 Entra tenant

## Running example
Ana's last day, from the HR system at 17:00 to the last token that still works
