<!-- HP-05.126 | plan | S -->
# Design a Library Management System
`HP-05.126` [Low-Level Design](../../README.md) › LLD Practice Problems › Medium Problems

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

People ask for a title and take home a copy, and that difference carries the whole model. The page goes from one barcode to a city with 30 branches.

**Needs**: [Class Diagrams](../../uml-diagrams/class-diagrams/README.md). **Leads to**: [Design a Hotel Management System](../design-a-hotel-management-system/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Holds -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Holds</h3></td>
    <td><code>HO-01</code></td><td>Hold Priority</td><td>Six waiting, one copy, and one person who holds it in his hand</td></tr>
    <tr><td><code>HO-02</code></td><td>Hold Expiry</td><td>A promise that expires and passes on</td></tr>
    <tr><td><code>HO-03</code></td><td>Title-Level Hold Queue</td><td>Why holds belong to the title and not to the copy</td></tr>
    <!-- Lending Rules -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Lending Rules</h3></td>
    <td><code>LR-04</code></td><td>Loan Limits</td><td>Two desks and one member's limit</td></tr>
    <tr><td><code>LR-05</code></td><td>Renewals</td><td>A rule that reads another object</td></tr>
    <tr><td><code>LR-06</code></td><td>Due Dates & Fines</td><td>Due dates, closing days and fines in cents</td></tr>
    <tr><td><code>LR-07</code></td><td>Lost Item Reversal</td><td>Undoing a charge</td></tr>
    <!-- Implementation -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Implementation</h3></td>
    <td><code>IM-08</code></td><td>Library System in Java & Python</td><td>Lending, returning, holds and fines</td></tr>
    <tr><td><code>IM-09</code></td><td>Lending Rule Tests</td><td>A return with a queue, an expired hold, the sixth book</td></tr>
    <!-- Extensions -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Extensions</h3></td>
    <td><code>EX-10</code></td><td>Inter-Branch Transfers</td><td>Whether a copy goes back or stays where it landed</td></tr>
    <tr><td><code>EX-11</code></td><td>E-Book Licenses</td><td>One reader at a time without a physical thing</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-12</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-13</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Copy**: A barcode with a place and a state
- [L1] **Title**: What people look for
- [L2] **Loan**: A copy, a member and a date
- [L3] **Queue**: Members waiting for a title
- [L4] **City**: Copies that travel between branches

## Reference library
40,000 titles, 65,000 copies, 9,000 members, loans of 21 days, at most 5

## Running example
A copy of Dune comes back while 6 members wait and one of them is at the shelf
