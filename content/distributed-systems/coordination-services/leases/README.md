<!-- AD-08.39 | deep | M -->
# Leases
`AD-08.39` [Distributed Systems](../../README.md) › Coordination › Coordination Services · about 64 minutes

A lease is a right that ends by itself. If its owner vanishes, nobody has to fetch it back. That is how clusters choose who may answer alone, how servers know that a machine is gone, and how your phone gets its address in a café. The hard part is that two sides count the same ten seconds with two different clocks. After this page you can work out which part of a lease is safe to use, choose its length and its renewal, and build one that survives lost messages, bad clocks and a restart.

**Needs**: [Monotonic vs Wall Clocks](../../time-order/monotonic-vs-wall-clocks/README.md), [Clock Skew & NTP](../../time-order/clock-skew-ntp/README.md). **Leads to**: [Distributed Locks & Fencing Tokens](../distributed-locks-fencing-tokens/README.md), [Leader Election](../leader-election/README.md), [Linearizability](../../consistency-models/linearizability/README.md), [Cache Invalidation](../../../system-design/cache-operations/cache-invalidation/README.md), [Soft State](../../base/soft-state/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <tr><td colspan="4" align="left"><b>Level 1: The idea</b> · You've never heard of it · about 10 minutes</td></tr>
    <!-- The Idea -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>The Idea</h3>
    <h8>A scene</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">The Key in the Van</a></td><td>Why a right that ends by itself is better than a key</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Twelve Dancers and a Drum Solo</a></td><td>How two honest people count the same hour differently</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">From When You Asked</a></td><td>The two habits that make the hour safe</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">A Knock and a Lost Notebook</a></td><td>What Xenia does when she can't reach the band, or has forgotten it</td></tr>
    <tr><td nowrap><code>ID-05</code></td><td><a href="#id-05">From the Room to the Computer</a></td><td>The same promise between computers that can't see each other</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 13 minutes</td></tr>
    <!-- Lease Management -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Lease Management</h3>
    <h8>A right with an end</h8></td>
    <td nowrap><code>LM-06</code></td><td><a href="#lm-06">Grant, Renewal & Expiry</a></td><td>The three states of a holder, and who may do what in each</td></tr>
    <tr><td nowrap><code>LM-07</code></td><td><a href="#lm-07">Renewal Interval</a></td><td>How many lost messages each interval survives</td></tr>
    <tr><td nowrap><code>LM-08</code></td><td><a href="#lm-08">Lease Duration</a></td><td>Messages saved against time blocked by a dead holder</td></tr>
    <tr><td nowrap><code>LM-09</code></td><td><a href="#lm-09">Release & Revocation</a></td><td>How a lease ends early, from either side</td></tr>
    <tr><td nowrap><code>LM-10</code></td><td><a href="#lm-10">Leases in the Wild</a></td><td>Which lease to take, and the same three numbers in systems you know</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 28 minutes</td></tr>
    <!-- Lease Timing -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Lease Timing</h3>
    <h8>Two clocks, one promise</h8></td>
    <td nowrap><code>LT-11</code></td><td><a href="#lt-11">Asymmetric Expiry</a></td><td>Why the holder counts from the question, instant by instant</td></tr>
    <tr><td nowrap><code>LT-12</code></td><td><a href="#lt-12">Safe Lease Interval</a></td><td>How much the holder has to give away, and the clock that breaks the usual bound</td></tr>
    <tr><td nowrap><code>LT-13</code></td><td><a href="#lt-13">Durations vs Timestamps</a></td><td>What an end time in a message breaks, and which clock to read</td></tr>
    <tr><td nowrap><code>LT-14</code></td><td><a href="#lt-14">Restart Wait</a></td><td>Why a giver that forgot its leases must stay silent after a restart</td></tr>
    <tr><td nowrap><code>LT-15</code></td><td><a href="#lt-15">Holder Pauses</a></td><td>What the holder can't notice, and who has to notice it instead</td></tr>
    <!-- Leases in Systems -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Leases in Systems</h3>
    <h8>Records, leaders, sessions, crowds</h8></td>
    <td nowrap><code>SY-16</code></td><td><a href="#sy-16">Lease Records in etcd & Kubernetes</a></td><td>The real bytes and fields, and whose clock each number belongs to</td></tr>
    <tr><td nowrap><code>SY-17</code></td><td><a href="#sy-17">Leader Read Leases</a></td><td>How a group gives a lease, what it saves for each read, and what a failover pays</td></tr>
    <tr><td nowrap><code>SY-18</code></td><td><a href="#sy-18">Chubby Sessions</a></td><td>One lease per client, and 45 s of not knowing</td></tr>
    <tr><td nowrap><code>SY-19</code></td><td><a href="#sy-19">Synchronized Renewals</a></td><td>Why a crowd that starts together stays together for hours</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>What happened to others</h8></td>
    <td nowrap><code>RC-20</code></td><td><a href="#rc-20">DynamoDB, September 2015</a></td><td>Servers that lost their right to serve faster than they could renew it</td></tr>
    <tr><td nowrap><code>RC-21</code></td><td><a href="#rc-21">EC2's Lost Leases, October 2025</a></td><td>Three hours of backlog after the cause was gone</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 10 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>A lease in five steps</h8></td>
    <td nowrap><code>BY-22</code></td><td><a href="#by-22">One Clock, Then Two</a></td><td>The smallest giver, and a holder that counts on its own clock</td></tr>
    <tr><td nowrap><code>BY-23</code></td><td><a href="#by-23">Renewal With Lost Messages</a></td><td>A holder that asks again and never believes too much</td></tr>
    <tr><td nowrap><code>BY-24</code></td><td><a href="#by-24">A Lost Notebook and a Nap</a></td><td>A giver that forgets, and a holder that falls asleep</td></tr>
    <tr><td nowrap><code>BY-25</code></td><td><a href="#by-25">Break It</a></td><td>Send an end instead of a length</td></tr>
    <tr><td nowrap><code>BY-26</code></td><td><a href="#by-26">Exercises</a></td><td>From a pocket calculator to a late release</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 3 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Look it up</h8></td>
    <td nowrap><code>RF-27</code></td><td><a href="#rf-27">What People Get Wrong</a></td><td>Sentences that sound right, and what's true</td></tr>
    <tr><td nowrap><code>RF-28</code></td><td><a href="#rf-28">Formulas & Glossary</a></td><td>The sums of this page and its words</td></tr>
    <tr><td nowrap><code>RF-29</code></td><td><a href="#rf-29">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
One room, two clocks and a drummer. No computer needed.

<a id="id-01"></a>
## `ID-01` The Key in the Van
<!-- The Idea | A scene | Why a right that ends by itself is better than a key -->
A house has one rehearsal room in the cellar, and many groups want it. Xenia, the caretaker, sits on the ground floor. She used to hand out the key. Whoever had the key had the room, and brought the key back afterwards.

That went well until a band drove home with the key in the pocket and the van broke down on a country road. Nobody reached them. In front of the locked door stood the next group. Was the band still in there? Had they gone? Xenia couldn't know, and she couldn't do anything about it either.

![A small rehearsal room with a gray curtain, a drum kit with cymbals on a dark carpet and a ventilation pipe under the ceiling. Nobody is in it](./figures/rehearsal-room.jpg)
*Figure 1: One room, and only one group fits in. Photo: Joadl, [CC BY-SA 3.0 at](https://creativecommons.org/licenses/by-sa/3.0/at/deed.en), [source](https://commons.wikimedia.org/wiki/File:Proberaum_Vienna_Rehearsal_Studios_2013_01.jpg). Scaled down and cropped.*

Since then there is no key. Whoever wants the room asks, and Xenia says: "One hour, from now." She writes it into her notebook, and that's all. When the hour is over by her watch, the room belongs to whoever asks next. If the band went home after ten minutes, or sits in a broken van, it makes no difference. The room is blocked for an hour at the most, and nobody has to be found.

**A right that ends by itself needs nobody to bring it back.**

<a id="id-02"></a>
## `ID-02` Twelve Dancers and a Drum Solo
<!-- The Idea |  | How two honest people count the same hour differently -->
Fiona's band has the room from seven o'clock. Silvio plays the drums. Fiona keeps an eye on the time, on the clock that hangs on the wall down there. She doesn't know that it runs slow: in an hour it falls five minutes behind.

![Three pictures. At 7:00 Xenia gives Silvio one hour, and both clocks show 7:00. At 8:00 on Xenia's watch she gives the room to Odile, while the wall clock shows 7:55. At the same moment Fiona says: five more minutes](./figures/two-in-the-room.svg)
*Figure 2: Both count one hour, and both are honest. For five minutes the room has two owners.*

At eight by her watch Xenia sends Odile down, who teaches a dance class. Odile opens the door, twelve dancers behind her, and Silvio is in the middle of his solo. On the wall it's five to eight.

Who made a mistake? Nobody lied and nobody forgot anything. Xenia's hour and Fiona's hour had different lengths, because they were measured with different clocks. And neither can see the other's clock from where they are.

<a id="id-03"></a>
## `ID-03` From When You Asked
<!-- The Idea |  | The two habits that make the hour safe -->
The next week a good clock hangs there for once. Again there's trouble, and now for another reason. At 7:00 Silvio runs up and asks. Xenia is on the telephone. At 7:02 she says yes and writes "band, until 8:02". Then Silvio stays for a chat and comes down at 7:12. "We have it for an hour," he says. So Fiona counts from 7:12, plans to stop at 8:12, and the dancers stand in the room at 8:02, ten minutes too early for her.

Silvio could have told her when Xenia said yes. But he didn't look, and usually nobody does. What does Fiona know for certain? Only this: Xenia can't have said yes before she was asked. So Fiona takes on two habits.

1. **Count from the moment you asked**, not from the moment the answer came.
2. **Stop a little early**, by as much as the clocks may differ. For the slow clock on the wall that's five minutes in the hour.

Now both troubles on one evening. The good clock is gone again, the old slow one hangs there, Silvio chats as always, and this time Fiona has both habits.

![Four pictures. At 7:00 Fiona notes the time and sends Silvio. At 7:02 Xenia writes: band, until 8:02. Silvio is back when the wall clock shows 7:11, and Fiona notes: out by 7:55. When the wall shows 7:55, Xenia's watch shows 8:00, and the band leaves](./figures/from-when-you-asked.svg)
*Figure 3: A third evening, with the slow clock, the chat and both habits. The band is out two minutes before the dancers may come in.*

Fiona gives away a few minutes that would have been hers. In return she never has to know what Xenia's watch shows.

And if the band needs longer? Then Silvio goes up again in good time and asks for a new hour. Each yes begins a new hour, and again Fiona counts from the moment he left. She wants three tries to fit into her 55 minutes, so she sends him every eighteen minutes: at 7:18, 7:36 and 7:54. The stairs take him less than half a minute, and this time without a chat, for a yes only helps if it's there before 7:55. If one of the tries gets a yes, the band plays on. If all three fail, they pack up at five to eight, for the old promise is all they have.

![Four pictures. At 7:11 on the wall clock Silvio is back with the yes, and the band will be out by 7:55. At 7:18 the door at the top of the stairs is stuck. At 7:36 and 7:54 it's still stuck. At 7:55 on the wall clock the band is out, and at 8:02 Xenia gives the room to Odile](./figures/stuck-door.svg)
*Figure 4: The band can't reach Xenia, and Xenia can't reach the band. It still goes well, because each of them only needs a clock. (They leave through the yard.)*

<a id="id-04"></a>
## `ID-04` A Knock and a Lost Notebook
<!-- The Idea |  | What Xenia does when she can't reach the band, or has forgotten it -->
One evening a pipe drips, and Xenia needs the room at half past seven. She goes down and knocks. If the band hears her, they can leave early, and all is well. But there are drums in there. Nobody hears anything. She can't tell a band that doesn't hear from a band that has long gone, so she does the only safe thing: she gives out no new hour, and waits until the old one is over.

On another day she loses the notebook. Is somebody in the room? Until when? She can't look it up. But she knows one thing: she has never given anybody more than an hour. So she gives the room to nobody for one full hour. After that every old promise is over, whatever stood in the notebook.

![Three pictures. At 7:30 Xenia knocks, but her notebook says: band, until 8:02. On another day the notebook is gone at 7:30. At 8:30 she gives the room to Odile, until 9:30](./figures/knock-and-notebook.svg)
*Figure 5: If she can't ask and can't know, waiting is always right, and the wait has an end.*

Fiona errs a little too early, Xenia a little too late. **Both are careful in the same direction, and that's the whole trick.**

One thing the two habits don't cure. If Silvio plays with his eyes closed and Fiona dreams along, nobody looks at the clock, and the best rule about the clock doesn't help.

<a id="id-05"></a>
## `ID-05` From the Room to the Computer
<!-- The Idea |  | The same promise between computers that can't see each other -->
Three computers. One of them, S1, may answer the question "how much money is in account 7?" It has the number in its own memory and asks nobody, so it's fast. A second one, S2, stands by in case S1 breaks. Both must never answer at the same time: S2 could take a payment, and S1 would go on telling the old balance.

So a third computer gives out the right to answer, for ten seconds at a time. That's Xenia, and here she's called the **giver**. S1 is the band, and S2 is Odile. Silvio on the stairs is the network, the cables between the computers: his chat is a slow answer, and the stuck door a lost message. The clock on the wall is S1's clock, the watch is the giver's, and the notebook is the giver's memory.

![S1 asks the giver: may I, for 10 s? The giver answers: yes, 10 s. S2 asks: may I? The answer is: not yet](./figures/room-to-computer.svg)
*Figure 6: The hour has become ten seconds. If S1 burns down, S2 may take over at the latest after ten seconds, without anybody checking.*

| Word | In the house | In plain words |
|---|---|---|
| **Lease** | "one hour, from now" | a right that ends by itself |
| **Holder** | Fiona's band | who has the right at the moment |
| **Giver** | Xenia | who gives it out, and never to two at once |
| **Length** | one hour | how long it lasts, counted by the giver from its yes |
| **Renewal** | Silvio asks again after eighteen minutes | asking for a new full length before the old one is over |
| **Safe part** | 55 minutes from 7:00 | the part that the holder really uses, counted from the question |
| **Drift** | the wall clock loses five minutes an hour | how much faster or slower a clock runs than it should |
| **Release** | the band says that it's leaving | giving the right back before it ends |

**Where the picture stops being true.** Two groups notice it at once when they stand in the same room. Two computers don't. Both go on answering, and nobody sees it until the numbers don't match. A computer's clock is also far better than the one on Fiona's wall. Usually it gains or loses less than a second in an hour, not five minutes. And in important systems the giver isn't one computer that can break, but a group that decides together.

**Where you've met it.** Your phone got its address in the café's network for a limited time. When you leave without a word, the address is free again later. A parking ticket is only half a lease: the right ends by itself, but the car doesn't move. Somebody has to notice. That happens to computers too.

**In one breath**: a lease is a right that ends by itself, so nobody has to fetch it back from somebody who has vanished. Because no two clocks run exactly alike, the holder counts from the moment it asked and stops a little early, and the giver waits the full time. Whoever needs it longer asks again in good time.

How long should it last, how often do you ask, and what does it cost if thousands do it at once?

# Level 2: How it works
The house grows: ten thousand rooms, and one caretaker for all of them.

This level needs a few more words. A **server** is a computer that answers questions of others. A **request** is such a question, sent over the **network**. The **round trip** is the time from sending a request until its answer is there. A millisecond (**ms**) is a thousandth of a second. **ppm** means "parts per million": a clock that's 200 ppm slow loses 200 millionths of a second in each second, or 0.72 seconds in an hour. To **crash** means that a program stops suddenly, without a goodbye. To **restart** it is to start it again, with an empty memory.

Some names come up again and again. **etcd** is a small, very careful database that keeps a few important facts for a whole group of servers, such as who's in charge. **Kubernetes** is a system that spreads programs over many machines and starts them again elsewhere when a machine fails. **Spanner** and **Chubby** are Google's own database and lock service. **DHCP** is the rule by which a device gets its address when it joins a network. All of them hand out leases.

![S1 remembers when it sent the request, the safe part and until when it may act, all on its own clock. The giver remembers the holder, the length and the end on its own clock. Only the wish and the length travel between them](./figures/two-memories.svg)
*Figure 7: Two notebooks, two clocks, two ends. S1's clock shows 5,000 and the giver's shows 31, and that doesn't matter.*

One request on its way:

1. S1 looks at its own clock (5,000.0 s) and notes the reading.
2. S1 sends: "S1 wants the lease `account-7`, for 10 s."
3. The giver looks whether somebody else has it. If not, it writes down S1 and the end on **its** own clock: 31.0 + 10 = 41.0 s.
4. The giver answers: "yes, 10 s". It doesn't send its end, because S1 couldn't do anything with "41.0".
5. S1 adds the safe part to the reading from step 1: 5,000.0 + 9.996 = 5,009.996 s. Until then it may act.
6. Before each act, S1 looks at its clock. After about 3 s it asks again, and everything starts from step 1.

## Reference lease
| Parameter | Value | Origin |
|---|---|---|
| Length | 10 s. One hour in the house, so a minute there is a sixth of a second | set, 10 s is also Spanner's default [[1]](#r1) |
| Renewal | every 3 s. That's 18 minutes in the house, so that a third try still fits in | set |
| Round trip | 0.6 ms, 0.3 ms one way | set |
| Drift | each clock runs at most 200 ppm too fast or too slow | set, the bound that Spanner assumes [[1]](#r1) |
| Safe part | 9.996 s, counted from the question ([Safe Lease Interval](#lt-12)) | calc |
| Holders | S1 for account 7, and 10,000 like it at one giver | set |
| What the giver can do | 5,000 questions per second, and a holder waits 1 s for an answer | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude.

<a id="lm-06"></a>
## `LM-06` Grant, Renewal & Expiry
<!-- Lease Management | A right with an end | The three states of a holder, and who may do what in each -->
Fiona always knows one of three things: the room is ours, it's ours but I should ask again, or it's no longer ours. A program has the same states, and the most dangerous mistake is to have only two.

```mermaid
stateDiagram-v2
    state "Holds, renews every 3 s" as Holds
    [*] --> Without
    Without --> Holds: yes, 10 s<br/>read the data again
    Holds --> Unsure: a renewal had no answer
    Unsure --> Holds: a later try got a yes
    Unsure --> Without: the safe part is over
    Holds --> Without: released
```
*Figure 8: Between "holds" and "without" lies "unsure". There S1 goes on working and keeps asking.*

| | S1 | The giver |
|---|---|---|
| Holds | acts, renews every 3 s | says no to everybody else |
| Unsure | still acts, and keeps asking. It starts nothing that lasts longer than the time that's left | knows nothing of it |
| Safe part over | stops, without being told | still says no: for a few milliseconds if the renewals never arrived, for up to 9 s more if they did and only the answers got lost |
| Length over | has long stopped | may give it to S2 |
| Released | stops first, then sends the release | may give it to S2 at once |

- **No answer isn't a no.** A lost answer looks exactly like a lost question. The giver may have extended the lease, and S1 doesn't know. So S1 keeps the old end, which is always safe.
- **A renewal gives a new full length**, it doesn't add one. Three renewals in a row don't make 40 s.
- **A lease that ran out is gone.** The next yes is a new lease, even if S1 gets it again. In between S2 may have had it and taken a payment. So S1 throws away what it remembers of account 7 and reads it again from storage before it answers. A giver that numbers its leases makes the difference visible: a renewal keeps the number, a new lease gets a new one.
- **Expiry is no event.** Nothing rings at the giver. It's enough that it compares the end with its clock when S2 asks. Systems that attach data to a lease, such as etcd, do look regularly and delete that data [[6]](#r6).

![Two parking meters on one post at the side of a street](./figures/parking-meter.jpg)
*Figure 9: Half a lease. The paid time ends by itself, and the car stays where it is. A program that has slept past its end does the same ([Holder Pauses](#lt-15)). Photo: Kurt Kaiser, [CC0](https://creativecommons.org/publicdomain/zero/1.0/), [source](https://commons.wikimedia.org/wiki/File:Parking_meter_3.jpg). Scaled down.*

<a id="lm-07"></a>
## `LM-07` Renewal Interval
<!-- Lease Management |  | How many lost messages each interval survives -->
Silvio goes up after eighteen minutes and not after fifty, so that one stuck door doesn't cost the band the room. The question is how many tries fit into the safe part.

```text
$ python3 renewals.py
every   tries   outage survived   the same, retrying every 0.5 s   questions/s   leases lost a day at 1 %
  1 s       9             8 s                           8.5 s        10,000                    0
  3 s       3             6 s                           6.5 s         3,333                  285
  4 s       2             4 s                           5.5 s         2,500               21,386
  5 s       1             0 s                           4.5 s         2,000            1,728,000
```

- **The rule**: tries that fit = how often the interval goes into 9.996 s. An outage may begin just before a try, and one later try must still get through. So (tries − 1) × interval is always survived. With 3 s: (3 − 1) × 3 s = 6 s (**calc**). This holds for one try per interval.
- **5 s is a trap.** "Half of the lease" sounds generous. But the second try would start at 10.000 s, 4 ms too late, so there's only one. A single lost message costs the lease.
- **Try again soon after a failure**, and the trap is gone. That's the fourth column: with a new try every 0.5 s, about 9.996 s minus the interval is survived, even with 5 s. etcd's client in Go does this: it asks after a third of the time, and then every 500 ms until an answer comes [[15]](#r15). When several questions are open, count from the oldest one, because you don't know which of them was answered.
- **The last column** assumes one try per interval, and that 1 % of the tries fail, each independently of the others. A lease is lost when three tries fail right after one that got through: 0.99 × 0.01 × 0.01 × 0.01, or 0.99 in a million. 10,000 holders begin 288 million tries a day, so it happens 285 times a day. In a large system "one in a million" is an ordinary Tuesday, and losing a lease has to be a normal event for the program.
- **Real failures come in groups.** If a cable is out for 7 s, every try within these 7 s fails. For this look at the outage columns, not at the last.

A third of the length, or a little less, is the usual choice, with quick tries after a failure. If you make only one try per interval, its time limit has to be shorter than the interval.

<a id="lm-08"></a>
## `LM-08` Lease Duration
<!-- Lease Management |  | Messages saved against time blocked by a dead holder -->
A long hour means that Silvio rarely climbs the stairs. It also means that an empty room stays closed for longer. Every lease has this exchange, and nobody can have both.

![A falling line. With 1 s leases 10,000 holders send 33,333 questions per second, with 10 s 3,333, with 60 s 556](./figures/length.svg)
*Figure 10: Ten times the length saves nine tenths of the messages, and makes everybody wait up to ten times as long behind a dead holder. Computed by duration.py.*

```text
$ python3 duration.py
lease   questions/s   blocked on average   at most   reads that still ask
  1 s       33,333            0.85 s           1 s            53.6 %
  3 s       11,111            2.55 s           3 s            27.8 %
 10 s        3,333            8.50 s          10 s            10.4 %
 30 s        1,111           25.50 s          30 s             3.7 %
 60 s          556           51.00 s          60 s             1.9 %
```

**One row by hand.** Length 10 s, renewal every 3 s: 10,000 / 3 = 3,333 questions per second. A holder dies at a random moment between two renewals, so 0 to 3 s of its lease are used up, 1.5 s on average. The next one waits 10 − 1.5 = 8.5 s on average and 10 s at most (**calc**).

The last column is another use. A client that keeps a copy of a file asks again only when its lease is over. In 1989 Gray and Cheriton measured 0.864 reads per second for each client. The first read asks, and all others within 10 s are free: 1 / (1 + 0.864 × 10) = 10.4 %. The paper reports the same 10 % [[2]](#r2). From 10 to 60 s you save only 8.5 more points, and a writer waits up to six times as long.

- **Start from the wait.** How long may nobody be in charge of account 7? That's the longest lease you can afford.
- **Then look at the giver.** 1 s leases would need 33,333 questions per second, and ours can do 5,000. With 10 s it's at 67 %.
- **If both don't fit**, don't renew each lease alone. Let each machine hold one lease for everything it has. Such a lease for a whole program is called a session ([Chubby Sessions](#sy-18)).

<a id="lm-09"></a>
## `LM-09` Release & Revocation
<!-- Lease Management |  | How a lease ends early, from either side -->
The band can leave early, or Xenia can knock. The first is easy. The second only works if somebody hears it.

| Who ends it | How | What the next one waits |
|---|---|---|
| **S1 releases** it, for example before a planned restart | it stops acting, waits until its running work is done, then tells the giver | about one round trip |
| **The giver revokes** it, and S1 answers | "please stop" goes out, S1 stops and confirms | about one round trip, plus S1's running work |
| **The giver revokes** it, and nobody answers | nothing more can be done | the rest of the lease, up to 10 s |

- **Stop first, then release.** In the other order S2 begins while S1 is still writing. Kubernetes has ready-made code for leases with a switch that releases the lease when the program ends. The comment next to it warns of exactly that: all guarded work must be finished first, or two may act at the same time [[4]](#r4).
- **A release carries the number of its lease.** Otherwise a release that was stuck on the way ends a lease that was given out later. Exercise 4 shows it.
- **While the giver waits, it gives out nothing new.** Otherwise a stream of readers keeps a writer waiting forever. The paper of 1989 has this rule in a footnote [[2]](#r2).
- **Where the holder acts on its own, revocation never replaces the end.** S1 answers from its memory, so without its confirmation only the time that's left is safe.
- **Where the giver sees every act, it can cut a lease short.** Microsoft's storage for files in its cloud (Azure Blob) can take a lease away from a holder without asking it, after 0 to 60 s, called "breaking" the lease [[20]](#r20). That's safe there, because the storage gives the leases itself and refuses a write that doesn't carry the number of the valid one.

<a id="lm-10"></a>
## `LM-10` Leases in the Wild
<!-- Lease Management |  | Which lease to take, and the same three numbers in systems you know -->
A lease is right when the owner may vanish and somebody else has to go on. Look for three numbers in every system: the length, the time of the renewal, and what happens at the end.

| | Length | Renewed | At the end |
|---|---|---|---|
| Address in a network (DHCP), here for 24 h | 24 h, chosen by the operator | after 50 % = 12 h with the same server, after 87.5 % = 21 h with any [[12]](#r12) | the address may go to another device |
| Machine in Kubernetes 1.37 | the object says 40 s, the controller waits 50 s | every 10 s [[9]](#r9) | the machine counts as lost, its programs are moved 5 minutes later [[8]](#r8)[[10]](#r10) |
| Leading copy of a Kubernetes component | 15 s | every 2 s, gives up after 10 s without success [[4]](#r4) | another copy leads |
| etcd, a small database for such things | chosen by the client, whole seconds | by its Go client after a third | every key that hangs on the lease is deleted |
| File in Azure Blob Storage | 15 to 60 s, or without an end [[20]](#r20) | by the client | others may write again |

The 50 s of Kubernetes were 40 s until version 1.31, and many guides still print the old value [[11]](#r11).

With etcd it takes three commands. The answers are from its documentation, which uses 60 s [[21]](#r21):

```text
$ etcdctl lease grant 60
lease 32695410dcc0ca06 granted with TTL(60s)
$ etcdctl put --lease=32695410dcc0ca06 foo bar
OK
$ etcdctl lease revoke 32695410dcc0ca06
lease 32695410dcc0ca06 revoked
```

After the last one the key `foo` is gone too. **TTL**, time to live, is another word for the length. etcd stretches lengths that are too short: they last at least one and a half times as long as its servers wait before they choose a new leader, rounded up to whole seconds [[23]](#r23). So read the length in the answer, and count with that one and not with the one you asked for.

| You want | Take |
|---|---|
| somebody else goes on if the owner dies | a lease |
| data disappears if nobody cares for it any more | a lease, or a simple time limit on the data |
| two programs never write at the same time, whatever happens | a lease **and** a number that goes up with every new lease. The storage refuses a write with an old number. It's called a [fencing token](../distributed-locks-fencing-tokens/README.md) |
| only to know whether somebody is alive | [heartbeats](../failure-detectors-heartbeats/README.md), small messages that say "I'm still here". They give no right |
| a right that no machine but only a person may end | a lock without an end, and somebody on call |

How can S1 be sure that it always stops before S2 begins, although neither knows what the other's clock shows?

# Level 3: Under the hood
Two clocks that nobody can compare, and what real systems do about it.

| For this level | Value | Origin |
|---|---|---|
| etcd | 3.7.0, source code at that tag | [[6]](#r6)[[15]](#r15) |
| Kubernetes | 1.37, source code at the tag v1.37.0 | [[4]](#r4)[[17]](#r17) |
| Five voters | S1 to S5 of [Raft](../../consensus/raft/README.md), a majority is 3 | set |
| Lost messages | sent again after 200 ms, then 400 ms, 800 ms and so on | set |
| Measurements | one Apple M1 Max, macOS, Python 3 | |

<a id="lt-11"></a>
## `LT-11` Asymmetric Expiry
<!-- Lease Timing | Two clocks, one promise | Why the holder counts from the question, instant by instant -->
Fiona counts from the moment Silvio left, because Xenia can't have said yes before that. The two sides never agree on when the lease began, and they don't need to. It's enough that the holder's count begins before the giver's, and ends before it.

Here are the worst clocks that our bound allows: S1's runs 200 ppm too slow, the giver's 200 ppm too fast. The network breaks right after the first answer.

![Slow motion in eight steps. S1 asks at 0.0 ms, the giver starts counting at 0.3 ms, S1 serves from 0.6 ms. Three renewals get lost. At 9,998.0 ms S1 stops, and at 9,998.3 ms the giver's 10 s are over and S2 may serve](./figures/slow-motion.svg)
*Figure 11: S1 stops 0.3 ms before S2 may begin. Nobody told it to. Times from timeline.py.*

```text
$ python3 timeline.py
  real ms   S1 counts   giver counts   what happens
      0.0         0.0                  S1 notes its clock and asks
      0.3         0.3            0.0   the giver says yes and starts its clock
      0.6         0.6            0.3   S1 has the answer, serves from memory
   3000.6      3000.0         3000.9   S1 asks again, lost (1 of 3)
   6001.2      6000.0         6002.1   S1 asks again, lost (2 of 3)
   9001.8      9000.0         9003.3   S1 asks again, lost (3 of 3)
   9998.0      9996.0         9999.7   S1 stops by itself
   9998.3      9996.3        10000.0   the giver's 10 s are over, S2 may have it
nobody has the lease for 0.3 ms
...
```

Read the two counts in the middle side by side. At 9,998.0 real milliseconds S1's clock has counted 9,996.0 and the giver's 9,999.7. The gap at the end is 0.3 ms, and that's no accident: it's exactly the way of the question to the giver. The margin has eaten up all of the drift, and what's left is the head start.

**The classic mistake** is to count from the answer. Take perfect clocks, and let the answer need 0.6 s because it got lost twice on the way and was sent again:

![Three pairs of bars. Counted from the answer S1 goes on for 599.7 ms after S2 is allowed. Counted from the question it stops 0.3 ms before, with a margin 4.3 ms before](./figures/three-ways.svg)
*Figure 12: Counted from the answer, S1 goes on for 599.7 ms after S2 may begin. That's Fiona when she counted from the moment Silvio came back. Computed by step2.py.*

How often does it happen? Only if S1 is cut off right after such an answer, for otherwise the next renewal repairs it. Suppose a program leaves half a second as a margin and counts from the answer all the same:

![Two rising lines on unequal steps. Without a margin the share of cuts with two holders is about the share of lost messages. With a margin of 0.5 s it's 0.01 % at 1 % loss and 6.3 % at 30 % loss](./figures/overlap.svg)
*Figure 13: With 1 % loss the margin hides the mistake: one cut in ten thousand shows it, and hardly a test finds that. Computed by overlap.py.*

```text
$ python3 overlap.py
lost   rule                             two holders for over 10 ms   formula       longest
  1%   from the answer                              0.9926%          0.9999%        0.6 s
  1%   from the answer, 0.5 s margin                0.0094%          0.0099%        0.1 s
  1%   from the question, 4 ms margin               0.0000%          0.0000%        0.0 s
 10%   from the answer                              9.8932%          9.9000%        0.6 s
 10%   from the answer, 0.5 s margin                0.8919%          0.9000%        0.1 s
 10%   from the question, 4 ms margin               0.0000%          0.0000%        0.0 s
 30%   from the answer                             27.2807%         27.3000%        0.6 s
 30%   from the answer, 0.5 s margin                6.2803%          6.3000%        0.1 s
 30%   from the question, 4 ms margin               0.0000%          0.0000%        0.0 s
```

It takes two losses in a row to delay an answer by 200 + 400 = 600 ms and to beat a margin of 0.5 s. A third one would make it 1,400 ms, and S1 no longer waits for that. At 1 % loss that's 0.01 × 0.01 × 0.99, about one in ten thousand (**calc**). But a holder is rarely cut off on a quiet day. It's cut off when the network is going bad. With 30 % loss it's 0.3 × 0.3 × 0.7 = 6.3 %. **The mistake and the moment at which it does harm have the same cause.** Counted from the question it's zero at any loss.

**etcd's own client counts from the answer.** In the Go client, the function that receives a renewal sets `ka.deadline = time.Now().Add(...)` with the whole TTL, at the moment the answer is read, and another loop compares it with the clock once a second [[15]](#r15). It tells you that the lease is lost by closing a channel, and that can come too late: by the way of the last answer plus up to a second. By then the server may have given the lease up and somebody else may have the key. For tidying up that's fine. If your program must stop in time, note the clock yourself before you send, for example with single renewals (`KeepAliveOnce`), and count from there.

<a id="lt-12"></a>
## `LT-12` Safe Lease Interval
<!-- Lease Timing |  | How much the holder has to give away, and the clock that breaks the usual bound -->
Fiona's five minutes were an estimate. For computers the margin can be derived. Let L be the length and ρ the bound on the drift.

1. The giver's clock runs too fast, at 1 + ρ. Its L seconds are over after L / (1 + ρ) real seconds.
2. The holder's clock runs too slow, at 1 − ρ. If it counts d seconds, d / (1 − ρ) real seconds go by.
3. The holder started first. So it's safe if d / (1 − ρ) ≤ L / (1 + ρ).

```text
d = L × (1 − ρ) / (1 + ρ)      about L × (1 − 2ρ)
10 s × 0.9998 / 1.0002 = 9.996 s
```

```text
$ python3 timeline.py
...
bound         ratio of the clocks   safe part of 10 s   margin
    50 ppm             1.0001            9999.0 ms     1.0 ms
   200 ppm             1.0004            9996.0 ms     4.0 ms
   500 ppm             1.0010            9990.0 ms    10.0 ms
       1 %             1.0202            9802.0 ms   198.0 ms
83,333 ppm             1.1818            8461.5 ms  1538.5 ms
S1's clock slowed by 83,333 ppm, margin only 4 ms: two holders for 904 ms
```

The clocks needn't run evenly. Only the sum over the ten seconds counts. And it's the **speed** that matters: a clock that shows the wrong day and runs at the right speed does no harm at all.

![An opened electronic part. A green board with tiny chips stands on pins over a metal base, and between them lies a small golden crystal case](./figures/oven-crystal.jpg)
*Figure 14: The speed of a clock is the speed of a crystal, and that depends on its temperature. This one is an OCXO, a crystal that's kept warm in a small oven of its own. Photo: Mister rf, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:RAKON_STP2734B_LF_OCXO_10MHZ_internal_view.jpg). Scaled down.*

**The crystal isn't the problem. The time service is.** When a Linux server's date is wrong, the program that corrects it may let the clock run faster or slower for a while. That changes the speed of `CLOCK_MONOTONIC` as well. `ntpd` stays at 500 ppm, more than our 200. `chronyd` may go up to 83,333 ppm by default, one twelfth [[24]](#r24). A twelfth of an hour is five minutes. So Fiona's slow clock exists: it's a server whose date was ahead, and whose `chronyd` is holding the clock back at full speed until the true time has caught up. How both programs decide is in [Clock Skew & NTP](../../time-order/clock-skew-ntp/README.md).

- With a margin of 4 ms and such a clock at S1, two hold the lease for 904 ms (**calc**: 9.996 / (11/12) = 10.905 s).
- With a slowed clock on one side only, S1 may use 11/12 of the length, 9.17 s. With one slowed and one hurried, 8.46 s, the last row above.
- **What to do**: limit it (`maxslewrate 500` in `chrony.conf`), then count with 500 ppm plus the crystal's own error. The price is that a large error of the date takes longer to correct. Or count with `CLOCK_MONOTONIC_RAW`, which no time service touches [[5]](#r5). It has the bare crystal's error, and it stands still while the machine is suspended.

**What products take.** TiKV lets a leader use 9 s where its followers wait for 10 [[3]](#r3). That covers a ratio of 10 / 9 = 1.11 between two clocks. The helper of Kubernetes for choosing a leader states it as a ratio too, `LeaseDuration` to `RenewDeadline`, which is 15 / 10 = 1.5 with its usual values. Its comment says that it isn't tolerant to an arbitrary difference in speed, and that it doesn't guarantee a single leader [[4]](#r4). The real ratio is a little smaller. The comment doesn't say so, it follows from the loop in the function `renew`: after a success it rests for 2 s and only then tries for up to 10 s. So the old leader gives up about 12 s after its last success, and 15 / 12 = 1.25 (**calc**, our reading of the code).

**The act has to fit in too.** Looking at the clock and then sending something that arrives 5 s later isn't covered by any margin.

<a id="lt-13"></a>
## `LT-13` Durations vs Timestamps
<!-- Lease Timing |  | What an end time in a message breaks, and which clock to read -->
Xenia says "one hour, from now" and not "until eight". "Valid for 10 s" needs two clocks that run equally fast. "Valid until 12:00:10" needs two clocks that show the same time, and that's much harder. If S1's date is 2 minutes behind, it trusts the end for 2 minutes too long. [Break It](#by-25) shows it.

The standard for network addresses says so since 1997: client and server may not have synchronized clocks, so all times in DHCP messages are relative. It even knows about drift, and allows the server to tell the client a shorter lease than it writes into its own books [[12]](#r12). That's the safe part again, only that here the giver takes it off.

| Linux clock | Jumps when somebody sets the date | Speed is changed by the time service | Counts while the machine is suspended | For a lease |
|---|---|---|---|---|
| `CLOCK_REALTIME` | yes | yes | yes | never |
| `CLOCK_MONOTONIC` | no | yes | no | only if the machine is never suspended |
| `CLOCK_MONOTONIC_RAW` | no | no | no | the same, and with the crystal's own error |
| `CLOCK_BOOTTIME` | no | yes | yes | the right one if the machine can be suspended |

The columns are from the manual [[5]](#r5). Many languages read `CLOCK_MONOTONIC` without asking you, Go and Java among them, so a lease in such a program doesn't notice that its machine was suspended. Which one yours reads, and what happens when a host pauses a virtual machine, is in [Monotonic vs Wall Clocks](../../time-order/monotonic-vs-wall-clocks/README.md).

**Times can work** if their error is bounded and waited out. Google's Spanner does it with clocks that say how wrong they may be [[1]](#r1). The bound then becomes a part of the lease.

<a id="lt-14"></a>
## `LT-14` Restart Wait
<!-- Lease Timing |  | Why a giver that forgot its leases must stay silent after a restart -->
Xenia without her notebook waits for an hour. A giver that crashes loses its memory, but the holders still trust their leases. If it comes back after 2 s and gives the lease to S2, there are two holders for up to 8 s.

| Way | Cost |
|---|---|
| Remember only the longest length ever given, and give out nothing for that long after the restart | 2 s + 10 s = 12 s without new leases (**calc**) |
| Write each lease to disk before the yes | one flush for each lease and renewal, and still the wait for those that are open |
| Keep the leases in a group of servers | the next leader knows them |

The first way is in the paper of 1989, which found the second hardly worth it unless leases are much longer than a restart [[2]](#r2). The network file system NFS has made it a rule: after a restart the server has a **grace period**, in which old clients take back their locks, and it shouldn't end before the length of a lease has gone by [[19]](#r19).

etcd takes the third way, and its details teach something. Only the leader counts down. When another server becomes leader, it starts every lease again, with its full length plus one election timeout [[6]](#r6)[[23]](#r23). That errs on the safe side: a dead holder keeps its lease longer, never shorter. A group that changes its leader every few seconds would never let a lease end. For long leases etcd has a cure, the feature `LeaseCheckpoint`. In 3.7.0 it's still alpha, which means experimental, and off by default [[25]](#r25). Switched on, the leader tells the others every 5 minutes how much time is left, and the next one goes on from there.

<a id="lt-15"></a>
## `LT-15` Holder Pauses
<!-- Lease Timing |  | What the holder can't notice, and who has to notice it instead -->
Silvio plays with closed eyes. The program looks at its clock, reads "2 s left", and is stopped: by its language's memory cleaning, or because the host moves the virtual machine. After 15 s it goes on with the next line and answers. In its own view no time has gone by.

- **A second look at the clock helps a little.** It makes the dangerous gap smaller, from the whole work to the last two instructions, and never closes it.
- **For reads** the damage is an old answer, and it ends with this answer.
- **For writes** the one who's written to has to notice it. The giver hands out a number with each lease that only goes up, and the storage refuses a number that's lower than one it has seen. That is a [fencing token](../distributed-locks-fencing-tokens/README.md). It needs no clock at all.

How long such pauses get, and where they come from, is in [Process Pauses](../../failure-models/process-pauses/README.md).

<a id="sy-16"></a>
## `SY-16` Lease Records in etcd & Kubernetes
<!-- Leases in Systems | Records, leaders, sessions, crowds | The real bytes and fields, and whose clock each number belongs to -->
Xenia's notebook has two columns. Real ones aren't much longer.

**On the wire.** This is all that a program sends to etcd for a lease of 10 s:

```text
$ python3 wire.py
LeaseGrantRequest       7 bytes  00 00 00 00 02 08 0a
LeaseKeepAliveRequest  15 bytes  00 00 00 00 0a 08 86 94 83 e6 8d 82 d5 b4 32
```

| Bytes of the first | Meaning |
|---|---|
| `00` | the frame isn't compressed |
| `00 00 00 02` | 2 bytes follow |
| `08` | field 1, a whole number. In etcd's definition that's `TTL` [[16]](#r16) |
| `0a` | 10 |

One byte says "ten seconds", and no byte says from when. The field `ID` is left out, so the server picks a number. The renewal is longer than the request, because it carries that number (`32695410dcc0ca06`, seven bits to a byte, the low ones first) and nothing else: no length, no time. The answer holds the ID and the new TTL again. HTTP/2 puts its own 9 bytes and some headers in front of each message or stream.

**In Kubernetes** a lease is an object that everybody can read. The first example is from its documentation, with a few lines left out [[18]](#r18):

```yaml
apiVersion: coordination.k8s.io/v1
kind: Lease
metadata:
  name: apiserver-07a5ea9b9b072c4a5f3d1c3702
  namespace: kube-system
  resourceVersion: "334899"
spec:
  holderIdentity: apiserver-07a5ea9b9b072c4a5f3d1c3702_0c8914f7-0f35-440e-8676-7844977d3a05
  leaseDurationSeconds: 3600
  renewTime: "2023-07-04T21:58:48.065888Z"
```

| Field | Written by | What others do with it |
|---|---|---|
| `holderIdentity` | the holder | "is it me?" |
| `leaseDurationSeconds` | the holder | how long to wait, counted on their own clock |
| `renewTime` | the holder's wall clock | they only look **whether it has changed** |
| `resourceVersion` | the store, with every write | a write with an old number is refused, so two can't take the lease at once |

`renewTime` looks like the end time that [Durations vs Timestamps](#lt-13) warns of. It isn't used like one. A candidate remembers when it **saw** the record change, on its own clock, and counts the length from there [[4]](#r4). The same with machines: the controller notes its own time whenever a newer `renewTime` arrives, and compares only that with the 50 s [[22]](#r22). It sees the change later than it happened, so it waits too long, never too short. There's no giver that says no. The store only makes sure that one write wins, and everybody else plays Xenia for themselves.

<a id="sy-17"></a>
## `SY-17` Leader Read Leases
<!-- Leases in Systems |  | How a group gives a lease, what it saves for each read, and what a failover pays -->
One caretaker can break a leg. So S1's right to answer comes from a group of five voters, and each promises: "for 10 s I give nobody else my vote." S1 itself is one of them. Two more make a majority.

![Five rows. S1, S3 and S4 have bars of 10 s in which they give nobody else their vote, S4's begins 0.6 s later. S5 didn't answer. S2 wants to lead and needs three votes. A line at 9,996.0 ms marks where S1 stops, and an enlarged part shows that its own promise ends 4 ms later](./figures/majority.svg)
*Figure 15: The message reached S4 only at the third try, after 0.6 s, so its promise ends later. S2 and S5 are two votes. S2 needs a third, and the first of the other three promises ends after S1 has stopped.*

- **Each yes counts from the moment S1 sent the message that it answers.** S1 may go on as long as a majority, itself included, still has a promise that lasts. The simple way is to count whole rounds: S1 notes one time, sends to all, and the lease is renewed when a majority has said yes.
- **S1 promises too.** Its own vote is the first that's free again, right at the end of 10 s on its clock. So it has to stop before.
- **The promise has to survive a restart.** Suppose S3 crashes after 1 s, is back a second later and has forgotten it. Then S2, S5 and S3 are three votes, and S1 still answers for almost 8 more seconds. Raft writes to disk for whom it voted, not until when it promised to vote for nobody. Such a voter stays silent for 10 s after a restart, as Xenia does without her notebook.

- **A new leader doesn't answer at once.** It first has to get an entry of its own term confirmed and to apply everything up to it. Until then it may not know all that the old one had confirmed, lease or not. [Raft](../../consensus/raft/README.md#op-25) shows this step.

What a lease saves is one round trip for each read. Measured here with two programs on one machine, five runs each:

```text
$ python3 bench.py
asks first         59,562 to       69,838 reads/s   p50  14.71 us   p99  31.75 us
has a lease     7,101,516 to    7,327,792 reads/s   p50   0.21 us   p99   0.29 us
```

That's a round trip within one computer. Between two zones of a city it's 0.6 ms, and without a lease S1 adds it to every read. A client right next to S1 that reads one after another then gets at most 1 / 0.0006 = 1,667 reads per second. The lease takes away this trip, not the client's own: a client 0.6 ms away from S1 goes from at most 833 to at most 1,667 (**calc**). A leader that serves many clients can prove its right once for a whole batch of reads, so for them the lease saves waiting time more than messages.

| | Without a lease | With a lease of 10 s |
|---|---|---|
| A read at S1 | one round trip to a majority | a look at the clock |
| S1 crashes | S2 answers after the election, a fraction of a second here | nobody else can win until enough promises have ended: with a renewal every 3 s that's 8.5 s on average, 10 s at most. Then comes the election |
| Planned restart | hand over | release, hand over, no wait |

**Two designs.** In the figure the voters withhold their votes, so S2 can't even be elected. Raft's dissertation builds its lease on this [[26]](#r26), and etcd's Raft library ignores a candidate while it has heard from its leader within the election timeout [[27]](#r27). In the second design S2 is elected at once and then waits by itself until S1's lease must be over. YugabyteDB does it that way: each voter tells the candidate how much of the old lease is left, as a length and not as a time of day [[28]](#r28). The wait is the same. In neither can S2 shorten it by being sure that S1 is dead, because it can't be sure. A cut-off S1 looks exactly the same and is still answering. Raft's own lease avoids the long wait by making it shorter than the election timeout, 150 ms here, and pays with a renewal at each heartbeat. More about it is in [Raft](../../consensus/raft/README.md#op-25), and what a stale read breaks in [Linearizability](../../consistency-models/linearizability/README.md).

<a id="sy-18"></a>
## `SY-18` Chubby Sessions
<!-- Leases in Systems |  | One lease per client, and 45 s of not knowing -->
Silvio doesn't ask for the room, the chairs and the light one by one. Google's lock service Chubby gives each client one lease, the **session**, and everything the client holds hangs on it: locks, copies of files, open handles [[7]](#r7).

| State | What the client sees | What it does |
|---|---|---|
| Safe | the lease is valid, extended by 12 s by default | uses its locks and its copies |
| Jeopardy | its own count of the lease has ended | empties its copies and tells the application to pause |
| Safe again | a server, perhaps a new one, answers within a grace period of 45 s | goes on as if nothing had happened |
| Expired | no answer in 45 s | locks and handles are lost, the application starts over |

- **"Jeopardy" is "unsure", with a second deadline.** The safe part is over, so the client stops. But it doesn't throw everything away at once, because a new leader may still know its session.
- **Keeping leases alive was the main work.** 93 % of the requests in the paper's sample were renewals. Under heavy load the server raised the length from 12 to around 60 s, which makes a fifth of the messages.
- **One lease for each program instead of one for each thing** is the reason why this was possible at all. In Kafka it's the same: a member of a [consumer group](../../messaging-models/consumer-groups/README.md) has one session, whatever number of partitions it reads.

<a id="sy-19"></a>
## `SY-19` Synchronized Renewals
<!-- Leases in Systems |  | Why a crowd that starts together stays together for hours -->
The house opens after a power cut, and all bands ask in the same minute. Eighteen minutes later all of them come up the stairs again, in the same minute. And again. Nothing in the rules pulls them apart.

10,000 leases are granted within one second after a restart, each is renewed every 3 s. The average is 333 questions in 100 ms, and the giver can do 500:

![Two step lines over the 3 s between two renewals. Without fuzz about 1,000 questions arrive in each 100 ms of the first second, then none for 2 s. With 10 % fuzz about 350 arrive all the time. A line marks 500, what the server can do](./figures/herd.svg)
*Figure 16: Ten minutes after the restart. On average the giver is 67 % busy. In one second out of three twice as much arrives as it can do. Computed by herd.py.*

```text
$ python3 herd.py
after    perfect   +-20 ppm   +-200 ppm   fuzz 10 %
start       1,053     1,061     1,033       1,051
1 min       1,058     1,033     1,048         825
10 min      1,028     1,049     1,020         397
1 h         1,068     1,043       749           -
2 h         1,040     1,040       367           -
6 h         1,053     1,014       381           -
24 h        1,070       444       383           -
```

- **Even the clocks help only slowly.** They aren't equal, so the crowd does spread by itself. It's 1 s wide and has to fill 3 s, so the fastest and the slowest clock must drift 2 s apart. At ±200 ppm that takes 2 / 0.0004 = 5,000 s, or 1.4 hours, and with well-corrected clocks (±20 ppm) 14 hours (**calc**).
- **The cure is a little chance in each pause.** Each holder shortens each pause by a random part of up to 10 %. After ten minutes the crowd is gone. The price is 5 % more questions, because the pauses get 5 % shorter on average.
- **Chance only at the start** of a program doesn't help here, because the crowd was made by the giver's restart, not by the holders'.
- **It doesn't help in the first second.** 10,000 questions still come at once, and that's the next danger ([EC2's Lost Leases](#rc-21)).

Real systems do it. The standard for DHCP wants some random "fuzz" around the times of renewal, to avoid that clients synchronize [[12]](#r12). The program that renews a Kubernetes machine's lease every 10 s adds up to 4 % by chance to each pause [[17]](#r17). And etcd thinks of the other end: if a new leader finds many leases that would end in the same second, it postpones some, so that at most 750 end per second, three quarters of the 1,000 that it can clean up [[6]](#r6).

<a id="rc-20"></a>
## `RC-20` DynamoDB, September 2015
<!-- Real Cases | What happened to others | Servers that lost their right to serve faster than they could renew it -->
Thousands of servers may only work as long as they can confirm, again and again, which data is theirs. One night the answers came too slowly, and healthy servers switched themselves off. Amazon's own report never says "lease", but it describes one: storage servers "need to periodically confirm that they have the correct membership", and one that gets no answer in time takes itself out of service [[13]](#r13). DynamoDB is a database: it stores the data of Amazon's customers in tables, cut into parts and spread over many servers. The membership is the list of the parts that one server is responsible for. The **metadata service** gives it out. It's the giver here.

**What people saw.** On Sunday, September 20, 2015, from 2:19 in the morning, requests to the database DynamoDB in Amazon's Virginia region failed, at the worst about 55 % of them.

| Time (Pacific) | What happened inside |
|---|---|
| months before | a new kind of index adds table parts, so many servers' lists get much longer, and some answers come close to the time limit |
| 2:19 | a brief network disruption. A number of storage servers ask for their lists at the same moment |
| after that | answers take longer than allowed. The servers stop serving and ask again. Servers that had nothing to do with the disruption renew at their usual time, get no answer in time either, and stop too |
| 2:37 | the error rate settles at about 55 % |
| until 5:06 | several attempts to add capacity to the metadata service fail, because it's too busy even for that |
| 5:06 | Amazon pauses the requests to the metadata service. Now capacity can be added |
| 7:10 | error rates are low enough for most customers, 4 h 51 min after the start |

**The cause** was several things together: answers that had grown close to their time limit, a metadata service with too little capacity for such heavy answers, many servers asking at the same time, and servers that kept asking when they got no answer in time. Amazon adds that its monitoring of the size of the lists wasn't detailed enough. The disruption was brief. The repeated questions kept the overload alive.

**What was changed.** Done when the report was written: much more capacity for the metadata service. Under way: monitoring of the size of the lists, fewer requests with more time for each answer. Announced for the longer term: several metadata services, each for a part of the servers.

In the house: everybody who isn't sure stops playing and runs up the stairs, again and again, and the caretaker is so busy sending people away that nobody gets an hour.

**The lesson** has two halves. Size a giver for the moment at which everybody asks, not for the average. And decide beforehand what a holder does when it can't renew. If a wrong list only costs a detour, it may go on with the old one for a while. If it costs two writers, it must stop, and then this outage is the price.

<a id="rc-21"></a>
## `RC-21` EC2's Lost Leases, October 2025
<!-- Real Cases |  | Three hours of backlog after the cause was gone -->
A caretaker's telephone was dead for the evening, one lease after the other ran out, and when it worked again everybody needed a new one at the same moment. In October 2025 this happened to the system that manages Amazon's servers in Virginia [[14]](#r14). The whole outage, which began with DynamoDB's address, is told in [AWS DynamoDB Outage (2025)](../../../reliability-performance/outage-case-studies/aws-dynamodb-outage/README.md). Here is only the part about the leases.

EC2 rents out [virtual machines](../../../cloud/compute/virtual-machines/README.md). The physical servers below them are called droplets inside Amazon. A program called DropletWorkflow Manager keeps a lease for each droplet and checks its state every few minutes. A droplet without a lease gets no new virtual machines.

![A time line. From 11:48 PM to 2:25 AM DynamoDB is ill and leases run out slowly. From 2:25 to 5:28 AM only the leases are missing. At 4:14 AM work is limited and hosts are restarted](./figures/ec2.svg)
*Figure 17: The backlog lasted longer than its cause. Times from Amazon's report.*

**What people saw.** Starting new virtual machines had been failing since 11:48 in the evening. When DynamoDB was back at 2:25, it went on failing, now with "insufficient capacity". Machines that were already running went on.

**What happened inside.** The checks need DynamoDB, and from 11:48 in the evening they failed. Leases slowly timed out. When DynamoDB was back at 2:25, the manager began to renew the leases of all droplets that had lost theirs. There were so many that the work on a lease couldn't be completed before it timed out. Then more work was queued to try again. The report calls it "congestive collapse": busy all the time, and no progress.

**The cause that made it last**, as far as the report says: setting up a lease took longer than its time limit, and each failed try added another one to the queue. The report doesn't say what became of the work whose time was up. There was no prepared procedure for the case. Several attempts didn't help. At 4:14 engineers limited the incoming work and began to restart some of the manager's hosts, which emptied their queues. By 5:28 all droplets had a lease again, and new machines began to start, though many requests were still turned away by the limits. How long these leases are, and how many droplets there were, isn't in the report.

**What was changed.** Announced: a further test at scale that exercises this recovery. The report also announces a limit that follows the length of the queue, for EC2's data propagation systems.

**The same in a toy**, with our reference giver and not with Amazon's numbers: 10,000 holders need a lease in the same second, the giver does 5,000 a second in the order of arrival, and who waits for over 1 s asks again. The toy assumes that the old question stays in the line and is still worked on.

![Three lines over 60 seconds. Without a cure 5,000 holders have a lease for ten seconds and then none. If the giver looks at the age of each question, all 10,000 have one after 2 s. Cleared and limited at 30 s, all have one within 5 s](./figures/collapse.svg)
*Figure 18: Until second 30 the green line covers the blue one. Without help the giver works at full speed forever, and nobody has a lease. Computed by collapse.py.*

```text
$ python3 collapse.py
second   no cure   looks at the age   cleared at 30 s   cleared and limited
     0         0                  0                 0                     0
     1     5,000              5,000             5,000                 5,000
     2     5,000             10,000             5,000                 5,000
     5     5,000             10,000             5,000                 5,000
     9     5,000             10,000             5,000                 5,000
    12         0             10,000                 0                     0
    20         0             10,000                 0                     0
    30         0             10,000                 0                     0
    31         0             10,000                 0                 4,000
    32         0             10,000             5,000                 9,000
    35         0             10,000             5,000                10,000
    40         0             10,000             5,000                10,000
    60         0             10,000                 0                10,000
```

Follow the first column. In the first second 5,000 get their lease. The other 5,000 have given up, and asked again, but their old questions still stand in the line. The giver answers these for a whole second, for nobody. Meanwhile the new ones get too old. In second 3 even the lucky 5,000 have to renew, stand behind the same line, and lose what they had when their 10 s are over. That's the healthy servers of 2015.

| Cure | In the toy | When it doesn't help |
|---|---|---|
| **Look at the age** before working on a question, and throw away what nobody waits for any more | everybody has a lease after 2 s | if one single answer takes longer than the limit, as the long lists of 2015 nearly did |
| **Empty the queue** | half get their lease, and it collapses again | alone it's not enough here, because the crowd comes back at once |
| **Empty it and limit the line**: a full line sends people away for a random while | everybody within 5 s | if the giver can't even do the normal renewals |

The general forms are [Retry Storms](../../../reliability-performance/failure-modes/retry-storms/README.md) and [Metastable Failures](../../../reliability-performance/failure-modes/metastable-failures/README.md).

# Build your own
A giver and a holder in Python, with clocks that you can bend. No waiting: the program sets the time itself, so ten seconds take none. Everything stands in the folder [build](./build/).

<a id="by-22"></a>
## `BY-22` One Clock, Then Two
<!-- Build Your Own | A lease in five steps | The smallest giver, and a holder that counts on its own clock -->
**Step 1** is Xenia. She has a watch, a notebook with one line, and a rule.

```python
# step1.py: a right that ends by itself. Times are in seconds.
LONGEST = 60                                      # no lease is ever longer than this


class Giver:
    def __init__(self):
        self.holder, self.end = None, 0.0

    def ask(self, who, length, now):
        if not 0 < length <= LONGEST:
            raise ValueError("no such length")
        if self.holder not in (None, who) and now < self.end:
            return None                           # somebody else still has it
        self.holder, self.end = who, now + length
        return length                             # a length, never an end


if __name__ == "__main__":
    giver = Giver()
    for now, who in [(0, "S1"), (4, "S2"), (9.9, "S2"), (10, "S2")]:
        answer = giver.ask(who, 10, now)
        print(f"{now:5.1f} s  {who} asks: " + ("no" if answer is None else f"yes, {answer} s from now"))
```

```text
$ python3 step1.py
  0.0 s  S1 asks: yes, 10 s from now
  4.0 s  S2 asks: no
  9.9 s  S2 asks: no
 10.0 s  S2 asks: yes, 10 s from now
```

At 9.9 s the answer is still no, at 10 yes. S1 never said goodbye. And `ask` returns a length, not an end.

**Step 2** gives each side its own clock. `Clock.read` turns real time into what the clock shows, and `real` turns it back. `Holder.got` is the heart of this page: it gets two readings, and decides from which one it counts.

```python
# step2.py: two clocks. Run it with: scene, late or safe
import sys
from step1 import Giver


class Clock:
    """Shows `start` at real time 0 and runs `rate` times as fast as real time."""
    def __init__(self, rate=1.0, start=0.0):
        self.rate, self.start = rate, start

    def read(self, real):
        return self.start + real * self.rate

    def real(self, shown):                        # when will this clock show it?
        return (shown - self.start) / self.rate


class Holder:
    def __init__(self, name, clock, drift=0.0, count_from="question"):
        self.name, self.clock, self.count_from = name, clock, count_from
        self.share = (1 - drift) / (1 + drift)    # what two bad clocks leave of a length
        self.until = float("-inf")                # on my own clock

    def got(self, length, sent, received):        # both are readings of my own clock
        begin = sent if self.count_from == "question" else received
        self.until = max(self.until, begin + length * self.share)


def one_lease(length, there, back, holder, giver_clock):
    """Returns the real times at which the holder stops and the giver is free."""
    giver = Giver()
    answer = giver.ask(holder.name, length, giver_clock.read(there))
    holder.got(answer, holder.clock.read(0), holder.clock.read(there + back))
    return holder.clock.real(holder.until), giver_clock.real(giver.end)


def show(title, stops, free, unit):
    gap = free - stops
    print(f"{title:<34} holder stops {stops:9.4f}, giver free {free:9.4f}: "
          + (f"safe by {gap:.4f} {unit}" if gap >= 0 else f"TWO HOLDERS for {-gap:.4f} {unit}"))


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "safe"
    slow, fast = Clock(1 - 200e-6, 5000.0), Clock(1 + 200e-6, 31.0)
    if what == "scene":                           # minutes after 7:00
        # bad: (1 - 1/23) / (1 + 1/23) = 55/60, so the band uses 55 minutes of its hour
        wall, watch, bad = Clock(55 / 60), Clock(), 1 / 23
        show("slow wall clock, counts 60", *one_lease(60, 0, 0, Holder("band", wall), watch), "min")
        show("good clock, from the answer", *one_lease(60, 2, 10, Holder("band", Clock(), 0, "answer"), watch), "min")
        show("slow wall clock, from 7:00, 55", *one_lease(60, 2, 10, Holder("band", wall, bad), watch), "min")
    elif what == "late":                          # the answer needs 0.6 s
        show("from the answer, perfect clocks", *one_lease(10, .0003, .5997, Holder("S1", Clock(), 0, "answer"), Clock()), "s")
        show("from the question, perfect clocks", *one_lease(10, .0003, .5997, Holder("S1", Clock()), Clock()), "s")
    else:                                         # the worst clocks that 200 ppm allow
        show("from the question, no margin", *one_lease(10, .0003, .0003, Holder("S1", slow), fast), "s")
        show("from the question, with margin", *one_lease(10, .0003, .0003, Holder("S1", slow, 200e-6), fast), "s")
```

The evenings of Level 1, in minutes after seven:

```text
$ python3 step2.py scene
slow wall clock, counts 60         holder stops   65.4545, giver free   60.0000: TWO HOLDERS for 5.4545 min
good clock, from the answer        holder stops   72.0000, giver free   62.0000: TWO HOLDERS for 10.0000 min
slow wall clock, from 7:00, 55     holder stops   60.0000, giver free   62.0000: safe by 2.0000 min
```

The first line gives 5.4545 minutes, a bit more than the five on the wall clock: while the clock crawls through its missing five minutes, it falls behind further. The third line is the evening on which the band was out in time.

```text
$ python3 step2.py late
from the answer, perfect clocks    holder stops   10.6000, giver free   10.0003: TWO HOLDERS for 0.5997 s
from the question, perfect clocks  holder stops   10.0000, giver free   10.0003: safe by 0.0003 s
```

```text
$ python3 step2.py safe
from the question, no margin       holder stops   10.0020, giver free    9.9983: TWO HOLDERS for 0.0037 s
from the question, with margin     holder stops    9.9980, giver free    9.9983: safe by 0.0003 s
```

The last two pairs are the bars and the slow motion of Level 3. Without the margin two bad clocks alone make 3.7 ms with two holders, and with it the way there is left over, 0.3 ms.

<a id="by-23"></a>
## `BY-23` Renewal With Lost Messages
<!-- Build Your Own |  | A holder that asks again and never believes too much -->
**Step 3** asks every 3 s on S1's own clock. When a question gets lost, nothing is changed: the old end stays.

```python
# step3.py: the holder asks again before the end, and some messages get lost.
from step2 import Clock, Holder
from step1 import Giver

LENGTH, EVERY, WAY = 10, 3, 0.0003


def run(lost, crash_at=None, log=print):
    """lost(t): is a question sent at time t lost? Returns (S1 stops, S2 gets it)."""
    giver, s1 = Giver(), Holder("S1", Clock(1 - 200e-6), 200e-6)
    giver_clock = Clock(1 + 200e-6)
    t = 0.0
    while t < s1.clock.real(s1.until) or t == 0.0:
        if crash_at is not None and t > crash_at:
            break
        if lost(t):
            log(f"{t:7.4f} s  S1 asks, no answer. It may go on until {s1.clock.real(s1.until):.4f}")
        else:
            answer = giver.ask("S1", LENGTH, giver_clock.read(t + WAY))
            s1.got(answer, s1.clock.read(t), s1.clock.read(t + 2 * WAY))
            log(f"{t:7.4f} s  S1 asks, yes. It may go on until {s1.clock.real(s1.until):.4f}")
        t += EVERY / s1.clock.rate                # 3 s on its own clock
    stops = s1.clock.real(s1.until) if crash_at is None else crash_at
    log(f"{stops:7.4f} s  S1 " + ("stops by itself" if crash_at is None else "crashes"))
    free = giver_clock.real(giver.end)
    assert giver.ask("S2", LENGTH, giver_clock.read(free - 0.001)) is None
    assert giver.ask("S2", LENGTH, giver_clock.read(free + 1e-9)) == LENGTH
    log(f"{free:7.4f} s  the giver's clock says 10 s are over, S2 gets the lease")
    return stops, free


if __name__ == "__main__":
    print("two questions get lost, the third gets through, then the cable breaks:")
    stops, free = run(lambda t: 1 < t < 8 or t > 10)
    assert stops < free
    print("\nthe same lease, and S1 crashes after 4 s:")
    run(lambda t: False, crash_at=4)
```

```text
$ python3 step3.py
two questions get lost, the third gets through, then the cable breaks:
 0.0000 s  S1 asks, yes. It may go on until 9.9980
 3.0006 s  S1 asks, no answer. It may go on until 9.9980
 6.0012 s  S1 asks, no answer. It may go on until 9.9980
 9.0018 s  S1 asks, yes. It may go on until 18.9998
12.0024 s  S1 asks, no answer. It may go on until 18.9998
15.0030 s  S1 asks, no answer. It may go on until 18.9998
18.0036 s  S1 asks, no answer. It may go on until 18.9998
18.9998 s  S1 stops by itself
19.0001 s  the giver's clock says 10 s are over, S2 gets the lease

the same lease, and S1 crashes after 4 s:
 0.0000 s  S1 asks, yes. It may go on until 9.9980
 3.0006 s  S1 asks, yes. It may go on until 12.9986
 4.0000 s  S1 crashes
12.9989 s  the giver's clock says 10 s are over, S2 gets the lease
```

The third question at 9.0 s saves the lease, with less than a second to spare. When the cable breaks, S1 stops at 18.9998 s and S2 gets the lease 0.3 ms later. In the second run S1 crashes after 4 s, and S2 waits for almost nine seconds. That's the price from [Lease Duration](#lm-08).

<a id="by-24"></a>
## `BY-24` A Lost Notebook and a Nap
<!-- Build Your Own |  | A giver that forgets, and a holder that falls asleep -->
**Step 4** lets the giver crash and come back after 2 s with an empty notebook. The careful one knows a single number, the longest length.

```python
# step4.py: the giver loses its memory. Run it with: careless or careful
import sys
from step1 import Giver
from step2 import Clock, Holder


class Restarted(Giver):
    """Knows only the longest lease that was ever given, from its disk."""
    def __init__(self, longest, now):
        super().__init__()
        self.silent_until = now + longest

    def ask(self, who, length, now):
        if now < self.silent_until:
            return None                           # somebody may still be holding it
        return super().ask(who, length, now)


careful = sys.argv[1:] != ["careless"]
s1 = Holder("S1", Clock(), 200e-6)
s1.got(Giver().ask("S1", 10, 0.0), 0.0, 0.0006)
giver = Restarted(10 if careful else 0, now=2.0)  # crashed at 1 s, back at 2 s
print(f" 2.0 s  the giver is back and knows nothing. S1 goes on until {s1.until:.3f}")
for now in (2.5, 9.0, 12.0):
    yes = giver.ask("S2", 10, now)
    print(f"{now:4.1f} s  S2 asks: " + ("yes" if yes else "no, wait")
          + ("   <- TWO HOLDERS" if yes and now < s1.until else ""))
    if yes:
        break
assert not careful or now >= s1.until
```

```text
$ python3 step4.py careless
 2.0 s  the giver is back and knows nothing. S1 goes on until 9.996
 2.5 s  S2 asks: yes   <- TWO HOLDERS
```

```text
$ python3 step4.py careful
 2.0 s  the giver is back and knows nothing. S1 goes on until 9.996
 2.5 s  S2 asks: no, wait
 9.0 s  S2 asks: no, wait
12.0 s  S2 asks: yes
```

**Step 5** lets the holder fall asleep between its look at the clock and its answer.

```python
# step5.py: the holder falls asleep between its look at the clock and its answer.
from step2 import Clock, Holder

real = 0.0                                        # the world's time, we push it ourselves
s1 = Holder("S1", Clock(), 200e-6)
s1.got(10, sent=0.0, received=0.0006)


def answer(sleep=0.0, look_again=False):
    global real
    if s1.clock.read(real) >= s1.until:
        return "refuses, the lease is over"
    real += sleep                                 # garbage collector, or the host pauses us
    if look_again and s1.clock.read(real) >= s1.until:
        return "looks again and refuses"
    late = real - s1.clock.real(s1.until)
    return "answers from memory" + (f", {late:.1f} s AFTER the end" if late > 0 else "")


for start, sleep, again in [(5.0, 0.0, False), (9.0, 15.0, False), (9.0, 15.0, True), (24.0, 0.0, False)]:
    real = start
    print(f"{start:4.1f} s  sleeps {sleep:4.1f} s, second look: {'yes' if again else 'no ':3}  S1 {answer(sleep, again)}")
```

```text
$ python3 step5.py
 5.0 s  sleeps  0.0 s, second look: no   S1 answers from memory
 9.0 s  sleeps 15.0 s, second look: no   S1 answers from memory, 14.0 s AFTER the end
 9.0 s  sleeps 15.0 s, second look: yes  S1 looks again and refuses
24.0 s  sleeps  0.0 s, second look: no   S1 refuses, the lease is over
```

In the second line S1 answers 14 seconds too late and doesn't notice. The second look catches it in this run. But a nap can also begin after the second look, and then nothing in S1 helps.

<a id="by-25"></a>
## `BY-25` Break It
<!-- Build Your Own |  | Send an end instead of a length -->
Xenia says "until eight" instead of "one hour". The giver sends the end, and S1's date is 2 minutes behind. Both clocks run at perfect speed.

```python
# break1.py: the giver sends an end ("until 12:00:10") instead of a length
from step2 import Clock

giver_wall, s1_wall = Clock(start=43_200), Clock(start=43_200 - 120)   # S1's date is 2 minutes behind
end = giver_wall.read(0) + 10                                          # 12:00:10
stops, free = s1_wall.real(end), giver_wall.real(end)
print(f"giver free after {free:.0f} s, S1 goes on for {stops:.0f} s: two holders for {stops - free:.0f} s")
```

```text
$ python3 break1.py
giver free after 10 s, S1 goes on for 130 s: two holders for 120 s
```

The overlap is exactly the difference of the two clocks, and no margin of milliseconds covers it. Now give both the same date and let S1's clock run 200 ppm slow: the overlap shrinks to 2 ms in the first 10 s. The method is only as good as the time service, and it fails on the day that one is broken.

<a id="by-26"></a>
## `BY-26` Exercises
<!-- Build Your Own |  | From a pocket calculator to a late release -->
**1. A longer lease on bad clocks.** The length is 30 s, and the clocks may be off by 1 %. How much may S1 use, and how large is the gap before S2?

<details><summary>Answer</summary>

30 × 0.99 / 1.01 = 29.406 s on S1's own clock. In real time S1 stops at 29.7030 s and the giver is free at 29.7033 s. The gap is the way there again, 0.3 ms, whatever the clocks do within the bound.

```python
# ex1.py: a lease of 30 s with clocks that may be off by 1 %
from step2 import Clock, Holder, one_lease

s1 = Holder("S1", Clock(0.99), 0.01)
stops, free = one_lease(30, 0.0003, 0.0003, s1, Clock(1.01))
print(f"S1 may use {30 * s1.share:.3f} s of its own clock, S1 stops {stops:.4f}, giver free {free:.4f}")
```

```text
$ python3 ex1.py
S1 may use 29.406 s of its own clock, S1 stops 29.7030, giver free 29.7033
```

</details>

**2. An outage of 7 s.** Your network sometimes fails for 7 s. The lease stays at 10 s. With one try per interval, what's the longest renewal interval, in steps of 0.1 s, that always survives it? Guess first.

<details><summary>Answer</summary>

2.4 s. Four tries fit (2.4, 4.8, 7.2 and 9.6 s), and three pauses between them are 7.2 s. It's no smooth curve: 2.0 s is shorter and survives less, because a fifth try would come at 10.0 s, just too late. The cost is 4,167 questions per second instead of 3,333.

```python
# ex2.py: the longest renewal interval that survives an outage of 7 s
def survives(every):
    return (sum(1 for n in range(1, 101) if n * every < 9.996) - 1) * every


best = max(e / 10 for e in range(1, 51) if survives(e / 10) >= 7)
for every in (2.0, best, round(best + 0.1, 1), 3.0):
    print(f"every {every} s: survives {survives(every):.1f} s, {10_000 / every:,.0f} questions/s from 10,000 holders")
```

```text
$ python3 ex2.py
every 2.0 s: survives 6.0 s, 5,000 questions/s from 10,000 holders
every 2.4 s: survives 7.2 s, 4,167 questions/s from 10,000 holders
every 2.5 s: survives 5.0 s, 4,000 questions/s from 10,000 holders
every 3.0 s: survives 6.0 s, 3,333 questions/s from 10,000 holders
```

</details>

**3. The tipping point.** With 10,000 holders the giver of [EC2's Lost Leases](#rc-21) never recovers. Start `collapse.py` with 9,000 and with 9,500 (it lies next to the page, one folder above `build`). What's the difference, and what does it tell you about a system that's fine every day?

<details><summary>Answer</summary>

With 9,000 it needs five seconds and then runs forever. With 9,500 it climbs to 6,500 at first, and by second 20 nobody has a lease.

```text
$ python3 collapse.py 9000
second   no cure   looks at the age   cleared at 30 s   cleared and limited
     0         0                  0                 0                     0
     1     5,000              5,000             5,000                 5,000
     2     6,000              9,000             6,000                 6,000
     5     9,000              9,000             9,000                 9,000
     9     9,000              9,000             9,000                 9,000
    12     9,000              9,000             9,000                 9,000
    20     9,000              9,000             9,000                 9,000
    30     9,000              9,000             9,000                 9,000
    31     9,000              9,000             9,000                 9,000
    32     9,000              9,000             9,000                 9,000
    35     9,000              9,000             9,000                 9,000
    40     9,000              9,000             9,000                 9,000
    60     9,000              9,000             9,000                 9,000
```

```text
$ python3 collapse.py 9500
second   no cure   looks at the age   cleared at 30 s   cleared and limited
     0         0                  0                 0                     0
     1     5,000              5,000             5,000                 5,000
     2     5,500              9,500             5,500                 5,500
     5     6,500              9,500             6,500                 6,500
     9     6,500              9,500             6,500                 6,500
    12     2,000              9,500             2,000                 2,000
    20         0              9,500                 0                     0
    30         0              9,500                 0                     0
    31         0              9,500                 0                 4,000
    32         0              9,500             5,000                 9,000
    35         0              9,500             6,500                 9,500
    40         0              9,500             6,500                 9,500
    60         0              9,500                 0                 9,500
```

In normal work 9,500 holders send 9,500 / 3 = 3,167 questions per second, 63 % of what the giver can do. No graph of the load shows the danger. It lies in the question "what if all of them come at once?", and only a test of exactly that finds it.

</details>

**4. Giving it back.** Add a `release` to the giver. S1's first lease ends, S1 gets a second one, and only then the release of the first arrives. What must the message contain?

<details><summary>Answer</summary>

The number of the lease. It's also what tells S1 that it has a new lease and must read its data again. With the name alone the late message ends the second lease, S2 gets a yes, and S1 knows nothing of it. The last lines show the other half: a lease that has ended or was given back can't be renewed, and a new one has a new number. etcd's messages for renewing and for ending carry the lease's ID, not a name.

```python
# ex4.py: giving a lease back early. By name, or by the number of the lease?
from step1 import Giver


class ByName(Giver):
    def release(self, who, number=None):
        if self.holder == who:
            self.holder = None
            return "released"
        return "not yours"


class ByNumber(Giver):
    number = 0

    def ask(self, who, length, now, renews=None):
        alive = self.holder == who and now < self.end
        if renews is not None and (renews != self.number or not alive):
            return None                           # what has ended can't be renewed
        answer = super().ask(who, length, now)
        if answer is not None and renews is None:
            self.number += 1                      # a new lease, not a longer old one
        return answer

    def release(self, who, number):
        if (self.holder, self.number) == (who, number):
            self.holder = None
            return "released"
        return "not yours"


for kind in (ByName, ByNumber):
    giver = kind()
    giver.ask("S1", 10, 0)                        # lease 1
    giver.ask("S1", 10, 11)                       # lease 2, after the first has ended
    late = giver.release("S1", 1)                 # the release of lease 1 arrives only now
    s2 = giver.ask("S2", 10, 12)
    print(f"{kind.__name__:<9} late release: {late:<10} S2 asks: {'yes  <- TWO HOLDERS' if s2 else 'no'}")

giver = ByNumber()
giver.ask("S1", 10, 0)
print("renewal at  5 s:", giver.ask("S1", 10, 5, renews=1), " number", giver.number)
print("renewal at 50 s:", giver.ask("S1", 10, 50, renews=1), " the lease had ended")
print("new one at 50 s:", giver.ask("S1", 10, 50), " number", giver.number, "-> read the data again")
giver.release("S1", 2)
print("renewal after the release:", giver.ask("S1", 10, 51, renews=2))
```

```text
$ python3 ex4.py
ByName    late release: released   S2 asks: yes  <- TWO HOLDERS
ByNumber  late release: not yours  S2 asks: no
renewal at  5 s: 10  number 1
renewal at 50 s: None  the lease had ended
new one at 50 s: 10  number 2 -> read the data again
renewal after the release: None
```

</details>

The other programs of this page print the tables of Level 2 and 3: `renewals.py`, `duration.py`, `timeline.py`, `overlap.py`, `wire.py`, `herd.py`, `collapse.py` and `bench.py`.

# Reference
The mistakes, the sums, the words and the sources, for looking up.

<a id="rf-27"></a>
## `RF-27` What People Get Wrong
<!-- Reference | Look it up | Sentences that sound right, and what's true -->
| You hear | What's true |
|---|---|
| "The clocks have to be synchronized." | They have to run at nearly the same **speed**. The date may be wrong by years, as long as only lengths are sent |
| "The lease begins when I get the answer." | For the giver it began before. Count from the moment you asked |
| "Half a second of margin is plenty." | If you count from the answer, it hides the mistake at 1 % loss and not at 30 %, and holders are cut off when the network is bad |
| "I got my lease back, so I go on where I was." | It's a new lease. Somebody else may have had it in between. Read the data again |
| "Renew at half of the length." | With one try per interval only one fits, and one lost message costs the lease. Take a third, and try again soon after a failure |
| "Nobody answered, so I've lost it." | You're unsure. Go on until your own safe part is over, and keep asking |
| "The holder is dead, so S2 can start." | S2 can't know that. It waits for the end |
| "With a lease there's never a second writer." | A holder can fall asleep after its look at the clock. For writes you need a fencing token as well |
| "Our clocks are good to 200 ppm." | The crystals are. A time service that corrects the date can change the speed by up to 83,333 ppm |
| "After a restart the giver can go on at once." | Only if it still knows its leases. Otherwise it waits for the longest one |
| "The giver is only 67 % busy." | On average. If all come at once, it may never recover |

<a id="rf-28"></a>
## `RF-28` Formulas & Glossary
<!-- Reference |  | The sums of this page and its words -->
| Quantity | Formula | Here |
|---|---|---|
| Safe part | L × (1 − ρ) / (1 + ρ), from the question | 9.996 s |
| Tries that fit | how often the interval goes into the safe part, without reaching it | 3 |
| Outage always survived | (tries − 1) × interval, with one try per interval | 6 s |
| Questions per second | holders / interval | 3,333 |
| Wait behind a dead holder | L − interval / 2 on average, L at most | 8.5 s, 10 s |
| Reads that still ask | 1 / (1 + reads per second × L) | 10.4 % |
| Silence after a restart | the longest length ever given | 10 s |

| Term | Meaning | Everyday image |
|---|---|---|
| Lease | a right with an end | one hour, from now |
| Holder, giver | who has it, who gives it | the band, the caretaker |
| TTL, term | the length | the hour |
| Drift | how much too fast or too slow a clock runs | five minutes lost in an hour |
| Skew | the difference between what two clocks show now | 8:00 on the watch, 7:55 on the wall |
| Safe part | what the holder really uses | 55 minutes from the question |
| Grace period | extra time before the consequences | the silent hour without a notebook |
| Jeopardy, unsure | the holder doesn't know if it still has the right | nobody opened upstairs |
| Session | one lease for everything that a client holds | the room, with chairs and light |
| Fuzz, jitter | a random part in a pause | not everybody comes up at eighteen past |
| Fencing token | a number that lets the storage refuse a late holder | see [the page about locks](../distributed-locks-fencing-tokens/README.md) |

<a id="rf-29"></a>
## `RF-29` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Corbett et al., "Spanner: Google's Globally-Distributed Database", *OSDI* 2012 [link](https://static.googleusercontent.com/media/research.google.com/en//archive/spanner-osdi2012.pdf) | `read` |
| <a id="r2"></a>2 | Gray, Cheriton, "Leases: An Efficient Fault-Tolerant Mechanism for Distributed File Cache Consistency", *SOSP* 1989 [link](https://web.stanford.edu/class/cs240/readings/leases.pdf) | `read` |
| <a id="r3"></a>3 | TiKV source, `raftstore/src/store/config.rs` [link](https://raw.githubusercontent.com/tikv/tikv/d6fcee31c9e421c59e191a3c03b7212cd61f9b33/components/raftstore/src/store/config.rs) | `read` |
| <a id="r4"></a>4 | Kubernetes 1.37.0 source, client-go `leaderelection.go` [link](https://raw.githubusercontent.com/kubernetes/kubernetes/v1.37.0/staging/src/k8s.io/client-go/tools/leaderelection/leaderelection.go) | `read` |
| <a id="r5"></a>5 | Linux manual, `clock_gettime(2)` [link](https://man7.org/linux/man-pages/man2/clock_gettime.2.html) | `read` |
| <a id="r6"></a>6 | etcd 3.7.0 source, `server/lease/lessor.go` [link](https://raw.githubusercontent.com/etcd-io/etcd/v3.7.0/server/lease/lessor.go) | `read` |
| <a id="r7"></a>7 | Burrows, "The Chubby lock service for loosely-coupled distributed systems", *OSDI* 2006 [link](https://static.googleusercontent.com/media/research.google.com/en//archive/chubby-osdi06.pdf) | `read` |
| <a id="r8"></a>8 | Kubernetes 1.37 documentation, "kube-controller-manager" [link](https://v1-37.docs.kubernetes.io/docs/reference/command-line-tools-reference/kube-controller-manager/) | `read` |
| <a id="r9"></a>9 | Kubernetes 1.37 documentation, "Kubelet Configuration (v1beta1)" [link](https://v1-37.docs.kubernetes.io/docs/reference/config-api/kubelet-config.v1beta1/) | `read` |
| <a id="r10"></a>10 | Kubernetes 1.37 documentation, "Nodes" [link](https://v1-37.docs.kubernetes.io/docs/concepts/architecture/nodes/) | `read` |
| <a id="r11"></a>11 | Kubernetes, changelog of version 1.32 [link](https://raw.githubusercontent.com/kubernetes/kubernetes/394faac8532e438ba0f796258c3600f0997c2a31/CHANGELOG/CHANGELOG-1.32.md) | `read` |
| <a id="r12"></a>12 | Droms, "Dynamic Host Configuration Protocol", RFC 2131, 1997 [link](https://www.rfc-editor.org/rfc/rfc2131.txt) | `read` |
| <a id="r13"></a>13 | Amazon Web Services, "Summary of the Amazon DynamoDB Service Disruption and Related Impacts in the US-East Region", 2015 [link](https://aws.amazon.com/message/5467D2/) | `read` |
| <a id="r14"></a>14 | Amazon Web Services, "Summary of the Amazon DynamoDB Service Disruption in the Northern Virginia (US-EAST-1) Region", 2025 [link](https://aws.amazon.com/message/101925/) | `read` |
| <a id="r15"></a>15 | etcd 3.7.0 source, Go client, `client/v3/lease.go` [link](https://raw.githubusercontent.com/etcd-io/etcd/v3.7.0/client/v3/lease.go) | `read` |
| <a id="r16"></a>16 | etcd 3.7.0 source, `api/etcdserverpb/rpc.proto` [link](https://raw.githubusercontent.com/etcd-io/etcd/v3.7.0/api/etcdserverpb/rpc.proto) | `read` |
| <a id="r17"></a>17 | Kubernetes 1.37.0 source, `component-helpers/apimachinery/lease/controller.go` [link](https://raw.githubusercontent.com/kubernetes/kubernetes/v1.37.0/staging/src/k8s.io/component-helpers/apimachinery/lease/controller.go) | `read` |
| <a id="r18"></a>18 | Kubernetes documentation, "Leases" [link](https://kubernetes.io/docs/concepts/architecture/leases/) | `read` |
| <a id="r19"></a>19 | Noveck, Lever, "Network File System (NFS) Version 4 Minor Version 1 Protocol", RFC 8881, 2020 [link](https://www.rfc-editor.org/rfc/rfc8881.txt) | `read` |
| <a id="r20"></a>20 | Microsoft, "Lease Blob (REST API)", Azure Storage [link](https://learn.microsoft.com/en-us/rest/api/storageservices/lease-blob) | `read` |
| <a id="r21"></a>21 | etcd 3.7 documentation, "Interacting with etcd" [link](https://etcd.io/docs/v3.7/dev-guide/interacting_v3/) | `read` |
| <a id="r22"></a>22 | Kubernetes 1.37.0 source, `node_lifecycle_controller.go` [link](https://raw.githubusercontent.com/kubernetes/kubernetes/v1.37.0/pkg/controller/nodelifecycle/node_lifecycle_controller.go) | `read` |
| <a id="r23"></a>23 | etcd 3.7.0 source, `server/etcdserver/server.go` [link](https://raw.githubusercontent.com/etcd-io/etcd/v3.7.0/server/etcdserver/server.go) | `read` |
| <a id="r24"></a>24 | chrony 4.6.1 documentation, `chrony.conf(5)`, directive `maxslewrate` [link](https://chrony-project.org/doc/4.6.1/chrony.conf.html) | `read` |
| <a id="r25"></a>25 | etcd 3.7.0 source, `server/features/etcd_features.go` [link](https://raw.githubusercontent.com/etcd-io/etcd/v3.7.0/server/features/etcd_features.go) | `read` |
| <a id="r26"></a>26 | Ongaro, "Consensus: Bridging Theory and Practice", dissertation, Stanford 2014, sections 4.2.3 and 6.4.1 [link](https://raw.githubusercontent.com/ongardie/dissertation/0c10ea1b53d73bf6d163bdde8e4141a1cbd8f36a/stanford.pdf) | `read` |
| <a id="r27"></a>27 | etcd's Raft library 3.6.0, source, `raft.go` [link](https://raw.githubusercontent.com/etcd-io/raft/v3.6.0/raft.go) | `read` |
| <a id="r28"></a>28 | YugabyteDB documentation v2026.1, "Single-row transactions" [link](https://docs.yugabyte.com/stable/architecture/transactions/single-row-transactions/) | `read` |
