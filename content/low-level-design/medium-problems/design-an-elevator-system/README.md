<!-- HP-05.120 | plan | L -->
# Design an Elevator System
`HP-05.120` [Low-Level Design](../../README.md) › LLD Practice Problems › Medium Problems

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

An elevator bank is a scheduler that people judge with a stopwatch. The page goes from one bit per floor and direction to towers where you type your floor before you enter.

**Needs**: [State Machine Diagrams](../../uml-diagrams/state-machine-diagrams/README.md), [Strategy](../../behavioral-patterns/strategy/README.md). **Leads to**: [Design a Traffic Signal System](../../easy-problems/design-a-traffic-signal-system/README.md), [CPU Scheduling](../../../operating-systems-virtualization/processes-scheduling/cpu-scheduling/README.md), [Design a Ride-Sharing Service (Uber)](../../hard-problems/design-a-ride-sharing-service/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Traffic Analysis -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Traffic Analysis</h3></td>
    <td><code>TA-01</code></td><td>Travel Time</td><td>Time for a trip, floor by floor</td></tr>
    <tr><td><code>TA-02</code></td><td>Waiting Time Target</td><td>What waiting time people accept, and how it's counted</td></tr>
    <tr><td><code>TA-03</code></td><td>Round Trip Time</td><td>How many cars a morning with 1,000 people needs</td></tr>
    <!-- Single-Car Control -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Single-Car Control</h3></td>
    <td><code>SC-04</code></td><td>SCAN & LOOK Algorithms</td><td>The sweep that every elevator does, step by step</td></tr>
    <tr><td><code>SC-05</code></td><td>Nearest-Call Starvation</td><td>How floor 20 waits for ever</td></tr>
    <tr><td><code>SC-06</code></td><td>Hall Calls vs Car Calls</td><td>Two kinds of requests with different duties</td></tr>
    <tr><td><code>SC-07</code></td><td>Mid-Travel Calls</td><td>Events during a movement</td></tr>
    <tr><td><code>SC-08</code></td><td>Door State Machine</td><td>Opening, open, closing, blocked, and the obstacle sensor</td></tr>
    <!-- Group Dispatch -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Group Dispatch</h3></td>
    <td><code>GD-09</code></td><td>Car Assignment Cost</td><td>Costs of four cars, computed for one call</td></tr>
    <tr><td><code>GD-10</code></td><td>Call Reassignment</td><td>When a call may move to another car</td></tr>
    <tr><td><code>GD-11</code></td><td>Car Bunching</td><td>Bunching, and how to spread them</td></tr>
    <tr><td><code>GD-12</code></td><td>Up-Peak Traffic</td><td>Cars that return empty on purpose</td></tr>
    <tr><td><code>GD-13</code></td><td>Destination Dispatch</td><td>Grouping people by destination, and what it gains</td></tr>
    <!-- Safety -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Safety</h3></td>
    <td><code>SA-14</code></td><td>Door Interlock</td><td>An interlock that isn't software</td></tr>
    <tr><td><code>SA-15</code></td><td>Fire, Overload & Power Modes</td><td>Modes that overrule every call</td></tr>
    <!-- Object Model -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Object Model</h3></td>
    <td><code>OM-16</code></td><td>Car, Request, Dispatcher & Door</td><td>Four types and one owner per car</td></tr>
    <tr><td><code>OM-17</code></td><td>Pluggable Dispatch Policies</td><td>Four dispatchers behind one function</td></tr>
    <tr><td><code>OM-18</code></td><td>Event Simulation vs Threads</td><td>Why a thread per car makes it worse</td></tr>
    <!-- Implementation -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Implementation</h3></td>
    <td><code>IM-19</code></td><td>Elevator Simulation in Java & Python</td><td>A simulation with a clock you control</td></tr>
    <tr><td><code>IM-20</code></td><td>Dispatch Policy Benchmark</td><td>Mean and worst waiting time, with real output</td></tr>
    <tr><td><code>IM-21</code></td><td>Safety Invariant Tests</td><td>Everyone arrives, nobody travels the wrong way, no door opens between floors</td></tr>
    <!-- Extensions -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Extensions</h3></td>
    <td><code>EX-22</code></td><td>Express Zones & Sky Lobbies</td><td>80 floors with the same shafts</td></tr>
    <tr><td><code>EX-23</code></td><td>Car Failure</td><td>Its calls and its passengers</td></tr>
    <tr><td><code>EX-24</code></td><td>Access Control & Priority Service</td><td>Rules that change who may go where</td></tr>
    <tr><td><code>EX-25</code></td><td>Energy Saving</td><td>Fewer cars at night</td></tr>
    <!-- Fleet Operation -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Fleet Operation</h3></td>
    <td><code>FO-26</code></td><td>Remote Monitoring</td><td>What a controller sends home and what stays on site</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-27</code></td><td>Handling Capacity Formulas</td><td>Travel, round trip and handling capacity with worked numbers</td></tr>
    <tr><td><code>RF-28</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-29</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Bit**: A call at one floor in one direction
- [L1] **Door**: A sensor, a lock and a timer
- [L2] **Car**: A position, a direction and a list of stops
- [L3] **Dispatcher**: Four cars and one decision per call
- [L4] **Building**: Up in the morning, both ways at noon
- [L5] **Fleet**: 5,000 buildings and a technician on the way

## Reference building
20 floors, 4 cars for 13 people, 2.5 m/s, 3.5 m per floor, 10 s per stop, 1,000 people

## Running example
At 8:55, 12 people wait in the lobby while someone on floor 14 presses down
