<!-- HP-05.128 | plan | M -->
# Design a Meeting Scheduler
`HP-05.128` [Low-Level Design](../../README.md) › LLD Practice Problems › Medium Problems

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A calendar entry looks like two timestamps until it repeats and the clocks change. The page goes from the overlap of two intervals to a company with 100,000 calendars.

**Needs**: [Merge Intervals](../../../data-structures-algorithms/coding-patterns/merge-intervals/README.md), [Dates, Time Zones & Unix Time](../../../languages-compilers/data-representation/dates-time-zones-unix-time/README.md). **Leads to**: [Design a Hotel Management System](../design-a-hotel-management-system/README.md), [Design a Task Management System](../../easy-problems/design-a-task-management-system/README.md), [Design a Course Registration System](../../hard-problems/design-a-course-registration-system/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Recurring Events -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Recurring Events</h3></td>
    <td><code>RE-01</code></td><td>Recurrence Rules (RRULE)</td><td>A rule, not 500 rows</td></tr>
    <tr><td><code>RE-02</code></td><td>Local Time vs UTC</td><td>What summer time does to New York and not to Pune</td></tr>
    <tr><td><code>RE-03</code></td><td>Series Exceptions & Splits</td><td>Exceptions and split series</td></tr>
    <tr><td><code>RE-04</code></td><td>Nonexistent Local Times</td><td>A meeting at 02:30 on the wrong Sunday</td></tr>
    <!-- Availability Search -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Availability Search</h3></td>
    <td><code>AS-05</code></td><td>Interval Overlap Test</td><td>One comparison that covers all cases</td></tr>
    <tr><td><code>AS-06</code></td><td>Free-Busy Merging</td><td>Merging busy blocks, computed for one week</td></tr>
    <tr><td><code>AS-07</code></td><td>Suboptimal Slot Ranking</td><td>Ranking bad options for Tokyo and New York</td></tr>
    <!-- Room Booking -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Room Booking</h3></td>
    <td><code>RB-08</code></td><td>Double Booking</td><td>Check and insert as one step</td></tr>
    <tr><td><code>RB-09</code></td><td>Exclusion Constraints</td><td>How PostgreSQL does it without a lock in the code</td></tr>
    <tr><td><code>RB-10</code></td><td>No-Show Release</td><td>Releasing rooms after ten minutes</td></tr>
    <!-- Attendees -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Attendees</h3></td>
    <td><code>AT-11</code></td><td>Attendee Responses</td><td>What an answer means after a change of time</td></tr>
    <tr><td><code>AT-12</code></td><td>Free-Busy Privacy</td><td>How much of a calendar others may see</td></tr>
    <tr><td><code>AT-13</code></td><td>Reminder Timers</td><td>Millions of timers at the full hour</td></tr>
    <!-- Implementation -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Implementation</h3></td>
    <td><code>IM-14</code></td><td>Scheduler in Java & Python</td><td>Series, exceptions and a search for free time</td></tr>
    <tr><td><code>IM-15</code></td><td>Daylight Saving Tests</td><td>Both Sundays, three zones</td></tr>
    <!-- Scaling -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Scaling</h3></td>
    <td><code>SC-16</code></td><td>Recurrence Expansion</td><td>Storing a year of series for 100,000 calendars, or computing them</td></tr>
    <tr><td><code>SC-17</code></td><td>iCalendar Interoperability</td><td>What iCalendar messages carry, and what goes wrong</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-18</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-19</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Interval**: A start, an end, and whether the end counts
- [L1] **Event**: People, a room and an answer from each
- [L2] **Series**: One rule and its exceptions
- [L3] **Calendar**: A person's week as busy blocks
- [L4] **Company**: 100,000 calendars and 3,000 rooms

## Reference meeting
Weekly review, 8 people in Lisbon, New York, Pune and Tokyo, 1 room of 12, 60 minutes

## Running example
Create the series in January, move one meeting, and pass the change to summer time in March
