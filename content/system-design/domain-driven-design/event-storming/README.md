<!-- AD-07.45 | plan | S -->
# Event Storming
`AD-07.45` [System Design](../../README.md) › Architecture Styles › Domain-Driven Design

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Give the people who know the business a wall and orange notes, and let them put facts in order. The page starts with one note, "Parcel returned", and ends with candidate boundaries and the three places where nobody agrees.

**Needs**: [Domain Events](../domain-events/README.md). **Leads to**: [Bounded Contexts](../bounded-contexts/README.md), [Aggregates](../aggregates/README.md), [Service Decomposition](../../microservice-patterns/service-decomposition/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Workshop -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Workshop</h3></td>
    <td><code>WO-01</code></td><td>Domain Events First</td><td>Why facts come before actors, screens and tables</td></tr>
    <tr><td><code>WO-02</code></td><td>Notation Colors</td><td>Command, actor, rule, outside system, question</td></tr>
    <tr><td><code>WO-03</code></td><td>Timeline Ordering</td><td>What the argument about two notes reveals</td></tr>
    <!-- Results -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Results</h3></td>
    <td><code>RE-04</code></td><td>Pivotal Events</td><td>The notes where the business changes hands</td></tr>
    <tr><td><code>RE-05</code></td><td>Context Candidates</td><td>Reading a context out of 143 notes</td></tr>
    <tr><td><code>RE-06</code></td><td>Hotspots</td><td>Leaving with questions and owners</td></tr>
    <!-- Facilitation -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Facilitation</h3></td>
    <td><code>FA-07</code></td><td>Participants</td><td>The one person who really handles returns</td></tr>
    <tr><td><code>FA-08</code></td><td>Unused Workshop Output</td><td>How the photo of a workshop became its only result</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-09</code></td><td>Facilitator's Sheet</td><td>Six hours, minute by minute</td></tr>
    <tr><td><code>RF-10</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Note**: A fact in the past tense
- [L1] **Disagreement**: Two people, two positions
- [L2] **Line**: Facts from left to right in time
- [L3] **Cluster**: Notes that belong together
- [L4] **System**: Boundaries seen before any code

## Reference workshop
Maré's returns process, 12 people, 8 m of paper, 6 hours, 143 notes

## Running example
The note "Parcel returned", which two departments place in two different positions
