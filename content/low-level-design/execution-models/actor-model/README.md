<!-- HP-05.78 | plan | M -->
# Actor Model
`HP-05.78` [Low-Level Design](../../README.md) › Concurrency & Multithreading › Execution Models

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

An actor owns its state and handles one message at a time, so it needs no locks. The page goes from one message copied into a mailbox to telephone switches and chat servers with millions of actors.

**Needs**: [Race Conditions & Critical Sections](../../concurrency-basics/race-conditions-critical-sections/README.md). **Leads to**: [Channels (CSP)](../channels/README.md), [Mediator](../../behavioral-patterns/mediator/README.md), [Thread Confinement](../../concurrency-patterns/thread-confinement/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Message Handling -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Message Handling</h3></td>
    <td><code>MH-01</code></td><td>Message Copying</td><td>What sending costs in Erlang and why sharing is forbidden</td></tr>
    <tr><td><code>MH-02</code></td><td>Actor Capabilities</td><td>The three things an actor may do: send, create, and change for the next message</td></tr>
    <tr><td><code>MH-03</code></td><td>Message Ordering</td><td>Between two actors, and nothing beyond that</td></tr>
    <tr><td><code>MH-04</code></td><td>Selective Receive</td><td>How selective receive can become quadratic</td></tr>
    <!-- Fault Tolerance -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Fault Tolerance</h3></td>
    <td><code>FT-05</code></td><td>Let It Crash</td><td>Why a clean restart beats a defensive catch</td></tr>
    <tr><td><code>FT-06</code></td><td>Supervision Trees</td><td>One for one, all for one, and giving up</td></tr>
    <tr><td><code>FT-07</code></td><td>State Loss on Restart</td><td>State, and the message that caused it</td></tr>
    <!-- Actor Limits -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Actor Limits</h3></td>
    <td><code>AL-08</code></td><td>Unbounded Mailboxes</td><td>How a slow actor eats the memory of a machine</td></tr>
    <tr><td><code>AL-09</code></td><td>Hot Actors</td><td>One group of 100,000 members and one message at a time</td></tr>
    <tr><td><code>AL-10</code></td><td>Ask Pattern Deadlock</td><td>Deadlock in a model without locks</td></tr>
    <tr><td><code>AL-11</code></td><td>Multi-Actor Transactions</td><td>Why a transfer needs a protocol where a lock took two lines</td></tr>
    <!-- Distribution -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Distribution</h3></td>
    <td><code>DI-12</code></td><td>Location Transparency</td><td>The address hides the network, the failure doesn't</td></tr>
    <tr><td><code>DI-13</code></td><td>Virtual Actors (Orleans)</td><td>How Orleans finds or wakes an actor by its id</td></tr>
    <!-- Production Systems -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Production Systems</h3></td>
    <td><code>PS-14</code></td><td>WhatsApp on Erlang</td><td>What one server with two million connections held in 2012, and how</td></tr>
    <tr><td><code>PS-15</code></td><td>Akka, Swift Actors & Orleans</td><td>What each one kept from Hewitt and Erlang</td></tr>
    <tr><td><code>PS-16</code></td><td>Actors vs Objects vs Services</td><td>Which of the three you already have</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-17</code></td><td>Actor Lab</td><td>Mailbox, supervisor and crash in Python and Java</td></tr>
    <tr><td><code>RF-18</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-19</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Message**: A copy that nobody else can change
- [L1] **Mailbox**: A queue with many senders and one reader
- [L2] **Actor**: State, behavior and one message at a time
- [L3] **Supervisor**: An actor whose job is other actors' deaths
- [L4] **Node**: Millions of actors and one scheduler per core
- [L5] **Cluster**: An address that may be on another machine

## Reference system
A chat server on Erlang's virtual machine with 1 actor per user, 2 million users per machine

## Running example
Ana sends "hi" to a group of 200, while one member's actor has just crashed
