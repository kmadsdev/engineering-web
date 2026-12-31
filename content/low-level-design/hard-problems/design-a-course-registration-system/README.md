<!-- HP-05.136 | plan | M -->
# Design a Course Registration System
`HP-05.136` [Low-Level Design](../../README.md) › LLD Practice Problems › Hard Problems

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Registration opens at nine, and a year of load arrives in 60 seconds. The page goes from one seat counter to rules about prerequisites that form a graph.

**Needs**: [Race Conditions & Critical Sections](../../concurrency-basics/race-conditions-critical-sections/README.md), [Specification](../../application-patterns/specification/README.md). **Leads to**: [Design a Ticket Booking System (Movies, Concerts)](../design-a-ticket-booking-system/README.md), [Topological Sort](../../../data-structures-algorithms/graph-algorithms/topological-sort/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Seat Allocation -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Seat Allocation</h3></td>
    <td><code>SA-01</code></td><td>Capacity Check</td><td>Taking the last seat with one conditional update</td></tr>
    <tr><td><code>SA-02</code></td><td>Waiting List Promotion</td><td>Who moves up when a seat opens, and in which transaction</td></tr>
    <tr><td><code>SA-03</code></td><td>Atomic Swap</td><td>Dropping A for B without losing both</td></tr>
    <tr><td><code>SA-04</code></td><td>Reserved Seats</td><td>Ten seats for final-year students until Friday</td></tr>
    <!-- Eligibility Rules -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Eligibility Rules</h3></td>
    <td><code>ER-05</code></td><td>Prerequisite Graph</td><td>Courses that need courses, with alternatives and no circles</td></tr>
    <tr><td><code>ER-06</code></td><td>Time Conflicts</td><td>Comparing weekly intervals for 5 courses</td></tr>
    <tr><td><code>ER-07</code></td><td>Credit Limits</td><td>A rule over all sections that two requests can break</td></tr>
    <tr><td><code>ER-08</code></td><td>Permission Overrides</td><td>A professor's yes, recorded</td></tr>
    <!-- Domain Model -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Domain Model</h3></td>
    <td><code>DM-09</code></td><td>Course, Section, Term</td><td>Three things with one name in most conversations</td></tr>
    <tr><td><code>DM-10</code></td><td>Enrollment States</td><td>Registered, waiting, dropped, withdrawn, and what the date decides</td></tr>
    <!-- Opening Minute -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Opening Minute</h3></td>
    <td><code>OM-11</code></td><td>Load Estimate</td><td>20,000 students, 5 courses and 60 s, computed</td></tr>
    <tr><td><code>OM-12</code></td><td>Hot Sections</td><td>Why 140 clicks on one row are the real problem</td></tr>
    <tr><td><code>OM-13</code></td><td>Admission Queue</td><td>Letting people in at the rate the database can take</td></tr>
    <tr><td><code>OM-14</code></td><td>Lottery Allocation</td><td>Preferences and a draw instead of a race</td></tr>
    <!-- Implementation -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Implementation</h3></td>
    <td><code>IM-15</code></td><td>Course Registration Implementation</td><td>Rules, seats and waiting list in Java and SQL</td></tr>
    <tr><td><code>IM-16</code></td><td>Last-Seat Test</td><td>140 threads, 1 seat, 139 clear answers</td></tr>
    <!-- Extensions -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Extensions</h3></td>
    <td><code>EX-17</code></td><td>Timetable Construction</td><td>Rooms, teachers and hours as a search problem</td></tr>
    <tr><td><code>EX-18</code></td><td>Canceled Sections</td><td>Moving 30 students who now have a hole</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-19</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-20</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Seat counter**: One number that must not pass 30
- [L1] **Section**: A course with a time, a room and a teacher
- [L2] **Enrollment**: A student in a section, or in its queue
- [L3] **Schedule**: Five sections that must not overlap
- [L4] **Campus**: Everyone at the same second

## Reference university
20,000 students, 4,000 sections, 5 courses each, registration opens at 09:00:00

## Running example
Section CS101-A has 1 seat left, 140 students click, and one of them has a clash on Tuesday
