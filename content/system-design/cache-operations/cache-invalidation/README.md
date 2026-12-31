<!-- AD-07.81 | deep | L -->
# Cache Invalidation
`AD-07.81` [System Design](../../README.md) › Scaling & Caching › Cache Operations · about 76 minutes

A railway changes one departure in its big book, and dozens of posters at the stations are wrong. Whoever keeps copies has this problem: the original changes in a moment, the copies don't. Computers copy nearly everything they're asked for often, so telling a copy that it's out of date is one of the oldest and hardest chores in the field. After this page you can say for every way of doing it who may be wrong, for how long, and how anybody would notice. You'll have counted more than seven million possible orders of events, and built a cache that forgets by itself.

**Needs**: [Cache-Aside](../../caching-strategies/cache-aside/README.md), [Replication Lag](../../../distributed-systems/replication-mechanics/replication-lag/README.md). **Leads to**: [Change Data Capture (CDC)](../../../data-engineering/pipelines/change-data-capture/README.md), [Edge Cache Keys & Purging](../../../networking/proxies-cdns/edge-cache-keys-purging/README.md), [Cache Coherence (MESI)](../../../hardware-silicon/memory-hierarchy/cache-coherence/README.md), [Bounded Staleness](../../../distributed-systems/consistency-models/bounded-staleness/README.md), [Cache Layers](../cache-layers/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <tr><td colspan="4" align="left"><b>Level 1: The idea</b> · You've never heard of it · about 10 minutes</td></tr>
    <!-- The Idea -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>The Idea</h3>
    <h8>A scene</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Poster behind the Kiosk</a></td><td>Why one stroke of a pen makes 37 posters wrong</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Four Ways to Catch an Old Poster</a></td><td>An end, a number, a new name and a list, and what each of them can't do</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Old Plate in the Second Town</a></td><td>How a fresh poster can be older than the one that was torn off</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">From Railway to Web Shop</a></td><td>Which part of a computer system is the book, the poster and the messenger</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 18 minutes</td></tr>
    <!-- Parts & Steps -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Parts & Steps</h3>
    <h8>One price on its way</h8></td>
    <td nowrap><code>PA-05</code></td><td><a href="#pa-05">Way of One Change</a></td><td>Who does what between the commit and the last copy</td></tr>
    <tr><td nowrap><code>PA-06</code></td><td><a href="#pa-06">Delete, Update or Wait</a></td><td>Why the usual message says "forget it" and not "it's 49 now"</td></tr>
    <tr><td nowrap><code>PA-07</code></td><td><a href="#pa-07">Expiry as Safety Net</a></td><td>How long a copy may live, computed from what gets lost</td></tr>
    <!-- Versions -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Versions</h3>
    <h8>Editions</h8></td>
    <td nowrap><code>VE-08</code></td><td><a href="#ve-08">Version in the Value</a></td><td>How a cache refuses the older of two</td></tr>
    <tr><td nowrap><code>VE-09</code></td><td><a href="#ve-09">Version in the Key</a></td><td>Changing the name, so that nothing has to be forgotten</td></tr>
    <tr><td nowrap><code>VE-10</code></td><td><a href="#ve-10">Namespace Version</a></td><td>Forgetting a whole category with one increment</td></tr>
    <!-- Dependencies -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Dependencies</h3>
    <h8>Halina's list</h8></td>
    <td nowrap><code>DT-11</code></td><td><a href="#dt-11">Fragment Dependencies</a></td><td>Who has to hear of a change, and who keeps that list</td></tr>
    <tr><td nowrap><code>DT-12</code></td><td><a href="#dt-12">Cache Tags</a></td><td>Purging by meaning instead of by name</td></tr>
    <tr><td nowrap><code>DT-13</code></td><td><a href="#dt-13">List & Query Results</a></td><td>The airport poster: wrong because of what it doesn't show</td></tr>
    <!-- Transport -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Transport</h3>
    <h8>Who carries the message</h8></td>
    <td nowrap><code>TR-14</code></td><td><a href="#tr-14">Program or Log</a></td><td>Two places from which a delete can be sent, and what each one never sees</td></tr>
    <tr><td nowrap><code>TR-15</code></td><td><a href="#tr-15">Choosing a Way</a></td><td>All ways side by side: what they miss, how long, for how much, and how you'd know</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 34 minutes</td></tr>
    <!-- Regions -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Regions</h3>
    <h8>The second town, in milliseconds</h8></td>
    <td nowrap><code>RG-16</code></td><td><a href="#rg-16">Price Change in Two Regions</a></td><td>How a delete that works perfectly brings the old price back</td></tr>
    <tr><td nowrap><code>RG-17</code></td><td><a href="#rg-17">Lag against Wrong Copies</a></td><td>How often the old price comes back, for quiet and for busy keys</td></tr>
    <tr><td nowrap><code>RG-18</code></td><td><a href="#rg-18">Remote Markers</a></td><td>Piotr's note on the empty board, and two other cures</td></tr>
    <tr><td nowrap><code>RG-19</code></td><td><a href="#rg-19">Read-Your-Writes with a Cache</a></td><td>A stronger promise for the one person who knows the new value</td></tr>
    <!-- The Log -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>The Log</h3>
    <h8>What the follower reads</h8></td>
    <td nowrap><code>LG-20</code></td><td><a href="#lg-20">Change Event in the Log</a></td><td>One price change as PostgreSQL hands it out, letter by letter</td></tr>
    <tr><td nowrap><code>LG-21</code></td><td><a href="#lg-21">Commit Order & Positions</a></td><td>Why the follower can trust the order, and which position it must remember</td></tr>
    <tr><td nowrap><code>LG-22</code></td><td><a href="#lg-22">Follower That Dies</a></td><td>At least once, never skipped, and what the database keeps in the meantime</td></tr>
    <!-- Versions, Exactly -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Versions, Exactly</h3>
    <h8>Where the number comes from</h8></td>
    <td nowrap><code>VS-23</code></td><td><a href="#vs-23">Version Sources</a></td><td>Row version, clock, log position, and the hole in each</td></tr>
    <tr><td nowrap><code>VS-24</code></td><td><a href="#vs-24">Compare and Store in One Step</a></td><td>Why a check that was right a moment ago isn't a check</td></tr>
    <!-- Tags & Names, Exactly -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Tags & Names, Exactly</h3>
    <h8>Headers and purges</h8></td>
    <td nowrap><code>TG-25</code></td><td><a href="#tg-25">Tags on the Wire</a></td><td>What a tagged answer, its purge and a name for ever look like</td></tr>
    <tr><td nowrap><code>TG-26</code></td><td><a href="#tg-26">Purge: Search or Compare</a></td><td>Two ways to make 37 copies disappear with one call</td></tr>
    <!-- Copies in Each Process -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Copies in Each Process</h3>
    <h8>Everybody has their own poster</h8></td>
    <td nowrap><code>LC-27</code></td><td><a href="#lc-27">Invalidation Broadcast</a></td><td>Forty small caches that all have to hear of it</td></tr>
    <tr><td nowrap><code>LC-28</code></td><td><a href="#lc-28">Client-Side Caching (Redis Tracking)</a></td><td>A server that remembers who has asked for what</td></tr>
    <!-- Measuring -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Measuring</h3>
    <h8>Wanda's round</h8></td>
    <td nowrap><code>MS-29</code></td><td><a href="#ms-29">Consistency Monitoring</a></td><td>How to find 700 wrong copies among 40 million</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>What went wrong elsewhere</h8></td>
    <td nowrap><code>RC-30</code></td><td><a href="#rc-30">Meta, 2022: Right Version, Old Content</a></td><td>A cache that said version 4 and showed what was true before</td></tr>
    <tr><td nowrap><code>RC-31</code></td><td><a href="#rc-31">Cloudflare 1.1.1.1, 4 October 2023</a></td><td>A copy that nobody could renew, until its end came</td></tr>
    <tr><td nowrap><code>RC-32</code></td><td><a href="#rc-32">Amazon DynamoDB, 19 October 2025</a></td><td>An old plan that was checked early and written late</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 11 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>Try it</h8></td>
    <td nowrap><code>BY-33</code></td><td><a href="#by-33">Every Order of the Steps</a></td><td>Commit then delete, or delete then commit: list them all and count</td></tr>
    <tr><td nowrap><code>BY-34</code></td><td><a href="#by-34">Cache with Tags</a></td><td>One purge, 37 copies, and the list that nobody tagged</td></tr>
    <tr><td nowrap><code>BY-35</code></td><td><a href="#by-35">Deletes That Follow the Log</a></td><td>A trigger, a position, and a follower that dies on the way</td></tr>
    <tr><td nowrap><code>BY-36</code></td><td><a href="#by-36">Break It</a></td><td>One delete in a thousand disappears, for sixty days</td></tr>
    <tr><td nowrap><code>BY-37</code></td><td><a href="#by-37">Exercises</a></td><td>Five questions, from one sum to a bug that hides in the order of two lines</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 3 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Look it up</h8></td>
    <td nowrap><code>RF-38</code></td><td><a href="#rf-38">What People Get Wrong</a></td><td>Eight beliefs, and what this page found</td></tr>
    <tr><td nowrap><code>RF-39</code></td><td><a href="#rf-39">Formulas & Glossary</a></td><td>Six sums and the words of all levels</td></tr>
    <tr><td nowrap><code>RF-40</code></td><td><a href="#rf-40">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A railway line and its posters. No computer needed.

<a id="id-01"></a>
## `ID-01` Poster behind the Kiosk
<!-- The Idea | A scene | Why one stroke of a pen makes 37 posters wrong -->
Halina works in the main office of a railway line with thirty stations. In front of her lies the big book. Every train is in it, and what the book says is true. For the passengers there are posters: at the platforms, in the halls, next to the ticket counters. Each one is a copy of a part of the book.

![A blue board on the wall of a station. It lists two trains with their days, their departure from Oruro and their arrival in four towns, and below them the fares](./figures/timetable.jpg)
*Figure 1: The timetable at the station of Oruro in Bolivia, 2010. The board doesn't know whether the office has changed its mind since it was painted. Photo: Tuskönils, [CC0](https://creativecommons.org/publicdomain/zero/1.0/), [source](https://commons.wikimedia.org/wiki/File:Timetable_at_Oruro_station_in_Peru_2010.jpg). Scaled down.*

On Monday at eight Halina strikes out a number. The 8:14 to the coast will leave at 8:09 from tomorrow on. That takes her a second. The 8:14 is on 37 posters, and all of them are wrong now.

![Halina at the big book, where 8:14 is struck out and replaced by 8:09. Piotr sets off with a bag. On the right are the posters of four towns, a kiosk and 32 more, all with 8:14](./figures/book.svg)
*Figure 2: The book changes in one place and in one moment. The posters change one by one, as fast as a person can travel.*

Halina sends Piotr. He travels from station to station and tears the old posters off. In the afternoon he comes back and says that he's done. He has seen 36 of them. One hangs behind a kiosk.

![Four pictures. Halina changes 8:14 to 8:09. Piotr thinks that he has done the last poster. On Tuesday Jakub reads 8:14 at the kiosk, and the train has left. On Wednesday the same happens to a stranger](./figures/kiosk.svg)
*Figure 3: The poster looks as good as on the day it was printed. That's why it goes on fooling people.*

On Tuesday Jakub reads that poster, comes to the platform at 8:12, and his train is gone. On Wednesday it's somebody else. The poster can't know that it's wrong, and the person who reads it can't see it either. And Halina thinks that everything is fine.

<a id="id-02"></a>
## `ID-02` Four Ways to Catch an Old Poster
<!-- The Idea |  | An end, a number, a new name and a list, and what each of them can't do -->
Piotr will forget a poster now and then. So the railway thinks of four ways to limit the damage.

![Four posters, each with a person. One is valid until Thursday, one is edition 7, one is called Timetable 8, and the last card is Halina's list of places](./figures/cures.svg)
*Figure 4: The end needs only the reader. The other three need somebody who knows what's new.*

1. **Give every poster an end.** At the bottom stands "valid until Thursday". A poster lives for seven days, and whoever finds an older one doesn't believe it and asks at the counter. The one behind the kiosk now fools people until Thursday, and not for a year. The price: every poster is printed again each week, even if nothing has changed.
2. **Give every poster a number.** The old ones are edition 7, the new ones edition 8. Wanda, a conductor, carries a booklet with edition 8. When she passes the kiosk and sees a 7, she knows which of the two is old, and tears it off. The number doesn't help Jakub, who has nothing to compare it with.
3. **Never change a poster, give the new one a new name.** "Timetable 7" stays what it is. A new "Timetable 8" hangs next to it, and one small sign at the entrance says "Timetable 8 applies". The two can't be confused. But now the small sign must be right.
4. **Keep a list.** Halina writes down on which posters each train stands. So she can tell Piotr all 37 places, the kiosk too.

The list has a hole that nobody expects. At the airport hangs a poster called "Trains that catch the ten o'clock ferry". The 8:14 never made it to the harbor in time, so it isn't on that poster, and the poster isn't on Halina's list. But the 8:09 does catch the ferry. Since Monday the airport poster is wrong as well, because of a train that it *doesn't* show. That makes 38.

<a id="id-03"></a>
## `ID-03` Old Plate in the Second Town
<!-- The Idea |  | How a fresh poster can be older than the one that was torn off -->
The strangest mistake happens in the second town, and everybody there does their work well. The town is an hour away and prints its own posters from a metal plate, a copy of a page of the book. When the book changes, two things set off from the main office: Piotr on the fast train, and a new plate on the slow one.

![Four pictures. At 8:58 Piotr tears off the old poster. At 9:00 a visitor finds an empty board. At 9:02 Zofia has printed a new poster from the old plate, which says 8:14. At 11:20 the new plate arrives, and the poster stays](./figures/plate.svg)
*Figure 5: Piotr was faster than the plate. The new poster is two minutes old, and it's wrong.*

1. **8:58** Piotr tears the old poster off and travels on.
2. **9:00** A visitor stands in front of an empty board and asks Zofia at the counter.
3. **9:01** Zofia looks at the town's plate. It says 8:14.
4. **9:02** She prints a poster from it and hangs it up, for the next visitor.
5. **11:20** The new plate arrives. Nobody comes for the poster any more, since Piotr has been there.

If Piotr had come after the plate, all would have been well. So he learns a new habit. When he tears a poster off, he pins a note to the board: "Edition 8 is coming. Until then phone Halina."

![The empty board carries a note: edition 8 is coming, until then phone Halina. Zofia compares it with her plate, which is edition 7, and phones Halina, who reads 8:09 from the book](./figures/phone.svg)
*Figure 6: The note tells Zofia what she can't see from her plate: that it's too old.*

Zofia compares. Her plate is edition 7, the note says 8, and so she phones. The call costs her a minute. The visitor hears 8:09, and the poster that she writes from Halina's words is right.

<a id="id-04"></a>
## `ID-04` From Railway to Web Shop
<!-- The Idea |  | Which part of a computer system is the book, the poster and the messenger -->
A web shop has the same problem with its prices. The prices are in a **database**, which is careful and a little slow. In front of it stands a **cache**, a fast memory that holds copies of what visitors ask for most. When the red shoe falls from 59 to 49, the database knows it at once, and 38 copies don't.

The shop's staff change prices with a small program, the *price tool*. It's Halina's pen. Far away stands a second database that follows the first one, like the plate in the second town. And a program there does Zofia's work: when a copy is missing, it asks the second database and stores the answer.

![The price tool writes 49 into the database and sends a delete message to the cache. The database is copied to a second database. A program there asks the second database for a visitor and stores the answer in the cache](./figures/webshop.svg)
*Figure 7: Two things leave the price tool's side: the message "forget it" on top, and the new price itself below. If the upper one is faster, the program stores the old price again.*

The 8:14 that became 8:09 is the 59 that became 49. Edition 7 and edition 8 are the *versions* 7 and 8 of that price.

| Word | On the railway | In plain words |
|---|---|---|
| **Database** | the big book | where the truth is kept |
| **Cache** | the posters | a fast place for copies |
| **Stale** | the poster behind the kiosk | a copy that was right once and isn't any more |
| **Invalidation** | Piotr tears a poster off | telling a copy that it's out of date |
| **Expiry** | "valid until Thursday" | a copy ends by itself after a set time |
| **Version** | edition 7, edition 8 | a number that says which of two is newer |
| **Tag** | "the 8:14 is on it" on Halina's list | a label by which many copies are found at once |
| **Replica** | the plate in the second town | a second database that follows the first one, a little later |

**Where the picture stops being true.** Jakub misses his train and complains. A visitor who sees an old price notices nothing, so in a computer somebody has to go and look. Piotr needs hours, a message needs less than a tenth of a second, and in that time a big shop answers thousands of questions. And Zofia's phone call is quick, while a program that asks the far database waits as long as for a message there and one back.

**Where you've met it.** You changed your profile picture, and a friend still saw the old one. A website looked broken until somebody told you to "empty the cache". In October 2023 a part of Cloudflare's service for looking up website names stopped answering, because a copy of a small but important internet list had been out of date for thirteen days. [Level 3](#rc-31) tells how.

**In one breath**: a copy can't notice that the original has changed. So somebody has to tell it, and because messages get lost or come too early, every copy also gets an end, and a number that says how new it is. A good shop doesn't believe that it reached every copy: it goes and checks.

How does a program reach 38 copies in each of two parts of the world, and which of the four ways should it take?

# Level 2: How it works
The railway becomes Maré, an invented web shop with two million products. Instead of 38 posters it has 40 million copies, and its book changes 1,200 times a second.

These words are enough for this level:

- A **key** is the name under which a copy is stored, such as `card:88121`. **GET** asks for a key, **SET** stores a copy, **DEL** deletes it.
- A **hit** means that the cache had the copy, a **miss** that it didn't. After a miss the program asks the database and stores the answer. That's a *load*, and the pattern is called [Cache-Aside](../../caching-strategies/cache-aside/README.md).
- A **fragment** is a finished piece of a page: the card with the picture, the name and the price of the red shoe.
- A **row** is one line in a table of the database. A **commit** is the moment at which the database promises that a change is final.
- The database writes each change into its **log**, a file that only grows at the end. A **log follower** is a program that reads along.
- A **[region](../../../cloud/cloud-models/regions-availability-zones/README.md)** is a place with data centers. The **primary** is the database that takes the changes. A **replica** is a copy of the whole database that applies the primary's log. Its **lag** is how far it's behind.
- **ms** is a thousandth of a second.

## Reference shop
| Parameter | Value | Origin |
|---|---|---|
| Fragments in each region's cache | 40 M, read 100,000 times a second | set |
| Popularity | the fragment at rank r is read in proportion to 1 / r^0.8: the 1,000th about 250 times as rarely as the first (a *Zipf distribution*) | set |
| Reads of one fragment | 0.0025/s on average, 10/s for the card of the red shoe, 620/s for the hottest | calc, set, calc |
| Changed rows | 1,200/s: stock, orders, reviews and a few prices. 240/s are shown in some fragment | set |
| Deletes | 240 × 2 keys on average = 480/s in each region = 41.5 M a day, spread evenly over all fragments | set, calc |
| Lost deletes | one in a million | set |
| Life of a copy | 24 h | set |
| What the database can load | 12,000 fragments/s | set |
| Regions | São Paulo with the primary, Virginia with a replica | set |
| Way between them | 115 ms there and back, 57.5 ms one way | set |
| Lag of the replica in Virginia | 70 ms usually, 200 ms in a busy minute | set |
| Red shoe, product 88121 | 59 → 49, version 7 → 8, shown in 37 fragments | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude. The database is PostgreSQL 17, a widely used one.

<a id="pa-05"></a>
## `PA-05` Way of One Change
<!-- Parts & Steps | One price on its way | Who does what between the commit and the last copy -->
Halina, Piotr and Zofia are programs now. Halina is the *price tool*, with which the shop's staff change prices. Piotr is the log follower. Zofia is the shop's program in Virginia, which loads what's missing.

![Two regions. In São Paulo the price tool commits to the primary, the log follower reads the log and deletes in the cache there and in the cache in Virginia. The change itself goes from the primary to the replica. In Virginia a visitor's page asks the shop program, which asks the cache](./figures/parts.svg)
*Figure 8: The delete (4) and the change itself (dashed) travel to Virginia on two different ways. Nobody promises which one is first.*

1. The price tool writes 49 and commits. From now on 59 is wrong everywhere else.
2. The follower reads the change in the log.
3. It deletes the fragments that show the red shoe in São Paulo's cache, half a millisecond after the commit.
4. It sends the same deletes to Virginia. They arrive after 58 ms.
5. The next visitor in Virginia finds no copy. The program asks the replica next door and stores what it gets.

Between step 1 and step 4 visitors in Virginia see 59. No message is faster than its way, so the only cure would be to lock the copy in Virginia first and to commit after that. (A plain delete before the commit makes things worse, as the next topic shows.) Then each change of a price waits 115 ms for Virginia's answer, and Virginia's readers wait until the lock is gone. Every design of this page only decides what happens *after* that: whether 59 disappears for good, comes back, or stays for a day.

<a id="pa-06"></a>
## `PA-06` Delete, Update or Wait
<!-- Parts & Steps |  | Why the usual message says "forget it" and not "it's 49 now" -->
There are three things one can do about an old copy: wait until it ends, overwrite it, or delete it.

| | What happens at the change | Weak point |
|---|---|---|
| **Wait** | nothing. The copy ends by itself | wrong for up to its whole life |
| **Overwrite** | the writer stores 49 | two writers can arrive in the wrong order, and then the older price stays. And the writer must know how to build all 38 fragments |
| **Delete** | the writer removes the key, the next reader loads it | the next reader pays for the load, and a reader who is on the way with the old value can put it back |

The usual choice is to delete, for three reasons. A delete can be repeated without harm. Two deletes in the wrong order still leave nothing. And only what somebody asks for is built again.

**First commit, then delete.** The other way round, a reader who comes in between loads the old price from the database and stores it, and no delete follows. How often each order goes wrong can be counted, and [the first program](#by-33) does it.

A deleted fragment usually causes one miss, so Maré's 480 deletes a second cost at most 480 loads. Together with the 457 that end by themselves ([next topic](#pa-07)) that's up to 937 of 12,000 loads a second (**calc**). A very popular key is the exception: before the first load is back, a crowd has missed the same copy, and all of them ask the database. That's called a [Cache Stampede](../cache-stampede/README.md).

<a id="pa-07"></a>
## `PA-07` Expiry as Safety Net
<!-- Parts & Steps |  | How long a copy may live, computed from what gets lost -->
"Valid until Thursday" is one number in a computer: `SET card:88121 ... EX 86400` stores a copy that ends after 86,400 seconds, a day. It's called the *time to live*, or TTL.

If deletes always arrived, no copy would need an end. At Maré one in a million is lost: a program crashes at the wrong moment, a connection breaks, somebody forgets a line. That's 41 lost deletes a day. Each leaves one wrong copy, and the expiry is what removes it. How many are wrong at any moment?

A lost delete hits a copy somewhere in its life, on average in the middle. So it stays wrong for half a life, and

wrong copies = deletes per second × share lost × life ÷ 2 = 480 × 0.000001 × 86,400 s ÷ 2 = **21** (**calc**).

![Three rising lines: wrong copies at any moment against the life of a copy, for one lost delete in 10,000, in 100,000 and in a million. With a life of one day and one in a million there are 21](./figures/expiry.svg)
*Figure 9: Both numbers count alike: ten times fewer lost deletes help as much as a life that's ten times shorter. Lines by the formula, circles simulated, both from [model.py](model.py). Each step on both axes is ten times the one before (logarithmic).*

A shorter life isn't free, because each end is a load:

| Life of a copy | Loads/s by expiry | Wrong copies, 1 in 1,000,000 lost | 1 in 100,000 | 1 in 10,000 |
|---|---:|---:|---:|---:|
| 1 min | 55,972 | 0.014 | 0.14 | 1.4 |
| 1 h | 8,662 | 0.86 | 8.6 | 86 |
| 6 h | 1,765 | 5.2 | 52 | 518 |
| **1 day** | 457 | **21** | 207 | 2,074 |
| 7 days | 66 | 145 | 1,452 | 14,515 |
| 30 days | 15 | 622 | 6,221 | 62,208 |

One minute for everything is impossible, since the database can load 12,000 fragments a second. An hour would fit, but it leaves little room for a bad day. Six hours cost 1,308 more loads a second than a day and save 16 wrong copies.

- **It's an upper bound.** If the same row changes again and that delete arrives, the copy is repaired early. At Maré each copy is deleted about once a day, and that leaves 17 wrong ones instead of 21 (**calc**).
- **It counts lost deletes only.** There's a second kind of mistake, for which nothing has to get lost. In Virginia it leaves more than 40 times as many wrong copies ([Lag against Wrong Copies](#rg-17)).
- **It counts copies, not visitors.** A wrong copy that's read 0.0025 times a second gives 108 wrong answers in half a day. On the hottest fragment, with 620 reads a second, it gives 26.8 million (**calc**). So popular copies get a short life, for example 60 s: they're asked so often that one load a minute doesn't matter.
- **Choose it by the harm.** A picture may be old for a week. A price is checked again in the basket. Whether somebody may see a private document shouldn't hang on a copy that lives for a day.
- **Without an end, a wrong copy lives until its row changes again.** For a product that nobody touches that means for ever.

<a id="ve-08"></a>
## `VE-08` Version in the Value
<!-- Versions | Editions | How a cache refuses the older of two -->
Edition 7 and edition 8 lie on the counter, and anybody can tell which one hangs up. A cache can do the same if each copy carries the version of the row it was made from: `{"v": 8, "price": 49}`. The rule is short: *a store with a smaller version than the one that's there is refused.*

Then it doesn't matter in which order two stores arrive. 8 after 7 replaces it, 7 after 8 bounces off.

- **A number says who is older, and it doesn't fetch anything.** A lonely copy with version 7 looks fine. It needs somebody with an 8 to compare with: a second store, a delete that carries its version, or a checker like Wanda.
- **A plain delete destroys the knowledge.** After `DEL` the cache doesn't remember that there was an 8, and a late 7 finds an empty place. So a careful delete leaves the number behind. [The second program](#by-33) shows what that's worth: 13 of 100 orders go wrong without it, and none with it.
- **One number belongs to one row.** A fragment made of a price, a stock level and three reviews needs a common number. [Version Sources](#vs-23) has the candidates.

<a id="ve-09"></a>
## `VE-09` Version in the Key
<!-- Versions |  | Changing the name, so that nothing has to be forgotten -->
"Timetable 8" was the third idea: don't change the poster, give the new one another name. On the web nearly every large site does this for its styles and scripts. The file is called `shoes.b41c.css`, and `b41c` is a *hash*: a short code that a program computes from all letters of the file. If one letter changes, the code comes out different, and so does the name.

![A small page with a life of 60 seconds points to a file. Until 8:00 it points to shoes.3f9a.css, from 8:00 on to shoes.b41c.css. Both files may live for a year](./figures/names.svg)
*Figure 10: The files are never wrong, because each one only claims to be itself. The page that names them is the only thing that can be old.*

- **Nothing is invalidated.** A copy of `shoes.3f9a.css` is right for ever, even on a laptop that no message reaches.
- **The problem has moved into the pointer.** Whoever holds the old page asks for the old name. So the pointer is small, and it lives for a short time or gets the deletes.
- **It costs memory.** The old copies stay until they expire or the memory is full and the cache throws out what it needs least ([Eviction Policies](../eviction-policies/README.md)).
- **It needs a pointer that's read anyway.** For the card of the red shoe the program would first have to ask the database "which version?", and then it could ask for the price as well.

<a id="ve-10"></a>
## `VE-10` Namespace Version
<!-- Versions |  | Forgetting a whole category with one increment -->
Sometimes a whole category has to go: the tax on shoes changes, and with it every fragment in which a shoe has a price. Nobody wants to list them. The trick is a number inside all those names.

```text
GET ver:shoes                 -> 12
GET shoes:12:card:88121       -> hit
INCR ver:shoes                -> 13         (one command, and the category is forgotten)
GET shoes:13:card:88121       -> miss
```

`INCR` adds one. The old copies aren't deleted, only nobody asks for them any more, and they end by themselves.

- **It costs one more GET per page**, usually together with the others in one message.
- **All of the category misses at once.** Shoes get 1 % of Maré's reads (set), so 1,000 loads a second come on top of the usual 1,000. With 12,000 possible that's fine. The same trick for the whole shop would ask for 100,000 loads a second, and 88 of 100 would be turned away (**calc**).
- **If `ver:shoes` itself is lost**, it mustn't start at 1 again, because then the oldest names come back to life. Start it from the clock, for example with the current second.

<a id="dt-11"></a>
## `DT-11` Fragment Dependencies
<!-- Dependencies | Halina's list | Who has to hear of a change, and who keeps that list -->
A delete needs a name. For the row "product 88121" there's no copy with that name. There are 37 fragments that show it: its card, the shoe page, the bestsellers, "goes well with" on other products. Somebody has to know them.

| Who knows it | How | What goes wrong |
|---|---|---|
| **The writer** | the price tool contains a list of keys: `card:88121`, `page:shoes`, ... | a colleague adds a 38th fragment and doesn't know the list. It's the most frequent way to forget a poster |
| **The reader** | whoever builds a fragment writes down which rows it used, next to the copy | the list is right by construction, but it has to be stored and cleaned |
| **Nobody** | the fragment has a short life | wrong for that long, every time |

The second way is better because the knowledge arises where it's used. The program that builds the bestsellers knows at that moment that the red shoe is in them.

<a id="dt-12"></a>
## `DT-12` Cache Tags
<!-- Dependencies |  | Purging by meaning instead of by name -->
A *tag* is a label that the reader sticks on a copy: "made from product 88121". The writer doesn't need to know any fragment. It says "everything with the tag `product:88121`", and that's called a *purge*.

![Product 88121 leads to two tags. The tag product:88121 is on the card, on 35 more fragments and on the bestsellers. The tag list:shoes is on the list of shoes under 50, which didn't show the red shoe](./figures/tags.svg)
*Figure 11: 37 fragments are found by the product. The 38th is found only because somebody thought of the list.*

Tags are what [content delivery networks](../../../networking/proxies-cdns/content-delivery-networks/README.md) offer for whole pages: caches that stand in many cities, close to the visitors. The shop sends the tags in a *header* of its answer, a line of notes for machines that comes before the page itself, and a single call purges them everywhere. [Tags on the Wire](#tg-25) shows it.

- **Few tags per copy.** Each is stored and compared. One per product or article shown is usual. A list of a thousand products gets one tag for the list.
- **A tag that's on everything is a switch for the whole shop.** Purging `header` because of one new menu item sends all traffic to the database.

<a id="dt-13"></a>
## `DT-13` List & Query Results
<!-- Dependencies |  | The airport poster: wrong because of what it doesn't show -->
"Shoes under 50" is the airport poster. At 59 the red shoe isn't in it, so no tag `product:88121` is on it. At 49 it belongs there. The copy is wrong because of a row that it doesn't contain.

There's no complete list of dependencies for a question. It depends on every row that *could* match. Four answers are in use:

1. **A tag for the table or category.** "Shoes under 50" gets `list:shoes`, and every change of a shoe purges it. It's never missed, and purged far too often.
2. **Only the changes that matter.** The follower sees the old and the new row. If the price moved from 59 to 49, only lists with a border between the two can change. Precise, and code that has to be right for every kind of list.
3. **Cache only the numbers of the products**, and fetch each product by its own key. The list may be a minute old, but no price in it is.
4. **A short life.** Nobody minds if a list of bestsellers is 60 s old.

Most shops need the third and the fourth together.

<a id="tr-14"></a>
## `TR-14` Program or Log
<!-- Transport | Who carries the message | Two places from which a delete can be sent, and what each one never sees -->
Who sends the delete? The first idea is the program that made the change: commit, then `DEL`. It's two lines, and it's how most caches start. Its weak point is everything that isn't this program.

| | The program deletes | The log follower deletes |
|---|---|---|
| Crash between commit and delete | the delete is lost | nothing is lost, it's in the log |
| SQL typed by hand, a nightly job, a second program | nobody deletes | seen, like every change |
| Order | whoever is faster | the order of the commits |
| Delay | half a millisecond | the follower's delay, small until it falls behind |
| If it stops | only its own deletes are missing | all deletes wait. After 10 minutes 288,000 copies are wrong (**calc**: 480 × 600) |
| Work | none | a service to run, and a mapping from rows to tags |

Many shops do both: the program deletes at once, so that whoever changed something sees it, and the follower deletes everything again a little later. Repeating a delete does no harm. Facebook described it like this in 2013. [[2]](#r2)

Two relatives have pages of their own. [Change Data Capture](../../../data-engineering/pipelines/change-data-capture/README.md) is the general form of reading a database's log. A [Transactional Outbox](../../../distributed-systems/transaction-protocols/transactional-outbox/README.md) is a table for messages that the program fills in the same commit, when the log itself can't be read.

<a id="tr-15"></a>
## `TR-15` Choosing a Way
<!-- Transport |  | All ways side by side: what they miss, how long, for how much, and how you'd know -->
No way is complete, so real systems stack two or three. The table says what each one misses. The numbers are Maré's.

| Way | What it misses | How long it's wrong then | What it costs | How you'd measure it |
|---|---|---|---|---|
| **Expiry only** | every change | up to 24 h | 457 loads/s | compare random copies with the database |
| **The program deletes after the commit** | crashes, other writers, late readers | until the expiry | 480 deletes/s | count deletes against changes in the log |
| **Log follower** | late readers, and all deletes while it's down | its delay, else until the expiry | one more service | its distance from the end of the log |
| **Version in the value** | a copy that nobody compares | until somebody does | a few bytes, a compare on each store | count refused stores |
| **Version in the key** | an old pointer | the life of the pointer | memory for old copies | share of requests for old names |
| **Tags** | what nobody has tagged | until the expiry | an index, or a compare on each read | check copies after each purge |
| **Broadcast**: each change is sent to all programs that keep copies in their own memory | whoever isn't connected | until it empties its memory | every message times every program | ask each program for the number of its last message |

```mermaid
flowchart TB
    A["Does the content<br/>ever change<br/>under its name?"] -->|"no, or it can get<br/>a new name"| B["Version in the key,<br/>life of a year"]
    A -->|yes| C["May it be wrong for<br/>a minute, and can the<br/>database carry<br/>the loads?"]
    C -->|yes| D["Expiry of a minute,<br/>nothing else"]
    C -->|no| E["Delete after the commit,<br/>from the log,<br/>plus an expiry"]
    E --> F["Loads from<br/>a replica?"]
    F -->|yes| G["add a marker with<br/>a version, or delete<br/>from that replica's<br/>own log"]
    E --> H["Shown in many<br/>fragments?"]
    H -->|yes| I["add tags"]
```
*Figure 12: Start with the cheapest question. The second one has two halves, and the database decides the other half.*

A life of a minute costs up to one load a minute for each copy. Maré's database has about 11,000 loads a second to spare, so at most 11,000 × 60 = 660,000 fragments can live like that, and not 40 million (**calc**).

And there's a last choice: don't cache it. The balance of an account or the right to open a document is often a single quick question to the database.

One case in the table hasn't been explained yet, the "late readers". What exactly happens in those few milliseconds in Virginia, and how does one stop it?

# Level 3: Under the hood
Two hundred milliseconds in slow motion, the log of a real database, and three failures that were published.

<a id="rg-16"></a>
## `RG-16` Price Change in Two Regions
<!-- Regions | The second town, in milliseconds | How a delete that works perfectly brings the old price back -->
One minute in the second town is one millisecond here. Piotr's train becomes a message to Virginia, and the plate on the slow train becomes the replica, which has a busy minute and is 200 ms behind. The key is `card:88121`, the card of the red shoe.

![Slow motion in eight steps. 49 is committed in São Paulo and the copy there is deleted. The delete reaches Virginia at 58 ms, the change waits. A reader misses at 60 ms, reads 59 from the replica and stores it at 62 ms. At 200 ms the replica gets 49, and the cache keeps 59](./figures/regions.svg)
*Figure 13: Each part does its job. The old price comes back because the message was faster than the data.*

| ms | On the railway | What happens | Cache in Virginia | Replica |
|---:|---|---|---|---:|
| 0 | 8:00, Halina strikes out 8:14 | the primary commits 49, version 8 | 59, v7 | 59 |
| 0.5 | the first town's poster is gone | the follower deletes in São Paulo, and sends the delete to Virginia | 59, v7 | 59 |
| 58 | 8:58, Piotr tears off the old one | the delete arrives | empty | 59 |
| 60 | 9:00, a visitor finds nothing | a reader misses | empty | 59 |
| 61 | 9:01, Zofia looks at her plate | the reader asks the replica: 59, v7 | empty | 59 |
| 62 | 9:02, she hangs up a new poster | it stores 59 | **59, v7** | 59 |
| 200 | 11:20, the new plate arrives | the replica applies the change | **59, v7** | 49 |
| up to a day | every day until the poster ends | every reader gets a hit | **59, v7** | 49 |

The trips inside a region are rounded to 1 ms. Exact ones are in [Cache-Aside](../../caching-strategies/cache-aside/README.md#rr-12), which also has the same trap within one region.

What makes this nasty: no error, no slow answer, no lost message. A log of the deletes shows that this one arrived. And the copy is young, so its expiry is a full day away and not half of one. (A card with 10 reads a second could well get a life of 60 s, as [Cache-Aside](../../caching-strategies/cache-aside/README.md) gives its popular prices. Here it has the shop's usual 24 h.)

Sources: [[2]](#r2)

<a id="rg-17"></a>
## `RG-17` Lag against Wrong Copies
<!-- Regions |  | How often the old price comes back, for quiet and for busy keys -->
Zofia's mistake needs a visitor who comes between Piotr and the plate. The longer the plate takes, and the more people ask, the likelier that is.

A reader falls into the trap if it starts after the delete (58 ms) and gets to the replica's row, 1 ms later, before the change does. For a lag of 200 ms that's a window of 200 - 58 - 1 = 141 ms. The card has 10 reads a second, so on average 1.41 readers come in it, and the chance that at least one comes is 1 - e^(-1.41) = **76 %** (**calc**).

![Three curves: the share of changes that leave an old copy in Virginia, against the lag of the replica. For 620 reads a second it's 100 percent as soon as the lag is over 70 ms. For 10 reads it's 10 percent at 70 ms and 76 at 200. For one read it's 1 and 13 percent](./figures/lag.svg)
*Figure 14: With a busy key nobody needs bad luck. Lines by the formula, circles from 4,000 simulated changes each, by [lag.py](lag.py).*

```text
$ python3 lag.py
lag (ms)             1 reads/s          10 reads/s         620 reads/s     with marker: wrong, asked far at 10 and 620 reads/s
      60         0.0% (  0.1%)       1.1% (  1.0%)      18.8% ( 46.2%)                   0%            0.0    0.6
      70         1.1% (  1.1%)      10.4% ( 10.4%)      99.8% ( 99.9%)                   0%            0.1    6.8
      80         1.7% (  2.1%)      19.0% ( 18.9%)     100.0% (100.0%)                   0%            0.2   13.1
     100         3.8% (  4.0%)      34.2% ( 33.6%)     100.0% (100.0%)                   0%            0.4   25.4
     150         8.1% (  8.7%)      61.5% ( 59.7%)     100.0% (100.0%)                   0%            0.9   56.3
     200        13.0% ( 13.2%)      74.9% ( 75.6%)     100.0% (100.0%)                   0%            1.4   74.8
     300        20.5% ( 21.4%)      91.5% ( 91.0%)     100.0% (100.0%)                   0%            1.9   74.9
     500        35.5% ( 35.7%)      98.8% ( 98.8%)     100.0% (100.0%)                   0%            2.2   74.9
    1000        60.6% ( 61.0%)     100.0% (100.0%)     100.0% (100.0%)                   0%            2.2   75.0
    3000        94.8% ( 94.7%)     100.0% (100.0%)     100.0% (100.0%)                   0%            2.2   74.5
   10000       100.0% (100.0%)     100.0% (100.0%)     100.0% (100.0%)                   0%            2.2   74.8
in brackets the closed form 1 - e^(-reads x (lag - 59 ms))
asked far with a long lag: the first reader, and all who come in its 119 ms: 1 + 10 x 0.119 = 2.2, 1 + 620 x 0.119 = 74.8
```

- **Usual days are enough.** At 70 ms the window is only 11 ms, and the average fragment has 0.0025 reads a second. But 41.5 million deletes a day × 0.0025 × 0.011 s make 1,140 old copies a day. [model.py](model.py), which counts a busy key only once per change, comes to **1,115** (**calc**). That's 27 times as many as the 41 lost messages. Whoever makes the messages more reliable repairs the smaller part. Both sums spread the changes evenly over all fragments. If popular ones change more often, it's more.
- **A busy minute costs twelve times as much.** If the lag were 200 ms all day, it would be 13,662 old copies (**calc**).
- **At 60 ms and 620 reads a second** the simulation gives 19 %, the formula 46 %. The formula asks only whether one reader comes too early. On such a key several readers load at the same time, and one who read the new row often stores last and covers the mistake.
- **The row 10000** is a replica that's 10 s behind. Then the old price comes back even for a key with one read a second, practically each time.
- **The last three columns** are the marker of the next topic. Nobody stores an old price. The first reader fetches the new one from São Paulo and stores it 119 ms later, so even with 10 s of lag only 2.2 readers per change go there. With 620 reads a second it's 74.8: a small crowd on the primary, for one key. Let one of them load and the others wait ([Cache Stampede](../cache-stampede/README.md)).

<a id="rg-18"></a>
## `RG-18` Remote Markers
<!-- Regions |  | Piotr's note on the empty board, and two other cures -->
Piotr's note says two things: something new is coming, and whom to ask until then. Facebook built this in 2013 and called it a *remote marker*. A writer in a region without the primary sets it, and whoever finds a marker instead of a copy asks the far primary. [[2]](#r2) Facebook's marker is a yes or no. The writer sets it *before* the write, and the replica's own log follower removes it when the change has arrived, so it doesn't have to guess how long the lag will be. But a yes or no can't count: if the same key changes twice in a short time, the first change to arrive removes the marker that the second one still needs. The paper says so, and found it rare. [[2]](#r2) The marker here is different: it comes with the delete, carries the version so that a reader can tell when the replica has caught up with *this* change, and ends after 10 s.

![The same change with a marker, in nine steps. The delete leaves a marker with an 8. The reader gets 59 with version 7 from the replica, doesn't believe it, and asks São Paulo. After 178 ms it has 49, version 8, and stores it](./figures/marker.svg)
*Figure 15: The visitor waits 119 ms instead of 2, and 59 has no way back.*

| ms | What happens | Cache in Virginia |
|---:|---|---|
| 0 | the primary commits 49, v8 | 59, v7 |
| 0.5 | delete and marker set off for Virginia | 59, v7 |
| 58 | the delete arrives and leaves the marker "at least 8", which ends after 10 s | empty, marker 8 |
| 60 | a reader misses and sees the 8 | empty, marker 8 |
| 61 | the replica says 59, v7. 7 is less than 8 | empty, marker 8 |
| 62 | the reader asks São Paulo | empty, marker 8 |
| 178 | 49, v8 arrives, after 115 ms on the way and 1 ms in the database | empty, marker 8 |
| 179 | it's stored, because 8 isn't less than 8 | 49, v8 |
| 200 | the replica has 49 as well | 49, v8 |

There are three cures, and each pays with something else:

| Cure | Old price in Virginia | Price |
|---|---|---|
| **Marker with a version** | until 58 ms | the readers until the first store wait up to 117 ms longer. That's 1.4 per change with 10 reads/s and 200 ms of lag |
| **The delete follows the replica's own log** | until 200 ms. After that only a reader who read the old row just before and stores just after the delete can bring it back | visitors see 59 for 142 ms longer. A second follower runs in Virginia |
| **Short life for popular copies** | until 60 s | one load a minute and key |

The second is what Facebook does for writes in the primary's region. The follower reads the log of the *local* database, so the delete can't come before the data. [[2]](#r2) So a delete sent straight from São Paulo, as in our slow motion, is exactly what Facebook avoids. The follower has to read the same replica that the readers ask, or the slowest one if there are several. The small rest is the race within one region, and the version that a delete leaves behind closes it. In the scene Piotr takes the slow train together with the plate, and tears the old poster off only when the new plate is there. Nobody needs a note, but the old poster hangs until 11:20.

- **A marker is a promise that a cache may break.** Losing a copy does no harm. If the cache throws out a *marker* because its memory is full, the reader believes the replica again. Facebook's paper points out this difference and reports that it was rare. [[2]](#r2)
- **A marker with a fixed end must outlive the lag.** With 10 s and a replica that's a minute behind, the window opens again. So set an alarm on lag, long before 10 s, or let the replica's log remove the marker like Facebook.
- **A fragment made of several rows** has no version of its own. There the marker carries the position of the commit in the log, and the reader asks the replica how far it has come. In PostgreSQL that's `pg_last_wal_replay_lsn()`. [[6]](#r6)

Sources: [[2]](#r2)[[6]](#r6)

<a id="rg-19"></a>
## `RG-19` Read-Your-Writes with a Cache
<!-- Regions |  | A stronger promise for the one person who knows the new value -->
A visitor in Virginia who sees 59 for 58 ms doesn't know it. The shop's clerk who has just typed 49 knows it very well. If their next page says 59, they type it again.

So whoever writes gets a stronger promise: *your own change is visible to you at once*. The program notes in the clerk's session "card:88121, at least version 8", for a minute. With each read it compares, and if the copy is older, it goes past the cache to the primary. It's the marker again, but it belongs to one person and not to one region. The other 40 million copies aren't affected. How such a promise is defined and kept has its own page, [Read-Your-Writes](../../../distributed-systems/consistency-models/read-your-writes/README.md).

<a id="lg-20"></a>
## `LG-20` Change Event in the Log
<!-- The Log | What the follower reads | One price change as PostgreSQL hands it out, letter by letter -->
The follower's work starts with a line of text. PostgreSQL can turn its log back into readable changes, which is called *logical decoding*. A program registers a *slot*, a bookmark that the database keeps for it. This is a real server, started for this page, with the plug-in `test_decoding` that comes with it. The program is [log.py](log.py).

```text
$ python3 log.py
1  one price change
    0/2000060 BEGIN 740
    0/2000060 table public.product: UPDATE: id[integer]:88121 category[text]:'shoes' price[integer]:49 version[integer]:8 changed[timestamp with time zone]:'2026-12-23 04:25:45.147397+00'
    0/2000200 COMMIT 740
2  a change that is taken back
3  SQL typed by hand, one line for a whole category
    0/2000360 BEGIN 742
    0/2000360 table public.product: UPDATE: id[integer]:88200 category[text]:'shoes' price[integer]:41 version[integer]:8 changed[timestamp with time zone]:'2026-12-23 04:25:45.147397+00'
    0/20003C8 table public.product: UPDATE: id[integer]:88121 category[text]:'shoes' price[integer]:45 version[integer]:9 changed[timestamp with time zone]:'2026-12-23 04:25:45.147397+00'
    0/2000460 COMMIT 742
4  the lamp is changed first and committed last
    0/20004C8 BEGIN 744
    0/20004C8 table public.product: UPDATE: id[integer]:88121 category[text]:'shoes' price[integer]:44 version[integer]:10 changed[timestamp with time zone]:'2026-12-23 04:25:45.147397+00'
    0/2000560 COMMIT 744
    0/2000460 BEGIN 743
    0/2000460 table public.product: UPDATE: id[integer]:90001 category[text]:'lamps' price[integer]:31 version[integer]:8 changed[timestamp with time zone]:'2026-12-23 04:25:45.147397+00'
    0/2000590 COMMIT 743
5  two writers of one row, the one that began first commits last
    price|version|changed:  first commit 43|11|45.201   last commit 47|12|45.189
6  nobody listens for a while
    messages that a late LISTEN gets: 0
    rows that a late reader of the log gets: 1
    rows that it gets again after it has moved the bookmark: 0
    log kept for a reader that doesn't come: 102 MB after 100,000 rows of 1 KB
```

Read the first event from left to right:

| Part | Means |
|---|---|
| 0/2000060 | the *log sequence number* or LSN: a position in the log, in bytes, written in base 16 |
| `BEGIN`, `COMMIT` and a number | the transaction to which the change belongs |
| `table public.product: UPDATE:` | which table, and what happened |
| `id[integer]:88121` | each column with its type and its new value. The follower makes the tag `product:88121` from it |
| `price[integer]:49 version[integer]:8` | the new price, and the version for the marker |

- **Case 2 is empty.** A change that's rolled back never leaves the database. A program that deletes before its commit would have sent something.
- **Case 3 is one line of SQL and two events.** No program of the shop has run, and the follower still hears of each shoe. A category with 20,000 products makes 20,000 events in one transaction, so give every fragment a tag for its category as well, and purge that one tag.
- **The old price isn't there.** By default PostgreSQL logs only the new row. A follower that must decide whether a list with "under 50" is touched needs both, and `ALTER TABLE product REPLICA IDENTITY FULL` makes the log carry them, for a longer log.

Cases 4 to 6 belong to the next three topics.

Sources: [[5]](#r5)

<a id="lg-21"></a>
## `LG-21` Commit Order & Positions
<!-- The Log |  | Why the follower can trust the order, and which position it must remember -->
Two people write in the big book at the same time. Which change was first: the one that was begun first, or the one that was finished first? For a copy only the finish counts, because before it nobody else could see the change.

![Two rows of cells. As they were written, the lamp's change comes first, then the shoe's, then commit 744, then commit 743. The follower gets the shoe with commit 744 first and then the lamp with commit 743](./figures/order.svg)
*Figure 16: The lamp was changed first and committed last, so it's handed out last. From case 4 of log.py.*

In case 4 the lamp's row was written before the shoe's, and its position in the log is smaller. It's still delivered later. So a follower that remembers "the largest position of a *change* that I've seen" would skip the lamp after a restart. It has to remember the position of the last **commit** that it has finished. A slot keeps this position for the follower, if the follower reports it at the right moment ([next topic](#lg-22)).

In the order of the commits, a delete for version 9 never comes before the delete for version 8. But that's only true as long as *one* worker handles a key. Whoever spreads the work over eight workers spreads it by key, so that the same key always goes to the same worker.

<a id="lg-22"></a>
## `LG-22` Follower That Dies
<!-- The Log |  | At least once, never skipped, and what the database keeps in the meantime -->
Before computers, sailors had this problem with paper. A sea chart is a copy of what's known about the bottom of the sea, and a new wreck makes thousands of charts wrong. So the hydrographic offices send out numbered *notices to mariners*, and somebody on board corrects the chart by hand.

![A part of a printed sea chart. The water is full of small numbers for the depth, with buoys, a channel and a coast on the left](./figures/chart.jpg)
*Figure 17: Every small number is a depth, and any of them can become wrong. The chart at Pollock Rip Channel in Massachusetts. Photo: Uncredited NOAA image on NOAA web page, [Public domain](https://creativecommons.org/publicdomain/mark/1.0/), [source](https://commons.wikimedia.org/wiki/File:Pollock_Rip_Channel_nautical_chart.jpg).*

Australia's notices have a detail that every designer of messages should know. Next to the chart's number stands, in brackets, the *previous* notice for the same chart: `Aus 309 [418/2026]`. [[11]](#r11) Whoever wants to enter a new correction and doesn't find number 418 on the chart knows that one is missing. A lost message can't report itself, but the next one can.

A log follower works the same way. It has a position, and it can't skip anything without noticing.

1. Read the changes after the saved position.
2. Delete the copies.
3. **Then** save the new position.

If it dies between 2 and 3, the next one does some deletes twice, which is harmless. The other order loses them. PostgreSQL makes the same promise: after a crash of the server a slot may hand out recent changes again, and the reader has to cope with it. [[5]](#r5)

**The easy function has the wrong order.** `pg_logical_slot_get_changes`, with which log.py prints its events, moves the bookmark while it reads. A follower that calls it and dies before its deletes has lost them. The right way is to look with `pg_logical_slot_peek_changes`, delete, and then move the bookmark to the last commit with `pg_replication_slot_advance`. [[6]](#r6) In case 6 the change stays in the slot until that call, and afterwards 0 rows are left.

Case 6 compares it with a message that nobody keeps. `NOTIFY` in PostgreSQL and Pub/Sub in Redis deliver to whoever listens at that moment. The late listener got 0 messages, the late reader of the log got 1.

**The price is on the database's disk.** A slot keeps the log until its reader comes. After 100,000 rows of 1 KB that was 102 MB. At Maré's 1,200 rows a second it would be about 110 GB a day if its rows had that size (**calc**). By default there's no limit (`max_slot_wal_keep_size` is -1), so a forgotten slot fills the disk of the primary. [[7]](#r7) With a limit the slot becomes useless instead. Then nobody knows which copies are wrong, and all of them must go.

But not at once: an empty region sends 100,000 reads a second to a database that can load 12,000. So make a new slot first, to catch what changes from now on. Then end 10,000 copies a second, which fits into the 11,000 loads that are to spare. 40 million ÷ 10,000 = 4,000 s, or 67 minutes (**calc**).

Sources: [[5]](#r5)[[6]](#r6)[[7]](#r7)[[8]](#r8)[[11]](#r11)

<a id="vs-23"></a>
## `VS-23` Version Sources
<!-- Versions, Exactly | Where the number comes from | Row version, clock, log position, and the hole in each -->
"Edition 8" is easy when one Halina hands out the numbers. In a database there are several ways to get one, and the most popular is wrong.

![Writer A begins at 45.189. Writer B stores 43 with version 11 at 45.201. Then writer A stores 47 with version 12, and its time is still 45.189](./figures/clock.svg)
*Figure 18: A began first and wrote last. The times say that B's price is newer, the versions say the truth. The two clock times are measured in case 5 of log.py. The other steps show only the order, and the time axis has unequal steps.*

In PostgreSQL `now()` is the time at which the *transaction began*, and it doesn't change until the end. [[6]](#r6) Writer A began, waited for something, and wrote after B. So the final row says 47 with the older time. A cache that keeps the later `changed` keeps 43 and refuses the right price until the copy ends.

| Source | Good | Hole |
|---|---|---|
| **`version = version + 1`** in the same `UPDATE` | two writers of one row wait for each other, so the numbers follow the commits | every writer must do it. A row that's deleted and made again starts at 1 |
| **A clock column** | is often there already | the case above. And hand-typed SQL forgets it: in case 3 `changed` still has its old value |
| **Position in the log (LSN)** | covers all rows, and nobody can forget it | it isn't in the row. The follower knows it, a reader has to ask for it before its first query |
| **Fingerprint of the content** | needs no database | says "different", never "newer" |

A trigger that raises the version closes the first hole, because it also runs for hand-typed SQL.

Sources: [[6]](#r6)

<a id="vs-24"></a>
## `VS-24` Compare and Store in One Step
<!-- Versions, Exactly |  | Why a check that was right a moment ago isn't a check -->
Somebody looks at the board, sees edition 7, goes to fetch the ladder, and hangs up edition 8. In the meantime another person has hung up edition 9. Looking and hanging must be one act.

In a cache that means: not `GET` the version, compare in the program, then `SET`. Between the two, others write. The comparison has to run *inside* the cache. In Redis a small script does it, since nothing else runs while a script does:

```lua
-- KEYS[1] = cardv:88121    ARGV = version, content ("" = marker), life in seconds
local have = tonumber(redis.call('HGET', KEYS[1], 'v') or '0')
if tonumber(ARGV[1]) < have then return 0 end        -- older: refused
redis.call('HSET', KEYS[1], 'v', ARGV[1], 'body', ARGV[2])
redis.call('EXPIRE', KEYS[1], ARGV[3])
return 1
```

A store calls it with 8, the card and 86,400. A delete calls the same script with 8, an empty content and 10. A reader asks for both fields with `HMGET cardv:88121 v body`, and an 8 with an empty body is the marker of [Remote Markers](#rg-18). So one entry holds the copy or the note, exactly like the board at the station.

The key has a new name on purpose. This entry is a *hash*, a small table under one key, and `HGET` on a key that still holds a plain text from an earlier `SET` ends with an error.

The script is written after the documentation and hasn't run: this Mac has no Redis. What has run is its rule, the last of the five ways in [the second program](#by-33).

If the store is refused, somebody has been faster with something newer. The visitor still gets the answer that was loaded, and nothing is stored.

What happens without this one step took down a part of the internet in October 2025: [Amazon DynamoDB](#rc-32).

<a id="tg-25"></a>
## `TG-25` Tags on the Wire
<!-- Tags & Names, Exactly | Headers and purges | What a tagged answer, its purge and a name for ever look like -->
Tags travel in a header, next to the content. The shop's server answers a cache in the network like this (written for this page after the two manuals):

```http
HTTP/1.1 200 OK
Content-Type: text/html
Cache-Control: public, max-age=60, s-maxage=86400
Cache-Tag: product:88121,product:88200,list:shoes
Surrogate-Key: product:88121 product:88200 list:shoes
```

`Cache-Tag` with commas is Cloudflare's header, `Surrogate-Key` with spaces is Fastly's. `s-maxage` is the life in shared caches, `max-age` the one in the visitor's browser. No purge ever reaches a browser, so its life stays short. When the price changes, the follower calls:

```http
POST /client/v4/zones/ZONE_ID/purge_cache          (api.cloudflare.com)
{"tags": ["product:88121", "list:shoes"]}

POST /service/SERVICE_ID/purge/product:88121       (api.fastly.com)
Fastly-Soft-Purge: 1
```

A *soft* purge marks the copies as old instead of removing them, so that one visitor can be sent for the new version while the others still get the old one. That needs one more word in the answer's `Cache-Control`, for example `stale-while-revalidate=30`: old copies may be used for 30 s more. [[4]](#r4)

- **You won't see these headers in your browser.** Both networks remove them before the visitor gets the answer. [[3]](#r3)[[4]](#r4)
- **There are limits.** Cloudflare counts up to 1,000 tags for each cached answer, and warns that a purge by an extra tag can miss it. [[3]](#r3) Fastly ignores what's beyond 16 KB of header. [[4]](#r4) Too many tags on a long list means a purge that silently does nothing for the last ones.

**A name for ever, really asked** (23 December 2026, shortened). unpkg.com hands out files of JavaScript packages. Without a version the name is a pointer, with a version it's the thing itself:

```http
GET /react/package.json HTTP/1.1                GET /react@18.3.1/package.json HTTP/1.1
Host: unpkg.com                                 Host: unpkg.com

HTTP/1.1 302 Found                              HTTP/1.1 200 OK
Location: /react@19.3.1/package.json            Age: 6081434
Cache-Control: public, max-age=60, s-maxage=300 Cache-Control: public, max-age=31536000
```

The pointer lives for a minute in a browser and five in the network. The file may stay for a year, and this copy was already 6,081,434 s old, which is 70 days. Nobody has to worry about it. jsDelivr adds the word `immutable` for the same file: don't even ask whether it has changed. [[9]](#r9)

Sources: [[3]](#r3)[[4]](#r4)[[9]](#r9)

<a id="tg-26"></a>
## `TG-26` Purge: Search or Compare
<!-- Tags & Names, Exactly |  | Two ways to make 37 copies disappear with one call -->
Halina can send Piotr to 37 places. Or she writes on one board in the hall "everything with the 8:14 printed before Monday is void", and each reader compares. Caches do both.

| | Search (*active*) | Compare (*lazy*) |
|---|---|---|
| **At the purge** | look the tag up in an index, delete 37 copies | write one line: `product:88121` was purged now |
| **At each read** | nothing | compare the copy with the last purge of each of its tags |
| **Memory** | the index from tags to copies | the copies stay until they end, and the list of purges must be kept as long as the oldest copy lives |
| **A late reader** | can store the old value after the purge | is caught, if it noted the time *before* it asked the database. But not in Virginia: whoever starts after the purge and asks a replica that's behind has a new time and an old price |

Cloudflare used the lazy way for years, and described in 2024 why it built the index. The list of purges had to lie on every machine, and with millions of purges a day it took the disk space that the copies needed. And each purge first traveled to one central place. With an index on each machine and purges that go from data center to data center directly, a purge by tag now reaches the whole network in under 150 ms for half of all purges. [[10]](#r10)

[The program below](#by-34) uses the lazy way with a counter for each tag instead of a time. It's 20 lines, and it catches the late reader of one region for free. Against a replica that's behind, tags need the same help as single keys: a purge that follows the replica's log, or a marker with a version.

Sources: [[10]](#r10)

<a id="lc-27"></a>
## `LC-27` Invalidation Broadcast
<!-- Copies in Each Process | Everybody has their own poster | Forty small caches that all have to hear of it -->
Some people copy the timetable into their notebook. It's faster than walking to the poster, and Piotr will never find it.

Programs do the same: they keep their most used fragments in their own memory. That answers in less than a millionth of a second instead of a quarter of a thousandth. Maré has 40 such processes with 10,000 fragments each (set). Now one more message is needed, to all of them.

- **Load.** 480 deletes a second × 40 processes = 19,200 messages a second. At 42 bytes ([next topic](#lc-28)) that's 0.8 MB/s (**calc**). Harmless here, and it grows with both factors.
- **Loss.** Redis Pub/Sub delivers each message at most once. Whoever isn't connected never gets it. [[8]](#r8) Three seconds without a connection are 1,440 missed deletes (**calc**), and the process doesn't know which. So the rule is: **after every reconnection, empty the whole local cache.**
- **A silent break is worse than a loud one.** A connection can be dead for minutes without an error. So the process sends a small question every second (a ping), and if the answer doesn't come, it empties its memory too. [[12]](#r12)
- **The slow one.** A process that pauses for 2 s wakes up with 960 deletes in its line, and serves old copies until it has read them.
- **A short life is the cheap answer.** With 5 s, no message is needed for most fragments, and every mistake is gone after 5 s. Which levels a big system has, and in which order they must be emptied, is the subject of [Cache Layers](../cache-layers/README.md).

Sources: [[8]](#r8)[[12]](#r12)

<a id="lc-28"></a>
## `LC-28` Client-Side Caching (Redis Tracking)
<!-- Copies in Each Process |  | A server that remembers who has asked for what -->
Instead of telling everybody everything, the office can note who has copied which line. Redis does this since version 6 and calls it *tracking*. The client says `CLIENT TRACKING ON`. From then on the server remembers each key that this client reads, and when the key changes, expires or is thrown out, it sends one message.

![42 bytes in two rows: push of 2, 10 bytes, the word invalidate, list of 1, 10 bytes, and the key card:88121](./figures/push.svg)
*Figure 19: The whole message in Redis's protocol RESP3. The `>` says that nobody asked for it. Built from the documentation, counted by model.py.*

- **Once per key.** After the message the server forgets the client for this key, until the client reads it again. So the message comes only to those who may have a copy.
- **Memory on the server.** The table holds 1,000,000 keys by default (`tracking-table-max-keys`). [[13]](#r13) If it's full, Redis claims that some key has changed, just to be allowed to forget it. [[12]](#r12) Right, but the hit ratio suffers and nobody sees why.
- **Broadcast mode.** The client names prefixes such as `card:` instead, and gets every change below them. No memory on the server, more messages.
- **The race exists here too.** With two connections, "invalidate" can overtake the answer to the `GET`. The manual's cure is a placeholder: before asking, write "loading" into the local cache. If the placeholder is gone when the answer comes, don't store. [[12]](#r12) It's the numbered slip of [Cache-Aside](../../caching-strategies/cache-aside/README.md#rr-11) once more.

Sources: [[12]](#r12)[[13]](#r13)

<a id="ms-29"></a>
## `MS-29` Consistency Monitoring
<!-- Measuring | Wanda's round | How to find 700 wrong copies among 40 million -->
Everything so far makes mistakes rarer. Nothing says how many are left. For that, somebody has to do what Wanda does: walk through the stations with the new edition in hand, and look.

**Looking at random copies finds something, but late.** In Virginia the race leaves up to 1,115 wrong copies at any moment, and the lost deletes 21, together 1,136. That's the upper bound. The next change of a row repairs its copies, and then about 712 are left. So one look in 56,218 finds one (**calc**). In São Paulo, where the race with the replica doesn't exist, it's one in 2.3 million. By then the mistake is hours old, and nobody can say any more what happened in that second. And each look also needs the database to say what's right.

**Looking where something has just changed finds it after minutes.** A copy can only become wrong at a change. So the checker reads the same log as the follower, waits, and asks the caches as a normal client would. One look in 35,851 finds one. That's 1.6 times as good as a random look, and not a thousand times, because Maré deletes about as many copies a day as it has. The larger gain is that every change gets its look, and that the logs of the last minutes still show the cause.

![A log hands every delete to a checker, which waits five minutes and then asks the cache in São Paulo and the one in Virginia whether they still have version 7](./figures/checker.svg)
*Figure 20: The checker doesn't care why a copy is old. It asks what a visitor would get.*

1. The log says: `card:88121`, version 8.
2. The checker waits five minutes. A copy that's old for 58 ms isn't a fault.
3. It asks both caches. "Version 8" or "nothing there" is fine.
4. "Version 7" counts as wrong, and an engineer gets the key, the region and the time.

Meta built this as a service called Polaris and turned it into one sentence that a manager can read: *N nines of cache writes are consistent in M minutes*. [[1]](#r1) One nine is 90 %, six are 99.9999 %.

**Maré's own number.** One lost delete in a million sounds like six nines. But Virginia also has the 1,115 old copies a day from [Lag against Wrong Copies](#rg-17). With the 41 lost ones that's 1,156 in 41.5 million = 0.0028 %, so 99.997 %, which is four nines (**calc**). Only the measurement shows that the race counts more than the loss.

- **All 480 deletes a second can be checked.** Two questions each are 960 reads a second, a hundredth of what one region's cache answers anyway.
- **Ask the database only in doubt.** "Nothing there" can also be wrong, and only the database knows. Meta delays this question until the sample has stayed suspicious for a while, because reads past the cache are dear. [[1]](#r1)
- **Don't let the checker repair at full speed.** A program that deletes everything it finds suspicious can send all traffic to the database at once. That's how Facebook went down on [23 September 2010](../../caching-strategies/cache-aside/README.md#rc-17).

Sources: [[1]](#r1)

<a id="rc-30"></a>
## `RC-30` Meta, 2022: Right Version, Old Content
<!-- Real Cases | What went wrong elsewhere | A cache that said version 4 and showed what was true before -->
**What people saw.** In June 2022 Meta's engineers described one of the rarest kinds of error, from one of their systems that they don't name: a copy that never became right, although every message had arrived. The database said `metadata=1 @version 4`, and the cache said `metadata=0 @version 4`. [[1]](#r1)

**What happened inside.** The content and the version are in two tables, and the copy was filled in two rounds:

| Step | Cache | Database |
|---:|---|---|
| 1. The cache loads the content | `metadata=0` | `metadata=0 @version 3` |
| 2. A transaction changes both tables | `metadata=0` | `metadata=1 @version 4` |
| 3. The cache loads the version | `metadata=0 @version 4` | `metadata=1 @version 4` |
| 4. The invalidation comes to repair it, and hits a rare, short error on the cache's machine | the same | the same |
| 5. The error handler says: drop the copy if its version is *smaller* than 4 | the same, for ever | the same |

(Meta calls this example simplified: the real one also involved replication and messages between regions. The report doesn't name the version before the change. The 3 is this page's assumption.)

**The cause** is step 5. `drop_cache(key, version)` compared 4 with 4, found nothing older, and did nothing. Step 3 alone wasn't the fault: the invalidation is there to repair exactly that.

**What was changed.** The bug was fixed, but the report doesn't show the new code. It shows the two tools that found it. Polaris saw the copy and raised an alarm. A second tool logs only what happens to a key shortly after an invalidation, because logging everything would be impossible with ten trillion loads a day. With both, the people on duty found the place in less than 30 minutes. TAO, the cache for Meta's social graph, went from 99.9999 % consistent to 99.99999999 % by one measure, over years of such work and not by this one fix. [[1]](#r1) For Maré's 41.5 million deletes a day that would be one wrong copy in 241 days (**calc**).

**The rule**: a version vouches only for what was read *together with it*. Read both in one query, or read the version first: then a copy can only look older than it is, never newer. And test the error handler.

*On the railway*: somebody printed "edition 8" at the bottom of a poster whose upper half still came from edition 7, and Wanda walked past it.

Sources: [[1]](#r1)

<a id="rc-31"></a>
## `RC-31` Cloudflare 1.1.1.1, 4 October 2023
<!-- Real Cases |  | A copy that nobody could renew, until its end came -->
**What people saw.** 1.1.1.1 is Cloudflare's public service that turns names such as `example.com` into addresses. On 4 October 2023 from 7:00 to 11:00 UTC a part of its answers was `SERVFAIL`: "I can't tell you." Usually about 3 % of the answers are that, at the peak it was 15 %. [[14]](#r14) (The 11:00 is from the report's first paragraph. Its timeline has the answers back to normal at 10:32.)

**What happened inside.** The internet has a short list at the very top, the *root zone*. It says who's responsible for `.com`, `.org` and the others. Cloudflare keeps a copy in its own machines. The list is signed, and the signatures have an end date, like a poster with "valid until".

![A time line from 21 September to 4 October. The copy of 21 September answers for 13 days. On 4 October at 7:00 UTC its signature ends](./figures/rootzone.svg)
*Figure 21: The fault was made on the left, and nobody noticed until the right. Times from Cloudflare's report.*

| UTC | |
|---|---|
| 21 September, 6:30 | last successful renewal of the copy |
| the same day | the list contains a new type of record, `ZONEMD`, for the first time. The resolver's program can't read it, so it doesn't load the new list. A part of the machines keeps the old copy |
| 4 October, 7:00 | the signatures in the copy from 21 September end. Machines that check them refuse the answers |
| 7:57 | first reports from outside |
| 8:03 | Cloudflare declares an incident |
| 10:30 | the machines are told not to load the copy at all any more |
| 10:32 | answers are normal again |

**The cause** was a parser that didn't know a new record type. That it became an outage has another reason: nobody was told that the copy had stopped being renewed. It worked, so it looked fine.

**What was announced.** An alarm when an old copy of the root zone is served, tests for a list that can't be read, and a limit for how long an old copy may be used at all. [[14]](#r14)

**The rule**: an expiry bounds how long a copy is *wrong*. It doesn't renew anything. So measure the age of each copy, and raise the alarm when the renewal fails, long before the end. Here there were thirteen days for it.

*On the railway*: the printing press had been broken for two weeks, and everybody noticed on the day on which all posters ran out.

Sources: [[14]](#r14)

<a id="rc-32"></a>
## `RC-32` Amazon DynamoDB, 19 October 2025
<!-- Real Cases |  | An old plan that was checked early and written late -->
**What people saw.** On the evening of 19 October 2025, at 11:48 PM Pacific time, programs could no longer open new connections to Amazon's database DynamoDB in Virginia. The name of the service led to no address. Many other services of Amazon use DynamoDB, and some of them had trouble until the next afternoon. [[15]](#r15)

**What happened inside.** The addresses behind the name change all the time. A *planner* writes numbered plans, and three *enactors* in different buildings copy the newest plan into the name system. For safety they work independently. It isn't a cache, but it's the same question: which of two copies is newer, and who may overwrite whom?

```mermaid
sequenceDiagram
    participant A as Enactor A (slow)
    participant N as Name system
    participant B as Enactor B
    A->>N: Is my plan newer<br/>than yours? Yes.
    Note over A: unusually long delays
    B->>N: writes a much newer plan
    A->>N: writes its old plan over it
    B->>N: cleans up: deletes plans<br/>that are far too old
    Note over N: the active plan is gone,<br/>no address is left
```
*Figure 22: The check was right when it was made. Drawn after Amazon's report.*

**The cause.** Enactor A compared the plans once, at the start. When it finally wrote, the answer was out of date. Then B's cleaning found an old plan and deleted it, although it was the active one. The state that was left kept every enactor from repairing it, and people had to do it by hand. By 2:25 AM the addresses were back, and for the clients the trouble ended between 2:25 and 2:40, *as their cached copies of the empty answer expired*. [[15]](#r15)

**What was changed.** Amazon switched the automatic system off worldwide. It announced that it would fix the race before turning it on again, and add protections against wrong plans. [[15]](#r15)

**The rule** is [Compare and Store in One Step](#vs-24): the comparison belongs into the write itself. And whoever cleans up old versions asks first whether one of them is in use.

*On the railway*: Piotr looked at the board on Monday, was held up, and hung his edition 7 over the 9 on Thursday. Then a colleague came by, saw a 7, and tore it off. The board stayed empty.

Sources: [[15]](#r15)

# Build your own
Five small programs: count the races, forget by tag, follow a log, and then lose messages on purpose. You need Python 3.9 or later and no packages. Save each program under the name in the command below it (`step1.py`, `step2.py` and so on), all in one folder. Later ones use the earlier ones.

<a id="by-33"></a>
## `BY-33` Every Order of the Steps
<!-- Build Your Own | Try it | Commit then delete, or delete then commit: list them all and count -->
A race sounds like bad luck. But the steps of one writer and one reader can only fall in ten different orders, so a program can try them all.

```python
"""One price change and one reader: every order in which their steps can fall."""
from itertools import combinations

READER = ["look", "read", "store"]

def orders(a, b):
    for places in combinations(range(len(a) + len(b)), len(a)):
        left, right = iter(a), iter(b)
        yield [next(left) if i in places else next(right) for i in range(len(a) + len(b))]

def play(order, copy):
    price, busy, seen = 59, False, None
    for step in order:
        if step == "commit": price = 49
        if step == "delete": copy = None
        if step == "look": busy = copy is None      # a copy is there: the reader is done
        if step == "read" and busy: seen = price
        if step == "store" and busy: copy = seen
    return copy in (None, price)                    # nothing there, or the right price

if __name__ == "__main__":
    for writer in (["commit", "delete"], ["delete", "commit"]):
        for copy in (59, None):
            wrong = [o for o in orders(writer, READER) if not play(o, copy)]
            print(f"{', then '.join(writer):20} {'old copy there' if copy else 'no copy yet':15} {len(wrong)} of 10 orders end wrong")
            for o in wrong: print("    " + " ".join(o))
```

```text
$ python3 step1.py
commit, then delete  old copy there  0 of 10 orders end wrong
commit, then delete  no copy yet     1 of 10 orders end wrong
    look read commit delete store
delete, then commit  old copy there  2 of 10 orders end wrong
    delete look read commit store
    delete look read store commit
delete, then commit  no copy yet     6 of 10 orders end wrong
    delete look read commit store
    delete look read store commit
    look delete read commit store
    look delete read store commit
    look read delete commit store
    look read delete store commit
```

Commit first is right in 19 of 20 cases, delete first in 12. Look at the one order that's left: `look read commit delete store`. The reader carries 59 while everything else happens. An old value that's stored after the delete is called a *stale set*, and it has a topic of its own in [Cache-Aside](../../caching-strategies/cache-aside/README.md#rr-10).

Now two writers and three readers. They have 13 steps, which can fall in 13! / (2! × 2! × 3! × 3! × 3!) = 7,207,200 orders. The program doesn't walk through each one. It remembers situations that it has already counted, and is done in a moment.

```python
"""Two price changes, three readers: all 7,207,200 orders, counted for five ways."""
from functools import lru_cache

WAYS = ["commit, then write the new copy", "delete, then commit", "commit, then delete",
        "the same, older never replaces newer", "the same, and a delete leaves its number"]

@lru_cache(None)
def count(way, db, copy, floor, writers, readers):
    """How many orders are left from here, and how many of them end with an old copy."""
    total = wrong = 0
    for i, (done, mine) in enumerate(writers):
        if done == 2: continue
        d, c, f, m = db, copy, floor, mine
        if done == (1 if way == 1 else 0): d = m = db + 1          # commit makes version 8, then 9
        elif way == 0: c = mine                                    # write the copy, whatever is there
        else: c, f = 0, (max(floor, mine) if way == 4 else 0)      # delete, 0 = no copy
        t, w = count(way, d, c, f, writers[:i] + ((done + 1, m),) + writers[i+1:], readers)
        total, wrong = total + t, wrong + w
    for i, (done, seen) in enumerate(readers):
        if done == 3: continue
        c, s = copy, seen
        if done == 0: s = -1 if copy else 0                        # -1 = found a copy, nothing to do
        elif done == 1 and seen == 0: s = db
        elif done == 2 and seen > 0 and seen >= floor and (way < 3 or seen > copy): c = seen
        t, w = count(way, db, c, floor, writers, readers[:i] + ((done + 1, s),) + readers[i+1:])
        total, wrong = total + t, wrong + w
    return (total, wrong) if total else (1, int(copy not in (0, db)))

if __name__ == "__main__":
    for way, name in enumerate(WAYS):
        total, wrong = count(way, 7, 0, 0, ((0, 0),) * 2, ((0, 0),) * 3)
        print(f"{name:42} {wrong:>9,} of {total:,} orders end wrong = {wrong / total:6.2%}")
```

```text
$ python3 step2.py
commit, then write the new copy            2,363,232 of 7,207,200 orders end wrong = 32.79%
delete, then commit                        5,388,096 of 7,207,200 orders end wrong = 74.76%
commit, then delete                        1,329,732 of 7,207,200 orders end wrong = 18.45%
the same, older never replaces newer         956,952 of 7,207,200 orders end wrong = 13.28%
the same, and a delete leaves its number           0 of 7,207,200 orders end wrong =  0.00%
```

- **The last line is the only zero.** A cache that refuses older versions still fails in 13 of 100 orders, as long as a delete wipes out the number as well. If the delete leaves its number behind, nothing gets past it.
- **These shares aren't probabilities.** In real life the steps of one reader follow each other within 2 ms, and most orders never happen. The program tells you *whether* a way can fail, and [lag.py](lag.py) tells you how often.

<a id="by-34"></a>
## `BY-34` Cache with Tags
<!-- Build Your Own |  | One purge, 37 copies, and the list that nobody tagged -->
The lazy way from [Purge: Search or Compare](#tg-26): each tag has a number, and each copy notes the numbers of its tags. A purge adds one. Then every copy with the old number is void, however many there are.

```python
"""A cache with tags: one purge makes every copy with this tag invalid."""

class TagCache:
    def __init__(self):
        self.copies, self.number = {}, {}        # key -> (value, tag numbers), tag -> its number

    def numbers(self, tags):
        return {t: self.number.get(t, 0) for t in tags}

    def get(self, key):
        value, noted = self.copies.get(key, (None, None))
        if noted is None or noted != self.numbers(noted):
            return None                          # nothing there, or a tag has moved on
        return value

    def put(self, key, value, noted):            # noted: the numbers from BEFORE the database was asked
        self.copies[key] = (value, noted)

    def purge(self, tag):
        self.number[tag] = self.number.get(tag, 0) + 1

def fill(cache, prices, list_tag):
    for n in range(37):                          # 37 fragments that show the red shoe
        cache.put(f"fragment:{n}", f"red shoe {prices[88121]}", cache.numbers(["product:88121"]))
    cheap = sorted(p for p in prices if prices[p] < 50)
    cache.put("list:under-50", cheap, cache.numbers([f"product:{p}" for p in cheap] + list_tag))

def change(list_tag):
    prices, cache = {88121: 59, 88200: 45}, TagCache()
    fill(cache, prices, list_tag)
    prices[88121] = 49
    for tag in ["product:88121"] + list_tag: cache.purge(tag)
    old = sum(cache.get(f"fragment:{n}") is not None for n in range(37))
    print(f"list tagged with {'its products and ' + list_tag[0] if list_tag else 'its products':32} "
          f"old fragments: {old}   list under 50: {cache.get('list:under-50')}")

if __name__ == "__main__":
    change([])
    change(["list:shoes"])
```

```text
$ python3 step3.py
list tagged with its products                     old fragments: 0   list under 50: [88200]
list tagged with its products and list:shoes      old fragments: 0   list under 50: None
```

In the first line all 37 fragments are gone, but the list "under 50" still says `[88200]`, and the red shoe is missing from it. It's the airport poster. The second line has the tag `list:shoes`, and the list is empty until somebody loads it again.

<a id="by-35"></a>
## `BY-35` Deletes That Follow the Log
<!-- Build Your Own |  | A trigger, a position, and a follower that dies on the way -->
SQLite is part of Python, so the next database is real. A *trigger*, a rule inside the database, writes a line into the table `log` for each new price, in the same commit. The follower has only its saved position.

```python
"""Deletes that follow the log: 1,000 price changes, and a follower that dies in the middle."""
import sqlite3, sys

def shop():
    db = sqlite3.connect(":memory:")
    db.executescript("""
        CREATE TABLE product (id INTEGER PRIMARY KEY, price INTEGER);
        CREATE TABLE log (position INTEGER PRIMARY KEY, id INTEGER);
        CREATE TABLE follower (position INTEGER);
        INSERT INTO follower VALUES (0);
        CREATE TRIGGER note AFTER UPDATE OF price ON product
            BEGIN INSERT INTO log (id) VALUES (new.id); END;""")
    db.executemany("INSERT INTO product VALUES (?, 59)", [(i,) for i in range(1, 1001)])
    db.commit()
    return db, {i: 59 for i in range(1, 1001)}

def follow(db, cache, die_after=None, batch=100):
    """Delete, then save the position. Whoever dies in between does the batch once more."""
    done = 0
    while True:
        at = db.execute("SELECT position FROM follower").fetchone()[0]
        rows = db.execute("SELECT position, id FROM log WHERE position > ? ORDER BY position LIMIT ?", (at, batch)).fetchall()
        if not rows: return done
        for position, id in rows:
            cache.pop(id, None)
            done += 1
            if done == die_after: return done
        db.execute("UPDATE follower SET position = ?", (rows[-1][0],))
        db.commit()

def wrong(db, cache):
    return sum(cache.get(id, price) != price for id, price in db.execute("SELECT * FROM product"))

if __name__ == "__main__":
    db, cache = shop()
    for id in range(1, 901):                                              # the shop's own program
        db.execute("UPDATE product SET price = 49 WHERE id = ?", (id,)); db.commit()
        if id % 1000 != 500: cache.pop(id, None)                          # its delete no. 500 is lost
    db.execute("UPDATE product SET price = 49 WHERE id > 900"); db.commit()   # somebody types SQL by hand
    print("the program deletes:       ", wrong(db, cache), "wrong copies")
    db2, cache = shop()
    db.backup(db2)
    first = follow(db2, cache, die_after=250)
    print("the follower dies after:   ", first, "deletes, position", db2.execute("SELECT position FROM follower").fetchone()[0], "is saved,", wrong(db2, cache), "still wrong")
    second = follow(db2, cache)
    print("the next follower does:    ", second, "deletes,", first + second - 1000, "of them a second time,", wrong(db2, cache), "wrong copies")
```

```text
$ python3 step4.py
the program deletes:        101 wrong copies
the follower dies after:    250 deletes, position 200 is saved, 750 still wrong
the next follower does:     800 deletes, 50 of them a second time, 0 wrong copies
```

The program's own deletes leave 101 wrong copies: the one that was lost, and the 100 that somebody changed by hand. The follower dies in the middle of its third batch of 100, when position 200 is saved. Its successor begins there, does 50 deletes a second time, and ends with none wrong.

<a id="by-36"></a>
## `BY-36` Break It
<!-- Build Your Own |  | One delete in a thousand disappears, for sixty days -->
Now the messages get lost, and no log helps. The shop is small: 100,000 copies and 20,000 deletes a day. One in 1,000 disappears, so 20 a day.

```python
"""Break it: one delete in 1,000 gets lost, for 60 days. Who notices?"""
import random

KEYS, DELETES, LOST, DAYS, LOOKS = 100_000, 20_000, 1 / 1000, 60, 1_000

def run(expiry):
    """Time in days. expiry = life of a copy, or None. A copy that ends is made again at once."""
    rng = random.Random(81)
    made = [-rng.random() * (expiry or 1) for _ in range(KEYS)]
    wrong, seen, lost, found_after, found_random = {}, [], 0, 0, 0      # wrong: key -> when it ends
    for n in range(DELETES * DAYS):
        now, key = n / DELETES, rng.randrange(KEYS)
        if rng.random() < LOST:
            lost += 1
            wrong[key] = now + expiry - (now - made[key]) % expiry if expiry else float("inf")
        else:
            wrong.pop(key, None)
            made[key] = now
        if n % (DELETES // LOOKS) == 0:                                 # 1,000 looks a day, two ways
            found_after += wrong.get(key, 0) > now                      # at a key that was just deleted
            found_random += wrong.get(rng.randrange(KEYS), 0) > now     # at any key
        if n % DELETES == DELETES - 1:
            seen.append(sum(end > now for end in wrong.values()))
    return lost, seen, found_after, found_random

if __name__ == "__main__":
    for expiry in (None, 1):
        lost, seen, after, anywhere = run(expiry)
        print(f"expiry {'1 day' if expiry else 'none'}: {lost:,} deletes lost, mean of the last 30 days {sum(seen[30:]) / 30:.1f} wrong copies")
        print(f"    1,000 looks a day find {after} at keys just deleted, {anywhere} at random keys")
    print(f"by hand with 1 day: {DELETES:,} x {LOST} x 1 / 2 = {DELETES * LOST / 2:.0f}")
```

```text
$ python3 step5.py
expiry none: 1,219 deletes lost, mean of the last 30 days 101.6 wrong copies
    1,000 looks a day find 53 at keys just deleted, 67 at random keys
expiry 1 day: 1,219 deletes lost, mean of the last 30 days 9.8 wrong copies
    1,000 looks a day find 53 at keys just deleted, 8 at random keys
by hand with 1 day: 20,000 x 0.001 x 1 / 2 = 10
```

![Wrong copies over 60 days. Without an expiry they climb to about 100 within two weeks and stay there. With an expiry of one day they stay around 10](./figures/pile.svg)
*Figure 23: Without an end the pile grows until new changes repair as many as get lost. Computed by step5.py.*

- **Why 100?** Each copy is changed about every 5 days, and that change repairs it. So 20 new mistakes a day × 5 days. A product that's never changed again would stay wrong.
- **The formula gives 10 for an expiry of a day**, and the run comes close to it.
- **Where to look.** With the same 1,000 looks a day, the ones at keys that were just deleted find the same number either way: one in 1,000 deletes is lost, so about 60 in 60 days. Random looks find many only after the mistakes have piled up. With an expiry only about 10 of 100,000 copies are wrong, so 60,000 random looks should find 6, a tenth of the 60. (The run had 8 and 53.) The factor depends on how many copies are deleted in a life: here a fifth of them, at Maré about all. There a random look finds more than half as much, only hours later.

<a id="by-37"></a>
## `BY-37` Exercises
<!-- Build Your Own |  | Five questions, from one sum to a bug that hides in the order of two lines -->
The programs for the answers 1, 3 and 4 go into one file, `answers.py`. It begins and ends like this, and the answers stand in between:

```python
"""Answers to the exercises that have a program. Run: python3 answers.py 1"""
import sys
import step1, step3, step4
```

```python
if __name__ == "__main__":
    globals()["answer" + sys.argv[1]]()
```

**1.** Somebody proposes to delete twice, before *and* after the commit, "to be safe". Is that better than one delete after it? Use `orders` and `play` from step 1.

<details><summary>Answer</summary>

```python
def answer1():
    """Delete before AND after the commit."""
    for writer in (["commit", "delete"], ["delete", "commit"], ["delete", "commit", "delete"]):
        for copy in (59, None):
            ends = [step1.play(o, copy) for o in step1.orders(writer, step1.READER)]
            print(f"{', '.join(writer):24} {'old copy there' if copy else 'no copy yet':15} {ends.count(False)} of {len(ends)} wrong")
```

```text
$ python3 answers.py 1
commit, delete           old copy there  0 of 10 wrong
commit, delete           no copy yet     1 of 10 wrong
delete, commit           old copy there  2 of 10 wrong
delete, commit           no copy yet     6 of 10 wrong
delete, commit, delete   old copy there  1 of 20 wrong
delete, commit, delete   no copy yet     3 of 20 wrong
```

No. With one delete after the commit, 1 of 20 orders is wrong, and with two it's 4 of 40, which is twice the share. The early delete does nothing useful. It only makes a reader miss, and sends it to the old price. (A second delete some time *after* the commit is another matter: it removes what late readers have stored.)
</details>

**2.** Maré's deletes get worse, and now one in 100,000 is lost. At most 50 wrong copies are allowed at any moment. How long may a copy live, and can the database carry it?

<details><summary>Answer</summary>

wrong = deletes × lost × life ÷ 2, so life = 2 × 50 ÷ (480 × 0.00001) = 20,833 s, or 5.8 hours. The table in [Expiry as Safety Net](#pa-07) gives 1,765 loads a second for 6 hours, so it's a little more than that. With at most 480 for the deletes that's about 2,300 of 12,000. The database can carry it.
</details>

**3.** In step 4 the follower deletes first and saves its position afterwards. Turn the two around and let it die after 250 deletes. What's left?

<details><summary>Answer</summary>

```python
def answer3():
    """The follower saves its position first and deletes afterwards. It dies after 250 deletes."""
    db, cache = step4.shop()
    db.execute("UPDATE product SET price = 49"); db.commit()
    done = 0
    for run in range(2):
        while True:
            at = db.execute("SELECT position FROM follower").fetchone()[0]
            rows = db.execute("SELECT position, id FROM log WHERE position > ? ORDER BY position LIMIT 100", (at,)).fetchall()
            if not rows: break
            db.execute("UPDATE follower SET position = ?", (rows[-1][0],)); db.commit()
            for position, id in rows[:50] if run == 0 and done == 200 else rows:
                cache.pop(id, None); done += 1
            if run == 0 and done == 250: break
    print(done, "deletes done,", step4.wrong(db, cache), "copies stay wrong")

```

```text
$ python3 answers.py 3
950 deletes done, 50 copies stay wrong
```

Position 300 was saved before the deletes 251 to 300 were done. The successor begins at 301, and 50 copies stay wrong until they expire. "Do it, then note it" repeats work. "Note it, then do it" loses it.
</details>

**4.** `put` in step 3 wants the tag numbers from *before* the database was asked. What happens if a loader fetches them afterwards?

<details><summary>Answer</summary>

```python
def answer4():
    """When does a loader note the numbers of the tags: before or after it asks the database?"""
    for early in (True, False):
        price, cache = 59, step3.TagCache()
        if early: noted = cache.numbers(["product:88121"])
        value = price                                         # the loader reads 59
        price = 49; cache.purge("product:88121")              # change and purge fall in between
        if not early: noted = cache.numbers(["product:88121"])
        cache.put("card", value, noted)
        print(f"numbers noted {'before' if early else 'after'} the query: the cache answers {cache.get('card')}, the price is {price}")
```

```text
$ python3 answers.py 4
numbers noted before the query: the cache answers None, the price is 49
numbers noted after the query: the cache answers 59, the price is 49
```

The loader has read 59, then the price changes and the tag's number goes up. Whoever notes the number now puts the new number on the old price, and the copy looks valid. It's the same mistake as in [Meta's case](#rc-30): a version that wasn't read together with its content.

"Before" helps only if the database is up to date. A loader in Virginia that starts after the purge notes the new number, reads 59 from a replica that's behind, and stores an old price that looks valid.
</details>

**5.** The log follower stands still for 10 minutes, and then for 24 hours. How many copies are wrong in each case, at most?

<details><summary>Answer</summary>

After 10 minutes: 480 × 600 = 288,000. After 24 hours the formula of the lost deletes applies, with a loss of 100 %: 480 × 1 × 86,400 ÷ 2 = 20.7 million, half of all copies. From then on the number doesn't grow any more, because as many copies expire as become wrong. That's the state of a shop with "expiry only". Many keys change more than once in that time, so the real number is smaller: 15.1 million if the changes are spread evenly (**calc**).
</details>

The page's other programs are [model.py](model.py) for the sums of Level 2, which needs the package numpy (`pip install numpy`), [lag.py](lag.py) for the two regions, and [log.py](log.py), which needs PostgreSQL 17.

# Reference
What people get wrong, all formulas in one place, and the sources.

<a id="rf-38"></a>
## `RF-38` What People Get Wrong
<!-- Reference | Look it up | Eight beliefs, and what this page found -->
| Belief | What's true |
|---|---|
| "We delete after the commit, so the cache is right." | It's right in most orders. A reader who carries the old value, or a replica that's behind, puts it back ([Price Change in Two Regions](#rg-16)) |
| "Deleting twice is safer." | Before *and* after the commit is worse than only after ([exercise 1](#by-37)) |
| "Our messages are reliable, so there are no stale copies." | At Maré the race makes 27 times as many as the loss ([Lag against Wrong Copies](#rg-17)) |
| "A version in the value solves it." | Only if something remembers the number when the copy is gone ([the second program](#by-33)) |
| "`updated_at` is a version." | It can go backwards between two commits ([Version Sources](#vs-23)) |
| "The expiry protects us." | It bounds the time. It doesn't say that something is wrong, and it doesn't renew a copy whose source is broken ([Cloudflare](#rc-31)) |
| "Tag each copy with the rows that it shows." | A list also depends on rows that it doesn't show ([List & Query Results](#dt-13)) |
| "The hit ratio is 99 %, so the cache is healthy." | A stale copy is a perfect hit. Only a comparison finds it ([Consistency Monitoring](#ms-29)) |

"There are only two hard things in computer science: cache invalidation and naming things." The sentence is Phil Karlton's. [[16]](#r16) Version in the key makes a nice joke of it: it solves the first with the second.

<a id="rf-39"></a>
## `RF-39` Formulas & Glossary
<!-- Reference |  | Six sums and the words of all levels -->
| Question | Formula | At Maré |
|---|---|---|
| Lost deletes a day | deletes/s × share lost × 86,400 | 480 × 10⁻⁶ × 86,400 = 41 |
| Wrong copies at any moment, at most | deletes/s × share lost × life ÷ 2 | 21 |
| Wrong answers of one lost delete | reads/s × life ÷ 2 | 108 on average, 26.8 M for the hottest |
| Chance that a lagging replica brings the old value back | 1 - e^(-reads/s × (lag - arrival of the delete - 1 ms)) | 76 % for 10 reads/s and 200 ms |
| Messages of a broadcast | deletes/s × processes | 480 × 40 = 19,200/s |
| Wrong copies while the follower stands still | deletes/s × seconds, at most | 288,000 after 10 minutes |

| Term | Means |
|---|---|
| **At least once** | a message is repeated until it's confirmed, so it can come twice |
| **At most once** | a message is sent once and can get lost |
| **Broadcast** | a message to everybody, whether it concerns them or not |
| **Fragment** | a finished piece of a page, stored under one key |
| **Lag** | how far a replica is behind its primary |
| **Lazy purge** | nothing is deleted, each read compares the copy with the last purge |
| **Log follower** | a program that reads the database's log and acts on each change |
| **LSN** | log sequence number, a position in PostgreSQL's log |
| **Marker** | a note in place of a copy: something newer is coming, ask the primary |
| **Namespace version** | a number inside many keys. Raising it forgets them all |
| **Purge** | an invalidation by tag or address in a cache in the network |
| **Slot** | the database's bookmark for one reader of its log |
| **Stale** | was right once, isn't any more |
| **TTL** | time to live, the life of a copy |

<a id="rf-40"></a>
## `RF-40` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Meta, "Cache made consistent", 8 June 2022 [link](https://engineering.fb.com/2022/06/08/core-infra/cache-made-consistent/) | `read` |
| <a id="r2"></a>2 | Nishtala et al., "Scaling Memcache at Facebook", NSDI 2013 [link](https://www.usenix.org/system/files/conference/nsdi13/nsdi13-final170_update.pdf) | `read` |
| <a id="r3"></a>3 | Cloudflare, "Purge cache by cache-tags" and the API page "Purge Cached Content", December 2026 [link](https://developers.cloudflare.com/cache/how-to/purge-cache/purge-by-tags/) | `read` |
| <a id="r4"></a>4 | Fastly, "Working with surrogate keys" [link](https://www.fastly.com/documentation/guides/full-site-delivery/purging/working-with-surrogate-keys/), and "Purging" in the API reference [link](https://www.fastly.com/documentation/reference/api/purging/), and "Serving stale content" [link](https://www.fastly.com/documentation/guides/full-site-delivery/performance/serving-stale-content/), December 2026 | `read` |
| <a id="r5"></a>5 | PostgreSQL 17, "Logical Decoding Concepts" [link](https://www.postgresql.org/docs/17/logicaldecoding-explanation.html) | `read` |
| <a id="r6"></a>6 | PostgreSQL 17, "Date/Time Functions" [link](https://www.postgresql.org/docs/17/functions-datetime.html) and "System Administration Functions" [link](https://www.postgresql.org/docs/17/functions-admin.html) | `read` |
| <a id="r7"></a>7 | PostgreSQL 17, "Replication" settings [link](https://www.postgresql.org/docs/17/runtime-config-replication.html) | `read` |
| <a id="r8"></a>8 | Redis, "Pub/Sub", December 2026 [link](https://redis.io/docs/latest/develop/pubsub/) | `read` |
| <a id="r9"></a>9 | RFC 8246, "HTTP Immutable Responses", 2017 [link](https://www.rfc-editor.org/rfc/rfc8246.txt) | `read` |
| <a id="r10"></a>10 | Cloudflare, "Instant Purge: invalidating cached content in under 150ms", 24 September 2024 [link](https://blog.cloudflare.com/instant-purge/) | `read` |
| <a id="r11"></a>11 | Australian Hydrographic Office, "Chart and Publication Maintenance Handbook" (AHP24), 2026 [link](https://www.hydro.gov.au/sites/default/files/2026-08/Chart%20and%20Publication%20Maintenance%20Handbook%20%28AHP24%29.pdf) | `read` |
| <a id="r12"></a>12 | Redis, "Client-side caching reference", December 2026 [link](https://redis.io/docs/latest/develop/reference/client-side-caching/) | `read` |
| <a id="r13"></a>13 | Redis 8.4.0, `redis.conf` [link](https://raw.githubusercontent.com/redis/redis/8.4.0/redis.conf) | `read` |
| <a id="r14"></a>14 | Cloudflare, "1.1.1.1 lookup failures on October 4, 2023" [link](https://blog.cloudflare.com/1-1-1-1-lookup-failures-on-october-4th-2023/) | `read` |
| <a id="r15"></a>15 | Amazon Web Services, "Summary of the Amazon DynamoDB Service Disruption in the Northern Virginia (US-EAST-1) Region" [link](https://aws.amazon.com/message/101925/) | `read` |
| <a id="r16"></a>16 | Martin Fowler, "Two Hard Things", 2009 [link](https://martinfowler.com/bliki/TwoHardThings.html) | `read` |
