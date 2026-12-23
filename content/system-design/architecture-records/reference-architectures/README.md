<!-- AD-07.21 | plan | S -->
# Reference Architectures
`AD-07.21` [System Design](../../README.md) › Design Process › Architecture Records

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A vendor's diagram with 14 boxes is an answer to a question that you may not have. The page starts with one box that nobody can explain and ends with the two or three standard shapes a company agrees on, so that the fourth team doesn't start from zero.

**Needs**: [C4 Model](../c4-model/README.md). **Leads to**: [Golden Paths](../../../devops-platform/internal-platforms/golden-paths/README.md), [Well-Architected Reviews](../../../cloud/cloud-models/well-architected-reviews/README.md), [Managed vs Self-Hosted Databases](../../../data-storage/choosing-a-database/managed-vs-self-hosted-databases/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Evaluation -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Evaluation</h3></td>
    <td><code>EV-01</code></td><td>Implied Scale</td><td>Recovering the load and the team size it assumes</td></tr>
    <tr><td><code>EV-02</code></td><td>Component Justification</td><td>Going from 14 to 5</td></tr>
    <tr><td><code>EV-03</code></td><td>Vendor Bias</td><td>Which boxes are there because they're on the price list</td></tr>
    <!-- Internal Standards -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Internal Standards</h3></td>
    <td><code>IS-04</code></td><td>Standard Service Shapes</td><td>Web API, worker, pipeline</td></tr>
    <tr><td><code>IS-05</code></td><td>Executable Templates</td><td>Why the template with code wins against the PDF</td></tr>
    <tr><td><code>IS-06</code></td><td>Exceptions to the Standard</td><td>How a team earns the right to be different</td></tr>
    <!-- Failures -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Failures</h3></td>
    <td><code>FA-07</code></td><td>Cargo-Cult Architecture</td><td>A design for a problem that never came</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-08</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-09</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Box**: A component with a reason, or without one
- [L1] **Assumption**: The scale the drawing was made for
- [L2] **Blueprint**: A solved problem with its numbers removed
- [L3] **Paved shape**: A drawing with working code behind it
- [L4] **Company**: Fifty services with three shapes

## Reference shop
Maré compares a cloud provider's web shop blueprint, 14 services, with its own 5

## Running example
A blueprint with 14 boxes, reduced to 5 by asking each one what breaks without it
