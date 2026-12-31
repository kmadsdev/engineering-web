<!-- HP-05.12 | plan | S -->
# Aggregation
`HP-05.12` [Low-Level Design](../../README.md) › Object-Oriented Design › Class Relationships

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Aggregation is a group whose members live without it. The page goes from a borrowed pointer that can dangle to a term that UML's own authors left vague.

**Needs**: [Association](../association/README.md). **Leads to**: [Composition](../composition/README.md), [Aggregates](../../../system-design/domain-driven-design/aggregates/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Non-Owning References -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Non-Owning References</h3></td>
    <td><code>NO-01</code></td><td>Borrowed, Shared & Weak References</td><td>How C++, Rust and Swift write down "not mine"</td></tr>
    <tr><td><code>NO-02</code></td><td>Dangling References</td><td>Null, tombstone or prevented delete once track 7 is gone</td></tr>
    <tr><td><code>NO-03</code></td><td>Shallow Copy</td><td>Why a shallow copy is the right one here</td></tr>
    <!-- UML Aggregation -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>UML Aggregation</h3></td>
    <td><code>UA-04</code></td><td>White Diamond Semantics</td><td>Why the UML specification leaves its meaning open</td></tr>
    <tr><td><code>UA-05</code></td><td>Ownership Questions</td><td>Who creates it, who deletes it, may it be shared</td></tr>
    <!-- Related Concepts -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Related Concepts</h3></td>
    <td><code>RC-06</code></td><td>ON DELETE SET NULL</td><td>How the database says that the part may outlive the whole</td></tr>
    <tr><td><code>RC-07</code></td><td>Aggregation vs DDD Aggregates</td><td>Two terms that mean nearly opposite things</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-08</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-09</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Borrowed reference**: An address without the right to free it
- [L1] **Member list**: 50 references of 8 bytes each
- [L2] **Shared part**: One track in many playlists
- [L3] **Lifetime**: The part goes on when the group ends
- [L4] **Product**: What the user sees when a member has vanished

## Reference model
Playlist with 50 references to tracks in a library of 20,000 tracks

## Running example
Track 7 is deleted from the library while two playlists still list it
