<!-- ENG-14.52 | plan | S -->
# Backend for Frontend (BFF)
`ENG-14.52` [Backend & APIs](../../README.md) › Traffic Policy › API Gateway

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A phone, a web page and a partner want different answers, so each client team gets a small server of its own. The page goes from one screen that needs 9 of 60 fields to an organization chart with one backend per client.

**Needs**: [Gateway Aggregation](../gateway-aggregation/README.md). **Leads to**: [GraphQL](../../request-response-styles/graphql/README.md), [Micro-Frontends](../../../client-engineering/frontend-architecture/micro-frontends/README.md), [Supporting Old Versions](../../../client-engineering/mobile-operations/supporting-old-versions/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Client-Specific APIs -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Client-Specific APIs</h3></td>
    <td><code>CS-01</code></td><td>Client Data Needs</td><td>What each needs, in fields, bytes and round trips</td></tr>
    <tr><td><code>CS-02</code></td><td>Server-Side Token Storage</td><td>How the browser holds a cookie and the BFF holds the rest</td></tr>
    <tr><td><code>CS-03</code></td><td>Old App Versions</td><td>Why a phone client from 2023 decides what the BFF must still answer</td></tr>
    <!-- Trade-offs -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Trade-offs</h3></td>
    <td><code>TO-04</code></td><td>Duplicated Business Rules</td><td>How the refund limit came to exist three times</td></tr>
    <tr><td><code>TO-05</code></td><td>Shared Library vs Shared Service</td><td>Where the common part goes when it appears</td></tr>
    <tr><td><code>TO-06</code></td><td>Operational Ownership</td><td>Whose alarm rings when the screen is empty</td></tr>
    <tr><td><code>TO-07</code></td><td>BFF vs GraphQL vs Shared API</td><td>A choice by number of clients and teams</td></tr>
    <tr><td><code>TO-08</code></td><td>Failures</td><td>A BFF open to everybody, a partner who built on it</td></tr>
    <!-- Reference -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-09</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Field**: 9 of 60 that the phone shows
- [L1] **Screen**: One request shaped like what the user sees
- [L2] **Session**: A token that never reaches the browser
- [L3] **BFF**: A small server released with its client
- [L4] **Core services**: Rules that must exist only once
- [L5] **Teams**: One owner per screen, or none

## Reference clients
An iOS app, a web dashboard and a public API, all in front of the same order service

## Running example
The order screen changes on the phone, and nobody has to ask the order team
