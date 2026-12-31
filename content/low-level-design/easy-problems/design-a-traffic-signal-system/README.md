<!-- HP-05.111 | plan | S -->
# Design a Traffic Signal System
`HP-05.111` [Low-Level Design](../../README.md) › LLD Practice Problems › Easy Problems

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Safety is an invariant between lights, and it has to hold when software fails. The page goes from one lamp to a green wave through 40 crossings.

**Needs**: [State Machine Diagrams](../../uml-diagrams/state-machine-diagrams/README.md). **Leads to**: [State](../../behavioral-patterns/state/README.md), [Design an Elevator System](../../medium-problems/design-an-elevator-system/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Signal Safety -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Signal Safety</h3></td>
    <td><code>SS-01</code></td><td>Conflict Matrix</td><td>8 movements, 28 pairs and which are forbidden</td></tr>
    <tr><td><code>SS-02</code></td><td>Yellow & All-Red Intervals</td><td>Seconds computed from speed and width</td></tr>
    <tr><td><code>SS-03</code></td><td>Conflict Monitor</td><td>Why the second computer that only watches shares no code with the controller</td></tr>
    <!-- Signal Controller -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Signal Controller</h3></td>
    <td><code>SC-04</code></td><td>Ring-and-Barrier Diagram</td><td>How North American controllers run two phases side by side</td></tr>
    <tr><td><code>SC-05</code></td><td>Actuated Phases</td><td>What a detector in the road may change</td></tr>
    <tr><td><code>SC-06</code></td><td>Pedestrian Clearance Time</td><td>Walking time that outranks the fire engine</td></tr>
    <tr><td><code>SC-07</code></td><td>Flash Mode</td><td>The state for everything unknown</td></tr>
    <!-- Implementation -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Implementation</h3></td>
    <td><code>IM-08</code></td><td>Signal Controller in Java & Python</td><td>A clock that can be moved by hand, and the conflict table</td></tr>
    <tr><td><code>IM-09</code></td><td>Simulated-Time Tests</td><td>A simulated test that searches for two crossing greens</td></tr>
    <!-- Arterial Coordination -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Arterial Coordination</h3></td>
    <td><code>AC-10</code></td><td>Green Wave</td><td>Offsets for 40 crossings at 50 km/h</td></tr>
    <tr><td><code>AC-11</code></td><td>Clock Synchronization</td><td>What 3 s of difference does to the wave</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-12</code></td><td>Signal Timing Formulas</td><td>Yellow, clearance and offset with worked numbers</td></tr>
    <tr><td><code>RF-13</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Lamp**: On, off or broken
- [L1] **Signal**: Green, yellow, red for one movement
- [L2] **Conflict table**: Which movements may never be green together
- [L3] **Controller**: Phases, timers and detectors
- [L4] **City**: Offsets that make a green wave

## Reference crossing
4 approaches, 8 vehicle movements, 4 pedestrian crossings, a cycle of 90 s

## Running example
A fire engine arrives from the north while pedestrians are still crossing the east side
