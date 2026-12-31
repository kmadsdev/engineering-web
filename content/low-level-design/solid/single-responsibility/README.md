<!-- HP-05.25 | plan | S -->
# Single Responsibility
`HP-05.25` [Low-Level Design](../../README.md) › Design Principles › SOLID

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A class should answer to one group of people. The page goes from a shared helper that two departments change for different reasons to merge conflicts counted in version control.

**Needs**: [Classes & Objects](../../building-blocks/classes-objects/README.md). **Leads to**: [High Cohesion & Low Coupling](../../coupling-cohesion/high-cohesion-low-coupling/README.md), [Separation of Concerns](../../coupling-cohesion/separation-of-concerns/README.md), [Open/Closed](../open-closed/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Definition -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Definition</h3></td>
    <td><code>DE-01</code></td><td>Actors as Reasons to Change</td><td>How Martin's own wording moved from "reason" to "actor"</td></tr>
    <tr><td><code>DE-02</code></td><td>Shared Helper Conflicts</td><td>How one overtime helper served finance and HR and broke one of them</td></tr>
    <tr><td><code>DE-03</code></td><td>One-Method Classes</td><td>Why "does one thing" is the wrong reading of the principle</td></tr>
    <!-- Class Decomposition -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Class Decomposition</h3></td>
    <td><code>CD-04</code></td><td>Change Coupling</td><td>How files that change together show the real responsibilities</td></tr>
    <tr><td><code>CD-05</code></td><td>Lack of Cohesion of Methods (LCOM)</td><td>What a graph of methods and fields says about a class</td></tr>
    <tr><td><code>CD-06</code></td><td>Facade After a Split</td><td>What to do with callers that used all of Employee</td></tr>
    <!-- Over-Decomposition -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Over-Decomposition</h3></td>
    <td><code>OD-07</code></td><td>Class Fragmentation</td><td>When following one request takes 40 files</td></tr>
    <tr><td><code>OD-08</code></td><td>Conway's Law in Classes</td><td>What happens to the split after a reorganization</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-09</code></td><td>Co-Change Lab</td><td>A script that finds file pairs that change together</td></tr>
    <tr><td><code>RF-10</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Line**: A shared helper called regularHours
- [L1] **Method**: Written for one department
- [L2] **Class**: Three departments in one file
- [L3] **Commit**: Two teams editing the same lines
- [L4] **Organization**: Code boundaries that follow people

## Reference class
Employee with calculatePay for finance, reportHours for HR and save for the database team

## Running example
Finance changes how overtime is counted, and the HR report is wrong the next morning
