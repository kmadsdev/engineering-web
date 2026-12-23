<!-- AD-07.01 | plan | M -->
# Functional Requirements
`AD-07.01` [System Design](../../README.md) › Design Process › Requirements

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A requirement is a sentence that someone can test and someone else can refuse. The page starts at one sentence, "users can cancel an order", finds the nine decisions hidden in it, and ends at a company where three teams build against the same list.

**Leads to**: [Non-Functional Requirements](../non-functional-requirements/README.md), [Core Entities & Interfaces](../core-entities-interfaces/README.md), [Use Case Diagrams](../../../low-level-design/uml-diagrams/use-case-diagrams/README.md), [State Machine Diagrams](../../../low-level-design/uml-diagrams/state-machine-diagrams/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Testable Requirements -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Testable Requirements</h3></td>
    <td><code>TR-01</code></td><td>Actor, Action & Result</td><td>The smallest requirement that a test can fail</td></tr>
    <tr><td><code>TR-02</code></td><td>Hidden Decisions</td><td>What one sentence leaves undecided</td></tr>
    <tr><td><code>TR-03</code></td><td>Vague Words</td><td>Why "fast", "support" and "manage" cost weeks later</td></tr>
    <tr><td><code>TR-04</code></td><td>Requirement vs Solution</td><td>When "send it to a queue" was never a requirement</td></tr>
    <!-- Discovery -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Discovery</h3></td>
    <td><code>DI-05</code></td><td>User Goals</td><td>What the seller really wanted when he asked for an export button</td></tr>
    <tr><td><code>DI-06</code></td><td>State Tables</td><td>How an order's state table finds the missing rules</td></tr>
    <tr><td><code>DI-07</code></td><td>Out-of-Scope List</td><td>Why three features you say no to shape a design more than ten you accept</td></tr>
    <tr><td><code>DI-08</code></td><td>Minimum Viable Path</td><td>What to build first so that money moves end to end</td></tr>
    <!-- Design Impact -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Design Impact</h3></td>
    <td><code>DE-09</code></td><td>Requirements as Design Drivers</td><td>How one line creates a queue, an index or a second database</td></tr>
    <tr><td><code>DE-10</code></td><td>Conflicting Requirements</td><td>Instant refund against fraud review, and who decides</td></tr>
    <tr><td><code>DE-11</code></td><td>Interview Scoping Questions</td><td>Which five questions to ask before drawing anything</td></tr>
    <!-- Traceability -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Traceability</h3></td>
    <td><code>TA-12</code></td><td>Acceptance Tests</td><td>How a requirement survives its author leaving</td></tr>
    <tr><td><code>TA-13</code></td><td>Unwritten Assumptions</td><td>How an unwritten assumption about partial cancellation cost a quarter</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-14</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-15</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Sentence**: One actor, one action, one visible result
- [L1] **Rule**: What happens at 14:03 when the parcel is already in the van
- [L2] **Scenario**: A chain of rules that one person lives through
- [L3] **Feature**: Scenarios that ship together or not at all
- [L4] **System boundary**: What we do, what a partner does, what nobody does
- [L5] **Portfolio**: The list that decides two quarters of work for 40 people

## Reference shop
Maré, 12 services, 40 engineers, 1 M orders/day, 2,800/min at peak, PostgreSQL 17

## Running example
The sentence "users can cancel an order", from a chat message to 9 testable rules and one refused feature
