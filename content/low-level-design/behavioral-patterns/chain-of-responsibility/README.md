<!-- HP-05.60 | plan | S -->
# Chain of Responsibility
`HP-05.60` [Low-Level Design](../../README.md) › Design Patterns › Behavioral Patterns

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Each handler may answer, change or pass on, and the caller doesn't know who will. The page goes from a next pointer to packet filters that test 10,000 rules for every packet.

**Needs**: [Interfaces](../../building-blocks/interfaces/README.md). **Leads to**: [Decorator](../../structural-patterns/decorator/README.md), [Design a Logging Framework](../../easy-problems/design-a-logging-framework/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Handler Contract -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Handler Contract</h3></td>
    <td><code>HC-01</code></td><td>Handle, Transform & Forward</td><td>Three contracts that share one picture</td></tr>
    <tr><td><code>HC-02</code></td><td>Unhandled Requests</td><td>Why the end of the chain needs an explicit answer</td></tr>
    <tr><td><code>HC-03</code></td><td>Linked Handlers vs Handler Lists</td><td>Who may skip, stop or run twice</td></tr>
    <!-- Handler Order -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Handler Order</h3></td>
    <td><code>HO-04</code></td><td>Rule Shadowing</td><td>How an early "allow" hides every later "deny"</td></tr>
    <tr><td><code>HO-05</code></td><td>iptables Rule Matching</td><td>Why 10,000 rules per packet grew slow and what a hash set changed</td></tr>
    <tr><td><code>HO-06</code></td><td>Exception Propagation</td><td>How a throw walks up the frames looking for a handler</td></tr>
    <!-- Chains in Real Systems -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Chains in Real Systems</h3></td>
    <td><code>CR-07</code></td><td>Netfilter Hooks</td><td>A chain in the path of every Linux packet</td></tr>
    <tr><td><code>CR-08</code></td><td>Event Bubbling</td><td>How the DOM asks parent after parent</td></tr>
    <tr><td><code>CR-09</code></td><td>Missing next() Calls</td><td>The request that hangs in Express without an error</td></tr>
    <tr><td><code>CR-10</code></td><td>Approval Escalation</td><td>Timeouts and stand-ins in a chain of people</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-11</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-12</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Next pointer**: One link to the following handler
- [L1] **Handler**: Take it, change it or pass it
- [L2] **Chain**: Order that carries meaning
- [L3] **Kernel**: Hooks that every packet crosses
- [L4] **Organization**: Escalation when nobody answers

## Reference chain
Expense approval with a team lead up to 500, a director up to 5,000 and a CFO above

## Running example
A claim of 1,200 passes the lead, and the director is on holiday
