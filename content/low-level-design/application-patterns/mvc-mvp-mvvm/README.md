<!-- HP-05.68 | plan | M -->
# MVC, MVP & MVVM
`HP-05.68` [Low-Level Design](../../README.md) › Design Patterns › Application Patterns

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

All these patterns answer one question, how a screen and its data stay in step. The page goes from a pixel redrawn after a click to apps with 2,000 screens and state that only flows one way.

**Needs**: [Observer](../../behavioral-patterns/observer/README.md), [Separation of Concerns](../../coupling-cohesion/separation-of-concerns/README.md). **Leads to**: [Event Loop](../../execution-models/event-loop/README.md), [Mediator](../../behavioral-patterns/mediator/README.md), [State](../../behavioral-patterns/state/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- View-Model Consistency -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>View-Model Consistency</h3></td>
    <td><code>VM-01</code></td><td>Duplicated UI State</td><td>How a checkbox and a model come to disagree</td></tr>
    <tr><td><code>VM-02</code></td><td>UI Testability</td><td>The line that all these patterns move</td></tr>
    <!-- Pattern Variants -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Pattern Variants</h3></td>
    <td><code>PV-03</code></td><td>Smalltalk MVC</td><td>One controller per widget, because widgets had no input of their own</td></tr>
    <tr><td><code>PV-04</code></td><td>Web MVC</td><td>Why MVC in Rails has no observers</td></tr>
    <tr><td><code>PV-05</code></td><td>Massive View Controller</td><td>How Apple's version collected 5,000 lines per screen</td></tr>
    <tr><td><code>PV-06</code></td><td>Passive View (MVP)</td><td>What an interface for the screen makes testable</td></tr>
    <tr><td><code>PV-07</code></td><td>Data Binding (MVVM)</td><td>How MVVM moved the glue into the framework</td></tr>
    <!-- Unidirectional Data Flow -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Unidirectional Data Flow</h3></td>
    <td><code>UD-08</code></td><td>Flux</td><td>What a wrong unread counter taught Facebook about two-way updates</td></tr>
    <tr><td><code>UD-09</code></td><td>Declarative UI</td><td>Redrawing by comparison instead of by command</td></tr>
    <tr><td><code>UD-10</code></td><td>Elm, Redux, Compose & SwiftUI</td><td>One loop in four languages</td></tr>
    <tr><td><code>UD-11</code></td><td>Local UI State</td><td>Scroll position, focus and half-typed text</td></tr>
    <!-- Lifecycle & Sync -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Lifecycle & Sync</h3></td>
    <td><code>LS-12</code></td><td>Configuration Changes</td><td>Which state survives when the phone rotates</td></tr>
    <tr><td><code>LS-13</code></td><td>Optimistic Updates</td><td>Optimistic change, server answer and rollback</td></tr>
    <tr><td><code>LS-14</code></td><td>Unnecessary Re-Renders</td><td>How to find and stop needless updates</td></tr>
    <!-- Large Apps -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Large Apps</h3></td>
    <td><code>LA-15</code></td><td>App Modularization</td><td>Navigation, shared state and modules</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-16</code></td><td>MVC, MVP & One-Way Flow Lab</td><td>The to-do list as MVC, MVP and one-way flow</td></tr>
    <tr><td><code>RF-17</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-18</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Event**: A tap with coordinates and a time
- [L1] **Widget**: A box that shows a value and may hold one
- [L2] **Screen**: State, logic and drawing in one place or three
- [L3] **Store**: One source of truth that screens subscribe to
- [L4] **App**: 2,000 screens by 80 teams

## Reference screen
A to-do list with 200 items, a filter, a counter and an offline mode

## Running example
The user ticks item 17 while a sync from the server is arriving
