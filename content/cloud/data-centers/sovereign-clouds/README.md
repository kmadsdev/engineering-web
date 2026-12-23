<!-- NW-13.45 | plan | M -->
# Sovereign Clouds
`NW-13.45` [Cloud](../../README.md) › Inside a Cloud › Data Centers

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A server in Frankfurt can belong to a company that must obey a judge in another country. The page starts at the key that decrypts one record and asks who can use it, moves on to operators, updates and courts, and ends at states that pay more for a smaller cloud. Where data must be stored by law is at ENG-16.89.

**Needs**: [Data Residency](../../../security/privacy/data-residency/README.md), [Envelope Encryption & KMS](../../../security/cryptography-in-practice/envelope-encryption-kms/README.md). **Leads to**: [Vendor Lock-In & Portability](../../cloud-models/vendor-lock-in-portability/README.md), [Confidential Computing](../../../security/cryptography-in-practice/confidential-computing/README.md), [Privacy Laws (GDPR, LGPD)](../../../security/privacy/privacy-laws/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Foreign Legal Access -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Foreign Legal Access</h3></td>
    <td><code>FL-01</code></td><td>CLOUD Act Jurisdiction</td><td>What the CLOUD Act reaches, and why a German address doesn't settle it</td></tr>
    <tr><td><code>FL-02</code></td><td>Disclosable Data</td><td>Following the order through storage, keys, memory and logs</td></tr>
    <tr><td><code>FL-03</code></td><td>French Senate Hearing, 2025</td><td>What a provider said under oath in 2025, and what it didn't</td></tr>
    <!-- Sovereign Designs -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Sovereign Designs</h3></td>
    <td><code>SD-04</code></td><td>External Key Management (HYOK)</td><td>How an external key manager can refuse, and what stops with it</td></tr>
    <tr><td><code>SD-05</code></td><td>Local Operating Staff</td><td>How support works when the engineer who knows the bug can't log in</td></tr>
    <tr><td><code>SD-06</code></td><td>Isolated Partitions</td><td>Which services, names and bills must be cut from the parent</td></tr>
    <tr><td><code>SD-07</code></td><td>Licensed Operator Model (Bleu, S3NS, Delos)</td><td>What Bleu, S3NS and Delos put between customer and vendor</td></tr>
    <tr><td><code>SD-08</code></td><td>Air-Gapped Regions</td><td>How a cloud gets updates when no cable leaves the building</td></tr>
    <!-- Supplier Dependence -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Supplier Dependence</h3></td>
    <td><code>SU-09</code></td><td>Disconnected Operation</td><td>What still runs when licenses, patches and certificates stop</td></tr>
    <tr><td><code>SU-10</code></td><td>Hardware & Source Code Dependence</td><td>Dependence that no contract removes</td></tr>
    <!-- Cost of Sovereignty -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Cost of Sovereignty</h3></td>
    <td><code>CS-11</code></td><td>Service Gap & Price Premium</td><td>Why a small partition can't have the prices of a large one</td></tr>
    <tr><td><code>CS-12</code></td><td>Certification Schemes (SecNumCloud, C5, EUCS)</td><td>How SecNumCloud, C5 and the EU's framework differ in what they test</td></tr>
    <tr><td><code>CS-13</code></td><td>Data Classification by Damage</td><td>Sorting the insurer's 60 TB by damage, not by feeling</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-14</code></td><td>Sovereign Offer Comparison</td><td>Operator, owner, keys, staff, updates, law and exit side by side</td></tr>
    <tr><td><code>RF-15</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-16</code></td><td>Sources</td><td>Laws, schemes and statements behind each claim</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Key**: Whoever can use it can read
- [L1] **Administrator**: A person with a passport, an employer and a shift
- [L2] **Update**: Code from abroad that runs with full rights
- [L3] **Operator**: A legal entity with owners
- [L4] **Jurisdiction**: A court that can order the operator
- [L5] **State**: Budget, supply and dependence

## Reference customer
A health insurer with 4 million members, 60 TB, weighing 5 offers from public region to own building

## Running example
One court order from abroad that asks for the file of member 2,301,118
