<!-- AD-08.27 | deep | M -->
# Eventual Consistency
`AD-08.27` [Distributed Systems](../../README.md) › Replica Consistency › BASE · about 62 minutes

Big services keep every piece of data several times, on several computers. Many of them say "saved" as soon as one copy has the change, and the others get it later. **Eventual consistency** is the promise that they all get it in the end. This page shows how little that promise contains, how long "later" is in milliseconds and in days, and which rules a program needs so that its copies become equal at all. After this page you can compute the chance of an old answer, choose per request whether you can live with it, and explain why a deleted row came back.

The mean part: most of the time the copies are equal within a blink. So nobody plans for the day on which it takes a week.

**Needs**: [CAP Theorem](../../fundamental-limits/cap-theorem/README.md) for the reason why anybody accepts this. **Leads to**: [Read Repair & Anti-Entropy](../../replication-mechanics/read-repair-anti-entropy/README.md), [Conflict-Free Replicated Data Types (CRDTs)](../../conflict-handling/conflict-free-replicated-data-types/README.md), [Quorums (R + W > N)](../../replication-mechanics/quorums/README.md), [Bounded Staleness](../../consistency-models/bounded-staleness/README.md), [Basically Available](../basically-available/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <tr><td colspan="4" align="left"><b>Level 1: The idea</b> · You've never heard of it · about 12 minutes</td></tr>
    <!-- The Idea -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>The Idea</h3>
    <h8>A scene</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Lemon in the Dumplings</a></td><td>How one change wanders through four books</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Backward in Time</a></td><td>What a guest sees who eats at two tables</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Two Eggs or Four</a></td><td>Why copying needs a rule</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">The Recipe That Came Back</a></td><td>Why a torn-out page isn't gone</td></tr>
    <tr><td nowrap><code>ID-05</code></td><td><a href="#id-05">Who Brings the Dessert?</a></td><td>The rule that no comparing can keep</td></tr>
    <tr><td nowrap><code>ID-06</code></td><td><a href="#id-06">From Cookbook to Computer</a></td><td>The same custom, a hundred million times faster</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 10 minutes</td></tr>
    <!-- The Promise -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>The Promise</h3>
    <h8>What it says and what it doesn't</h8></td>
    <td nowrap><code>CO-07</code></td><td><a href="#co-07">Guarantee & Non-Guarantees</a></td><td>Why it says nothing about order, time or what you read meanwhile</td></tr>
    <tr><td nowrap><code>CO-08</code></td><td><a href="#co-08">Client-Visible Anomalies</a></td><td>Going back, missing writes and half a change, by symptom</td></tr>
    <tr><td nowrap><code>CO-09</code></td><td><a href="#co-09">Choosing per Request</a></td><td>When an old answer is fine, what it saves, and where to switch it off</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 29 minutes</td></tr>
    <!-- The Window -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>The Window</h3>
    <h8>From 80 ms to a week</h8></td>
    <td nowrap><code>WI-10</code></td><td><a href="#wi-10">Inconsistency Window</a></td><td>What each copy answers between the write and the last update</td></tr>
    <tr><td nowrap><code>WI-11</code></td><td><a href="#wi-11">Stale Read Probability</a></td><td>The chance of an old answer 1, 10 and 100 ms after the write</td></tr>
    <tr><td nowrap><code>WI-12</code></td><td><a href="#wi-12">Window Under Failures</a></td><td>Cut-off copies, hints and repair, from 80 ms to days</td></tr>
    <!-- Merging -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Merging</h3>
    <h8>How copies become equal</h8></td>
    <td nowrap><code>MR-13</code></td><td><a href="#mr-13">Merge Rules & Strong Eventual Consistency</a></td><td>Why delivery alone doesn't make copies equal, and what does</td></tr>
    <tr><td nowrap><code>MR-14</code></td><td><a href="#mr-14">Two Copies Compare</a></td><td>The messages of a repair, whole, with their bytes</td></tr>
    <tr><td nowrap><code>MR-15</code></td><td><a href="#mr-15">Tombstones & the Return of the Deleted</a></td><td>Why a delete is a write, how long it has to be kept, and what comes back</td></tr>
    <!-- Rules That Need a Call -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Rules That Need a Call</h3>
    <h8>Which rules survive the copies</h8></td>
    <td nowrap><code>AP-16</code></td><td><a href="#ap-16">Invariant Confluence</a></td><td>How to tell which rules hold without coordination</td></tr>
    <tr><td nowrap><code>AP-17</code></td><td><a href="#ap-17">Compensating Actions</a></td><td>When an apology is cheaper than a call, with the last teapot</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>What it did to people</h8></td>
    <td nowrap><code>RC-18</code></td><td><a href="#rc-18">Amazon S3, 2006 to 2020</a></td><td>What 14 years of old lists did to data tools, and what changed</td></tr>
    <tr><td nowrap><code>RC-19</code></td><td><a href="#rc-19">Discord's Messages Without an Author, 2017</a></td><td>One edit and one delete at the same time make half a row</td></tr>
    <tr><td nowrap><code>RC-20</code></td><td><a href="#rc-20">Amazon's Shopping Cart, 2007</a></td><td>How often copies really disagreed, and a sum that doesn't add up</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 8 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>From a copy to a tombstone</h8></td>
    <td nowrap><code>BY-21</code></td><td><a href="#by-21">Four Books in Five Steps</a></td><td>Which rule makes copies equal, tried in all 46,080 orders</td></tr>
    <tr><td nowrap><code>BY-22</code></td><td><a href="#by-22">Break It: Two Desserts</a></td><td>Copies that agree perfectly on something wrong</td></tr>
    <tr><td nowrap><code>BY-23</code></td><td><a href="#by-23">Exercises</a></td><td>A tie, a counter and a guest with a good memory</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 3 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>To look up</h8></td>
    <td nowrap><code>RF-24</code></td><td><a href="#rf-24">What People Get Wrong</a></td><td>Sentences that sound right, and what's true</td></tr>
    <tr><td nowrap><code>RF-25</code></td><td><a href="#rf-25">Formulas</a></td><td>The sums of this page in one place</td></tr>
    <tr><td nowrap><code>RF-26</code></td><td><a href="#rf-26">Glossary</a></td><td>Terms with an image from the kitchen</td></tr>
    <tr><td nowrap><code>RF-27</code></td><td><a href="#rf-27">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
Four sisters, four kitchens and one grandmother. No computer needed.

<a id="id-01"></a>
## `ID-01` Lemon in the Dumplings
<!-- The Idea | A scene | How one change wanders through four books -->
Alma, Berit, Corinna and Dagny live in four towns. When their grandmother died, each of them got a copy of her cookbook. The four books were the same, word for word.

![An old handwritten recipe book lies open on a blue and white checked cloth. Both pages are full of dark handwriting, and some digits are written over others](./figures/cookbook.jpg)
*Figure 1: A real recipe book in a town museum, open at a bitter liquor and an imitation rum of 1894. On the right page some digits are written over others, and nothing says who did that or when. Photo: Reinhold Möller Ermell, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:Hellingen_Museum_Rezeptbuch-20250914-RM-160526.jpg). Scaled down.*

They have a custom. Whoever finds something better writes it into her own book and goes on cooking. She doesn't phone anybody about it. But when two of them meet, they lay their books side by side, and each copies what the other one has.

On Easter Sunday Alma puts lemon into the dumplings. It's wonderful. She writes "add lemon" next to the recipe.

![Four pictures. On April 5 Alma writes add lemon. On April 12 Berit copies it at Alma's. On May 17 Corinna copies it at Berit's. On July 26 Dagny copies it at Alma's](./figures/lemon.svg)
*Figure 2: Nobody sent the lemon anywhere. It went along whenever two sisters happened to meet.*

A week later Berit has the lemon, in May Corinna, and at the end of July Dagny. Now the four books are equal again.

What did the custom promise? Only this: **if they go on meeting, every change gets into every book one day.** Which day, nobody can say. And on July 26 no bell rings. Dagny doesn't know that hers was the last book.

<a id="id-02"></a>
## `ID-02` Backward in Time
<!-- The Idea |  | What a guest sees who eats at two tables -->
Tilda is Corinna's daughter, and she loves dumplings. On May 3 she eats at Aunt Berit's, on May 10 at Aunt Dagny's.

![Two pictures. On May 3 Tilda eats at Berit's, and the dumplings have lemon. On May 10 she eats at Dagny's, and they have none. She asks: where did the lemon go?](./figures/tilda.svg)
*Figure 3: Nobody made a mistake. For Tilda the lemon was there, and then it wasn't.*

For her, time ran backward. No sister took the lemon out again. She only asked a newer book first and an older one second.

It gets stranger. If she tells Aunt Dagny "but you all cook with lemon now", Dagny looks into her book and says no. Both are right, each by her own book.

<a id="id-03"></a>
## `ID-03` Two Eggs or Four
<!-- The Idea |  | Why copying needs a rule -->
A new line is easy: who doesn't have it copies it. A changed line isn't, as the sisters had found out the year before. The old recipe says "3 eggs". On April 12 of that year Berit crosses that out and writes 2. A week later Dagny, who knows nothing of it, writes 4.

Now two books that meet have different things on the same line. Who gives in? The sisters try politeness: **the guest writes what the host has.**

![Three pictures. Dagny with 4 visits Berit and writes 2. Berit with 2 visits Alma and writes 3. Dagny visits Corinna and writes 3. All four books say 3 eggs again](./figures/eggs.svg)
*Figure 4: Three polite visits, and both changes are gone from all four books.*

Had they visited each other in another order, all books would say 2, or all would say 4, or they would still differ. The rule lets chance decide.

So they agree on a better one. Next to each change goes its date and a name. **The later date wins, whoever is the guest.** If the dates are the same, the name that comes later in the alphabet wins.

![Two pictures. Dagny has 4 eggs, April 19. Berit has 2 eggs, April 12. They compare the dates, and Berit writes 4 eggs, April 19, Dagny](./figures/dates.svg)
*Figure 5: Now it doesn't matter who visits whom, and in which order. Each pair of books comes to the same result.*

This rule has a price, too. Berit's 2 is gone, and nobody asked her. The rule doesn't know which number of eggs is better. It only makes sure that all four books say the same.

<a id="id-04"></a>
## `ID-04` The Recipe That Came Back
<!-- The Idea |  | Why a torn-out page isn't gone -->
Back in the year of the lemon. Berit can't stand the eel in aspic. She tears the page out. Then she meets Alma.

![Three pictures. Berit tears out the page with the eel in aspic. She and Alma lay their books side by side, and Berit has no such page. She copies it, and the aspic is back in her book](./figures/aspic.svg)
*Figure 6: A missing page looks exactly like a page that she never had.*

The custom says: copy what the other one has and you don't. So the aspic comes back, and it'll do so each time.

Berit has to leave the page in and write on it: "gone, April 12, Berit". That's a change with a date like any other. It wanders from book to book, and it wins against the old recipe.

![Two pictures. Berit writes gone, April 12, on the page. At the meeting Alma copies the word gone, and the aspic is out of both books](./figures/gone.svg)
*Figure 7: To get rid of something, she has to write something.*

One day the book is full of pages that say "gone", and somebody wants to throw them out. She'd better be sure that all four sisters have seen them.

<a id="id-05"></a>
## `ID-05` Who Brings the Dessert?
<!-- The Idea |  | The rule that no comparing can keep -->
On July 26 all four will meet at Alma's. The rule: only one of them brings the dessert, the others bring real food. On July 1 Berit looks into her book, sees no name for the dessert, and writes hers. On July 2 Dagny looks into her own book, sees no name either, and writes hers.

![Three pictures. On July 1 Berit writes her name for the dessert. On July 2 Dagny writes hers into her own book. On July 26 all four books say Dagny, and two cakes stand on the table](./figures/dessert.svg)
*Figure 8: The rule of the later date does its work, and it doesn't help.*

On the day of the party they lay the books side by side. By the rule of the later date it says "Dagny" everywhere. The books agree perfectly, and there are two cakes on the table.

Comparing books afterward is too late here. For this one question somebody has to **phone all the others first**, and each of them has to write the name down at once, so that she says no to the next caller.

![Two pictures. On July 1 Berit phones Alma, Corinna and Dagny, and each writes down that Berit brings the dessert. On July 2 Dagny sees the note and makes a salad](./figures/call.svg)
*Figure 9: The difference is the order: first everybody knows, then somebody bakes.*

That has its price as well: if one of them doesn't pick up, Berit can't be sure, and nobody bakes.

So the sisters sort their questions. Lemon, eggs, aspic: write now, compare later. Dessert: phone first.

<a id="id-06"></a>
## `ID-06` From Cookbook to Computer
<!-- The Idea |  | The same custom, a hundred million times faster -->
You put milk into your shopping cart on the phone. The shop keeps your cart four times, on four computers, so that nothing is lost when one breaks and so that any of them can answer you. The first computer writes the milk down and says "added". It doesn't wait for the other three. That's Alma, writing into her own book.

Then you open the same cart on your laptop. This time another computer answers, one that hasn't heard of the milk. You see a cart without milk, you wonder, you look again, and there it is. That was Tilda at Aunt Dagny's.

Why doesn't the first computer wait for all the others? Because then you'd wait for the slowest of the four each time. And on the day when one of them is broken, you couldn't put anything into your cart at all.

| Word | In the kitchen | In plain words |
|---|---|---|
| **Copy** | one of the four books | one of several computers that keep the same data |
| **Write** | "add lemon" | a change that one copy has noted down |
| **Read** | Tilda sits down and eats | a question that one copy answers from what it has |
| **Merge** | two books side by side | two copies compare and take over what's newer |
| **Version** | the date and the name on a line | what tells the copies which change is the later one |
| **Window** | from Easter Sunday to July 26 | the time during which some copy is still old |
| **Eventual consistency** | "one day all books are the same" | the promise that every change reaches every copy at some time, and that they're equal then |
| **Coordination** | the phone call about the dessert | asking the others before you act |

**Where the picture stops being true.** The sisters wait until they happen to meet. A computer sends each change to the others at once, and the comparing side by side is only the safety net for what got lost on the way. So the window is usually a fraction of a second. And the sisters could cook both versions and find out which number of eggs is better. Many stores only look at the dates. Others notice that neither writer knew of the other one's change, keep both, and leave the choice to somebody else.

**Where you've met it.** You delete a photo on the phone, and the tablet still shows it for a moment. A friend sees 41 likes under a picture and you see 43. A website has moved, and some people reach the new one while others still land on the old one.

**In one breath**: a service keeps several copies and says "saved" when one of them has your change, because waiting for all would be slow, and impossible when one is broken. The others get it later, usually at once, now and then after days, and until then you may see something old. When no more changes come and all have arrived, the copies are equal, and that's the only thing it promises.

How long is "later", and what can go wrong until then?

# Level 2: How it works
The cookbook is a shopping cart now, `cart 42`. Alma's book is copy A, Berit's is B, Corinna's C and Dagny's D. The lemon is a line "milk: 1". A week of the sisters is 5 thousandths of a second here: Berit's one week is 5, Corinna's six are 30, and Dagny's sixteen are 80.

These words come up from here on:

- A **server** is a computer that answers others over a network. A **store** is a group of servers that keep data together. Each copy lies on a server of its own.
- **ms** is a thousandth of a second, **µs** a thousandth of that.
- A copy is also called a **replica**. **N** is how many there are of each piece of data, here 4.
- To **confirm** a write is to say "saved" to whoever sent it. **W** is how many copies must have the change before that happens, **R** is how many copies are asked for a read. Here both are 1.
- An answer without the newest confirmed change is **stale**: an old answer.
- A copy is **cut off** if it runs but can't reach the other copies.
- A **hint** is a note that a server keeps for a copy that it couldn't reach: "give this to D when it's back".
- **Repair**, or anti-entropy, is the comparing in the background: two copies look for differences and exchange them.
- A **tombstone** is the page that says "gone".
- A **cache** is a fast memory for answers that were asked for recently. It's one more copy, and it can be old too.
- **Cassandra** is a free program that many companies run as such a store on their own servers. **DynamoDB** is a store that Amazon rents out. **Amazon S3** is its store for files. All three come up as examples.

![A phone writes the milk to copy A, and A says yes. A sends it to B, C and D, which get it after 5, 30 and 80 ms. The laptop reads from D. A repair compares copies in the background](./figures/parts.svg)
*Figure 10: The phone is happy after one copy. Everything to the right of A happens behind its back.*

This is the way of one change, and of a read that comes too early:

1. The phone sends "milk: 1" for cart 42. One copy takes it, here A. It writes the line down with the time and its own name.
2. A confirms. On the phone it says "added".
3. A sends the change to B, C and D, to all three at once.
4. Each of them compares the change with what it has, line by line, and keeps the newer one.
5. If one can't be reached, A writes a hint and tries again later.
6. A read goes to any one copy and gets what this copy has. Nobody asks the others whether that's still true.
7. In the background, now and then, copies compare their data in pairs and exchange what differs. That's for all that got lost in steps 3 to 5.

## Reference store
| Parameter | Value | Origin |
|---|---|---|
| Copies of each cart | N = 4: A, B, C, D | set |
| Copies that confirm a write, copies asked by a read | W = 1, R = 1 | set |
| Milk is on A, B, C, D after | 0, 5, 30, 80 ms | set |
| Time until another copy has a change, in general | exponential, 40 ms on average | set |
| Writes, size of one | 50/s, 2 KB | set |
| Hints are written for a copy that has been away for at most | 3 h | Cassandra's default [[7]](#r7) |
| Tombstones are kept for | 10 days | Cassandra's default [[9]](#r9) |
| Repair | once a week | set |

**set** is a value chosen for this page, **calc** is computed here. "Exponential" means that most changes arrive soon and a few take much longer than the average. We take four copies because there are four sisters, and W = R = 1 because that shows the effect undiluted. Real stores mostly keep three. The neighbor page about [Quorums](../../replication-mechanics/quorums/README.md) has the same cart with 3 copies and W = R = 2, which closes most of the gap that this page is about.

<a id="co-07"></a>
## `CO-07` Guarantee & Non-Guarantees
<!-- The Promise | What it says and what it doesn't | Why it says nothing about order, time or what you read meanwhile -->
Alma's custom makes two promises. In the words of a store:

1. **Every change reaches every copy at some time.** For that, copies have to keep trying: with hints, and with a repair for what the hints missed.
2. **Copies that have the same changes are equal.** For that, they need a rule like "the later date wins".

Together: if nobody changes a piece of data any more, all reads will return the last value at some time. That's how Amazon's Werner Vogels wrote it down in 2008. [[1]](#r1) Both halves are needed. Sisters who meet every day but can't agree on the eggs keep promise 1 and break promise 2.

And this is what it doesn't say:

| You might expect | What's promised |
|---|---|
| after "added" everybody sees the milk | no. One copy has it, that's all that "added" means |
| after a second everybody sees it | no. There's no time limit in the promise |
| whoever has seen it once goes on seeing it | no. The next read may go to an older copy |
| changes arrive in the order in which they were made | no |
| no change is lost | no. Of two changes to one line, a rule may drop one on every copy |
| the copies tell when they're equal | no. No bell rings |

A **history** is a list of what was written and read. Which ones are allowed?

| History of cart 42 | Allowed? |
|---|---|
| milk written, read without milk, read with milk | yes |
| milk written, read with milk, read without, read with | yes. That's Tilda |
| milk written, three days later still a read without it | yes, as long as it comes one day |
| eggs 2 on B and 4 on D, both know both changes, nobody writes any more, and it stays like that for good | **no**. The only one in this table |

Look at the third row. However long you watch, a late copy could still become equal tomorrow. So no test that ends can prove that a store has broken the promise. Theory has two words for this. A promise that something bad never happens is called **safety**, and one bad moment is enough to prove it broken. A promise that something good happens at some time is called **liveness**, and there's always a tomorrow. Eventual consistency is pure liveness. [[2]](#r2) That's why nobody can build an application on the promise alone. You need numbers to it: how long is the window usually, how long at worst, and who raises the alarm when a copy stays behind.

<a id="co-08"></a>
## `CO-08` Client-Visible Anomalies
<!-- The Promise |  | Going back, missing writes and half a change, by symptom -->
Nobody writes to support "I saw a stale replica". They write "my address is wrong again". These are the usual complaints and what's behind them.

| What the user says | What happened | In the kitchen | What helps, and where it's explained |
|---|---|---|---|
| "I saved it, and it's gone" | the write went to A, the read to D | Alma writes the lemon at home and then cooks at Dagny's, from Dagny's book | everybody sees at least their own changes: [Read-Your-Writes](../../consistency-models/read-your-writes/README.md) |
| "It was there a second ago" | first read from B, second from D | Tilda | nobody gets an older answer than before: [Monotonic Reads](../../consistency-models/monotonic-reads/README.md) |
| "She answers a question that nobody asked" | the answer arrived before the question | Dagny hears "less of it!" and has never heard of the lemon | a copy shows an answer only when it has the question: [Causal Consistency](../../consistency-models/causal-consistency/README.md) |
| "Paid, but the cart is still full" | two pieces of data, one has arrived and one hasn't | the new dough is in the book, its baking time isn't | write both as one piece of data |
| "I deleted that weeks ago" | a copy without the tombstone came back | the aspic | [`MR-15`](#mr-15) |
| "It says 2, I had entered 4" | two changes to one line, the rule dropped one | the eggs | [`MR-13`](#mr-13) |

For the first two there's a cheap cure without any phone call, the same for both. The user's program remembers the newest version that it has seen or written, and sends it along. A copy that's older than that doesn't answer, and the program asks the next one. (Exercise 3 builds it.) A simpler form sends each user to the same copy every time. It works until this copy breaks or the user changes the device: then a new copy answers, and it may be behind.

<a id="co-09"></a>
## `CO-09` Choosing per Request
<!-- The Promise |  | When an old answer is fine, what it saves, and where to switch it off -->
The question isn't "is our database consistent?". It's "what happens if this one read is 80 ms old, or a day?".

| Data | An old answer means | Choose |
|---|---|---|
| likes, views, product text | nobody notices | eventual |
| cart, profile, settings | a puzzled user | eventual, plus "read your own writes" |
| last teapot in stock | sometimes sold twice | eventual with an apology, or ask first: [`AP-17`](#ap-17) |
| user name, coupon that's valid once | two owners | ask the others first, see the third trap below |
| "this employee may no longer log in" | a door stays open | ask first, and end the open sessions |

**What it saves.** Money, first. On the bill of Amazon's DynamoDB an eventual read costs half as much as one that's sure to see the newest value. [[4]](#r4)

Then time: whoever waits for fewer copies waits less. The alternative is to wait for so many that a read can't miss the newest write, for example to write to one copy and read all three. Bailis and others compared this with our setting, one copy for the write and one for the read, in a store at LinkedIn. The slowest requests got faster by 1.94 ms, which is more than half. The price: a read may be old, and only 1.85 ms after the write are 999 of 1,000 reads new. [[3]](#r3) The details and two more stores are in [`WI-11`](#wi-11).

**The same promise in products that you may use today:**

| System | What's eventual | What it says about the time |
|---|---|---|
| DynamoDB | reads, unless you ask for more. Reads of a global index always [[4]](#r4) | "after a short time" |
| Amazon S3 | files no longer, since 2020. Settings of a bucket, the top folder that holds them, still are [[5]](#r5) | wait 15 minutes after you turn on versioning for the first time |
| AWS IAM (who may do what) | every change [[6]](#r6) | none. It names delays between servers and between parts of the world, plus caches |
| Cassandra | as you choose, per request | hints up to 3 h, then until the next repair [[7]](#r7) |
| DNS (names of websites) | every change [[1]](#r1) | until the old answers in the caches expire |

**How to switch it.** `--consistent-read` tells DynamoDB to answer with the newest value. Both examples follow the manuals and weren't run for this page. In Cassandra's shell, `QUORUM` means more than half of the copies, so 3 of 4: the read waits for that many and takes the newest of their values.

```text
aws dynamodb get-item --table-name carts --key '{"id": {"S": "42"}}' --consistent-read

CONSISTENCY QUORUM;
SELECT line, qty FROM shop.cart_lines WHERE cart = 42;
```

Three traps. The first: `--consistent-read` isn't possible on a **global secondary index**, a second copy of the table that's sorted by another field. So a search by e-mail address stays eventual even if the read by id isn't. [[4]](#r4) The second: in Cassandra a `QUORUM` read is only sure to find changes that were also written with `QUORUM`. Then 3 copies have the change and 3 are asked, 3 + 3 = 6 is more than the 4 that exist, so at least one asked copy has it. With a write to one copy it's 1 + 3 = 4, and the three that are asked may be exactly the three that don't have it yet. The rule behind it, R + W > N, and where it still leaks, is in [Quorums](../../replication-mechanics/quorums/README.md).

The third: `QUORUM` doesn't make a name unique. Two people can both read "free" and then both write. For that, reading and writing have to be one step: `INSERT ... IF NOT EXISTS` in Cassandra, where a majority of the copies has to promise the name to one of the two before anything is written. That costs noticeably more time. [[14]](#r14)

We've said "80 ms" and "usually at once". Where do these times come from, and what turns them into days?

# Level 3: Under the hood
The same 80 ms in slow motion, then the chance of falling into them, then the days on which they become a week. After that the merge rules, with the real code and real messages.

![Tall black server racks side by side, filled from top to bottom with flat computers and blinking lights](./figures/racks.jpg)
*Figure 11: Servers of the Wikimedia Foundation. The copies of one cart lie in different racks, better in different buildings, so that one broken switch or fuse doesn't take them all. Each of the distances between them is a place where a change can wait. Photo: Victor Grigas, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0), [source](https://commons.wikimedia.org/wiki/File:Wikimedia_Foundation_Servers-8055_35.jpg). Scaled down.*

<a id="wi-10"></a>
## `WI-10` Inconsistency Window
<!-- The Window | From 80 ms to a week | What each copy answers between the write and the last update -->
Easter Sunday to July 26 is the window: it opens when Alma writes and closes when the last book has the lemon. For cart 42 it's 80 ms.

![Slow motion in seven steps. Copy A has the milk at 0 ms and confirms. B gets it at 5 ms, C at 30, D at 80. The laptop asks B at 20 ms and gets milk, asks D at 25 ms and gets none, asks D at 90 ms and gets milk](./figures/window.svg)
*Figure 12: The laptop asks twice within 5 ms and gets the newer answer first. Times from window.py.*

```text
$ python3 window.py
  ms  A  B  C  D  old copies  event
   0  +  -  -  -  3 of 4      A writes the milk and says yes to the phone
   5  +  +  -  -  2 of 4      B has it
  20  +  +  -  -  2 of 4      the laptop asks B -> milk
  25  +  +  -  -  2 of 4      the laptop asks D -> no milk
  30  +  +  +  -  1 of 4      C has it
  80  +  +  +  +  0 of 4      D has it
  90  +  +  +  +  0 of 4      the laptop asks D again -> milk
window: 80 ms. A reader who asks any copy at any moment in it gets the old cart in 35.9% of the cases
```

- **0 ms**: A has written the milk and confirmed. Three of four copies are old, and the phone already says "added".
- **5 ms**: B has it. The three messages left A together, but D's lies in a queue behind others.
- **20 and 25 ms**: Tilda's two dinners. The laptop's first question lands on B, its second one on D.
- **30 ms**: C has it. From here on only one copy in four is old.
- **80 ms**: D has it, and the window closes. No message says so.

The share of old copies falls in steps. A reader who asks any copy at any moment of the window meets an old one in (5 × 3/4 + 25 × 2/4 + 50 × 1/4) / 80 = 28.75 / 80 = 35.9 % of the cases (**calc**).

What fills the 80 ms? The cable is the smallest part: 0.3 ms one way between two buildings of one city. The rest is waiting: in A's queue for sending, in D's queue for writing, behind a slow disk, behind a pause in which D's program cleans up its memory. That's why the window grows exactly when the store is busy, and nobody has changed any setting.

<a id="wi-11"></a>
## `WI-11` Stale Read Probability
<!-- The Window |  | The chance of an old answer 1, 10 and 100 ms after the write -->
Tilda was lucky at Berit's and unlucky at Dagny's. How unlucky is one guest on average, t milliseconds after the write?

Two things have to come together. The question has to go to one of the three copies that didn't confirm: 3 of 4. And the change must not have arrived there yet. If the delay is exponential with an average of 40 ms, that's e^(-t/40). So

```text
P(old answer t ms after the write) = 3/4 × e^(-t / 40)

t = 10:   0.75 × e^(-0.25) = 0.75 × 0.7788 = 0.584
```

![Three falling curves over the time since the write, on a logarithmic axis. After 1 ms our store is at 73 %, LinkedIn's disk store at 42 % and the SSD store at 0.5 %. After 10 ms they are at 58, 7 and 0 %. Ours is at 0.1 % after 265 ms](./figures/stale.svg)
*Figure 13: What counts is the slowest way to a copy, not the typical one. Computed by stale.py, the two LinkedIn curves with the delays that Bailis and others published.*

```text
$ python3 stale.py
   ms   formula   our store   LinkedIn disk   LinkedIn SSD
    0    75.00%     74.96%         56.26%          2.67%
    1    73.15%     73.09%         41.58%          0.51%
    2    71.34%     71.30%         32.89%          0.10%
    5    66.19%     66.09%         18.12%          0.00%
   10    58.41%     58.31%          7.33%          0.00%
   20    45.49%     45.33%          1.37%          0.00%
   50    21.49%     21.48%          0.10%          0.00%
  100     6.16%      6.21%          0.03%          0.00%
  200     0.51%      0.52%          0.01%          0.00%
  300     0.04%      0.05%          0.01%          0.00%
99.9 % new after: formula 265 ms, disk 52.2 ms, SSD 1.97 ms
disk, read off from 50,000 reads: between 46 and 62 ms in 9 of 10 runs
disk, 45.5 ms or less: in 5% of such runs
disk, two copies asked (R = 2): 99.9 % new after 14.1 ms
a cart that changes once a minute, read at any moment: 0.050% old answers
```

One millisecond after the write 73 of 100 answers are old, after 10 ms still 58, after 100 ms 6. For 999 new answers in 1,000 you wait until 3/4 × e^(-t/40) = 1/1,000, so t = 40 × ln 750 = 265 ms. That's more than six times the average delay.

**Does the model fit the world?** The authors call it WARS, after its four delays: the write on its way to a copy, the acknowledgment back, the read request and the response. They tested it on a Cassandra with three servers, into which they built artificial delays. The error of the prediction (root mean square) was 0.28 % on average. The LinkedIn numbers, in contrast, weren't measured as old answers. They were simulated from the delays of one server there. For the disks, with 3 copies and R = W = 1, that gave 43.9 % new answers right after the confirmation and 92.5 % after 10 ms, so 56.1 % and 7.5 % old ones. Our program does the same with their published curves and gets 56.26 % and 7.33 %. At the far end the two differ: we need 52.2 ms for 99.9 %, the paper says 45.5. It took that from 50,000 reads and writes [[3]](#r3), so the slowest 50 decide. Runs of this size scatter: 9 of 10 end between 46 and 62 ms, and 5 in 100 at 45.5 or below. So chance can explain the gap, but it would be an unusual run. Our own value doesn't come from single slow writes: the program takes the exact chance that a write is that slow. With R = 2 it's 14.1 against 13.6. Neither model contains a repair, so both show the worst case.

**What it saves.** The same authors compared the time of one write plus one read, both at the slowest 1 in 1,000, with the fastest setting that rules out old answers while nothing fails: [[3]](#r3)

| Store | Setting | Saves | 99.9 % of the reads are new after |
|---|---|---:|---:|
| LinkedIn, SSD | R = 1, W = 1 | 1.94 ms = 59.5 % | 1.85 ms |
| LinkedIn, disk | R = 2, W = 1 | 2.48 ms = 16.5 % | 13.6 ms |
| Yammer | R = 2, W = 1 | 186.7 ms = 81.1 % | 202 ms |

Each row has its own setting, and that gets lost when people quote it. With R = 1 and W = 1 the disks need 45.5 ms, not 13.6.

**The disk lost against the SSD by its tail.** The typical write took 1.5 ms on the disk and 0.5 ms on the SSD, so three times as long. But the slowest 1 in 1,000 took 10.47 against 0.657 ms, which is 16 times. [[3]](#r3) The wait for 99.9 % is 25 times as long: 45.5 against 1.85 ms. If you want a shorter window, work on the slowest writes.

**Why hardly anybody notices.** The formula is about a read right after a write. If a cart changes once a minute and is read at any moment, only 3/4 × 40 / 60,000 = 0.05 % of the answers are old (**calc**). Unfortunately people look exactly after they've changed something.

<a id="wi-12"></a>
## `WI-12` Window Under Failures
<!-- The Window |  | Cut-off copies, hints and repair, from 80 ms to days -->
In a good year Dagny comes in July. In a bad one she's away for a year, and nobody misses her book.

The formula above holds as long as every message arrives. Now D is **cut off** from the other copies but still answers its readers. For a change made during the cut, one read in four gets an old answer, and that doesn't get better with time. When does it end? That depends on who remembers the change for D.

![The chance of an old answer over the time since the write, on an axis from 1 ms to 10 days. Without a failure it's gone after a third of a second. For a change made as a cut of 2 hours begins it stays at 25 % until 2 hours. For a change made 4 hours into a cut of 5 hours it stays at 25 % for 6 days, until the repair](./figures/outage.svg)
*Figure 14: The same store, the same setting. For a change that nobody noted for D, milliseconds become days. Computed by outage.py.*

```text
$ python3 outage.py
  after   healthy   2 h cut   5 h cut
   1 ms     73.1%     73.8%     73.8%
  10 ms     58.4%     63.9%     63.9%
 100 ms      6.2%     29.1%     29.1%
    1 s      0.0%     25.0%     25.0%
  1 min      0.0%     25.0%     25.0%
    1 h      0.0%     25.0%     25.0%
    3 h      0.0%      0.0%     25.0%
  1 day      0.0%      0.0%     25.0%
 5 days      0.0%      0.0%     25.0%
 7 days      0.0%      0.0%      0.0%
2 h cut: 360,000 hints of 2 KB, noted by 3 of the servers: 11.4 min to send
2 h cut: 360,000 hints of 2 KB, noted by 1 of the servers: 34.3 min to send
5 h cut: 540,000 changes with a hint, 360,000 without
```

- **Cut of 2 hours.** The server that took a change keeps the hint for D, in our example A. When D is back, the hints are sent: 360,000 of 2 KB are 720 MB. Cassandra limits the sending to 1,024 KiB/s, divided by the number of the other servers, so that they don't flood the one that returns. [[7]](#r7) With four servers that's 341 KiB/s for each. If A, B and C took a third of the changes each, they need 11.4 minutes. If all went through A, 34.3. During that time D is still behind.
- **Cut of 5 hours.** After 3 hours the others stop writing hints, or they'd fill their own disks with notes for a copy that may never come back. The 540,000 changes of the first 3 hours arrive when D is back. The 360,000 of the last 2 hours have no hint. D returns, looks healthy, and doesn't have them. Only a repair finds the difference, and here the next one is 6 days away.

Cassandra's manual says it openly: hints are "best effort", and don't guarantee eventual consistency as a repair does. [[7]](#r7) And the repair doesn't start on its own. An operator has to schedule it. [[8]](#r8) So with this store **promise 1 is kept by a line in somebody's calendar**.

Three things that the graph doesn't show:

- **A copy that's switched off is harmless as long as it's off.** Nobody can read from it. The old answers begin when it comes back. In Cassandra nothing holds its readers back: the hints are sent after the server has returned. [[7]](#r7) If that matters, read from several copies until the repair is done, or keep the readers away from this server yourself.
- **With W = 1 a confirmed change can disappear.** Until B has the milk, 5 ms after the "added", it's on A only. If A's disk dies in this moment, the milk is lost, and no repair can bring it back. The promise "every change reaches every copy" holds only for changes that survive somewhere. W = 2 closes this hole for one broken copy.
- **An old answer is no error.** No program crashes, no error rate goes up. What you can watch: the age of the oldest hint, the date of the last successful repair per copy, and a test value that's written once a second and read from each copy.

<a id="mr-13"></a>
## `MR-13` Merge Rules & Strong Eventual Consistency
<!-- Merging | How copies become equal | Why delivery alone doesn't make copies equal, and what does -->
"The guest writes what the host has" failed, "the later date wins" worked. What's the difference?

Let all six pairs of sisters meet once, in every possible order, with either one as the guest: 6! × 2⁶ = 720 × 64 = 46,080 ways. At the end each sister has met both Berit and Dagny. This is what the polite rule makes of it:

```text
$ python3 step2.py
all have 2     6,708 of 46,080 orders   14.6%
all have 3    16,544 of 46,080 orders   35.9%
all have 4     6,708 of 46,080 orders   14.6%
books differ  16,120 of 46,080 orders   35.0%
```

In 35 % of the orders the books still differ, although every sister has met every other one. In 36 % they all agree on the old 3 eggs, and both changes are lost. The date rule gives 4 eggs in all 46,080 ways. It has three properties that the polite rule lacks:

| Property | In words | Why a store needs it |
|---|---|---|
| commutative: merge(x, y) = merge(y, x) | it doesn't matter who's the guest | messages overtake each other |
| associative: merge(merge(x, y), z) = merge(x, merge(y, z)) | it doesn't matter who met first | changes arrive in bundles, cut differently for each copy |
| idempotent: merge(x, x) = x | meeting twice changes nothing | a hint is sent again when its answer got lost |

A store whose copies are equal **as soon as** they have the same changes, whatever the order, has **strong eventual consistency**. "Strong" sounds like more than it is. It says nothing about when the changes arrive, and nothing about old answers. It only rules out the endless quarrel about the eggs. Data types that are built so that this always holds, such as counters and sets, are the [CRDTs](../../conflict-handling/conflict-free-replicated-data-types/README.md). [[12]](#r12)

**The real code.** This is how Cassandra 5.0.9 decides between two versions of one value, shortened: [[10]](#r10)

```java
private static Cell<?> resolveRegular(Cell<?> left, Cell<?> right)
{
    long leftTimestamp = left.timestamp();
    long rightTimestamp = right.timestamp();
    if (leftTimestamp != rightTimestamp)
        return leftTimestamp > rightTimestamp ? left : right;
    // ... same time: a tombstone wins against a living value,
    //     then rules for values that expire ...
    return compareValues(left, right) >= 0 ? left : right;
}
```

The first `if` is the sisters' date. The rest is for two changes in the same microsecond: first the tombstone wins, and between two values the one whose bytes are larger. [[11]](#r11) That's as arbitrary as "the later name in the alphabet", and just as good. What matters is that every copy decides the same way without asking. Exercise 1 leaves this line out, and the books never become equal.

**Equal isn't right.** The rule keeps 4 eggs and drops 2, on all copies, without an error. That's fine for a line that somebody replaces. It's a loss for a number that several people raise, or for a text that two people edit. And "later" is what the clocks say: a server whose clock is behind loses with its newer change, and one whose clock is ahead stamps its changes with a date in the future. They win against every later change until the other clocks have passed that date, even if the wrong clock is put right in the meantime. How 50 ms of difference make a coupon disappear from this very cart is told in [Clock Skew & NTP](../../time-order/clock-skew-ntp/README.md). More about the rule is in [Last-Write-Wins](../../conflict-handling/last-write-wins/README.md).

**Keeping both.** A date can't say whether Dagny knew of Berit's 2 when she wrote 4. A list of counters can: how many changes from each copy are already in this value? {B: 1} is Berit's, {D: 1} is Dagny's. Neither contains the other, so nobody knew of the other one, and the store keeps both for the program to decide. Had Dagny seen the 2 first, hers would be {B: 1, D: 1}, which contains {B: 1} and may replace it. That's a [vector clock](../../time-order/vector-clocks/README.md). Dynamo works with it [[23]](#r23), Cassandra compares only times. What the program does with two values is in [Siblings & Application Merges](../../conflict-handling/siblings-application-merges/README.md).

<a id="mr-14"></a>
## `MR-14` Two Copies Compare
<!-- Merging |  | The messages of a repair, whole, with their bytes -->
Two sisters don't read their whole books aloud to each other. "Is your page 42 the same as mine?" comes first.

Copy D was cut off and is back. A and D now have three differences in cart 42: A has the milk and the tombstone for the aspic, D has a newer number of eggs. This is their whole conversation, printed by the small store of this page:

```text
$ python3 wire.py
D -> A   38 bytes  {"cart":42,"print":"aaf3d1a6d521723f"}
A -> D   94 bytes  {"cart":42,"times":{"aspic":1775383140000000,"eggs":1775376000000000,"milk":1775383200000000}}
D -> A   90 bytes  {"cart":42,"cells":{"eggs":{"v":4,"t":1775383170000000,"by":"D"}},"want":["aspic","milk"]}
A -> D  115 bytes  {"cart":42,"cells":{"aspic":{"v":null,"t":1775383140000000,"by":"B"},"milk":{"v":1,"t":1775383200000000,"by":"A"}}}
both: {'aspic': None, 'eggs': 4, 'milk': 1} print ca8aceaaa9e38828
```

1. **38 bytes: a fingerprint.** `print` is computed from the whole cart by SHA-256, cut to 8 bytes. If only one line differs, it's a different number. If A's is the same, the talk ends here, and that's the usual case.
2. **94 bytes: the times.** A's fingerprint differs, so it sends the time of each line, without the values. `t` counts microseconds since 1970: 1775383200000000 is April 5, 2026, 10:00:00 UTC. The aspic's time is 60 seconds earlier.
3. **90 bytes: what's newer here, and what's wanted.** D sees that its eggs, 9:59:30, are newer than A's from 8:00, and sends them along. It wants the other two.
4. **115 bytes: the rest.** The aspic comes with `"v":null`. That's the tombstone: the page isn't missing, it says "gone".

Afterward both have the same fingerprint. In all 337 bytes went over the line. A cart is small, so sending it whole would have been fine too. The idea pays with millions of carts: Cassandra builds a tree of fingerprints over whole ranges of keys, so that two copies find the one different cart without going through all the others. [[8]](#r8) How that tree works is in [Read Repair & Anti-Entropy](../../replication-mechanics/read-repair-anti-entropy/README.md).

**In a real store** each value carries its time as well. This is one row of a Cassandra file as the tool `sstabledump` prints it, from the manual: [[13]](#r13)

```json
{ "type" : "row", "position" : 61,
  "liveness_info" : { "tstamp" : "2018-07-20T20:23:08.378711Z" },
  "cells" : [ { "name" : "event", "value" : "party" }, ... ] }
```

`tstamp` is the date on the line of the cookbook, with six digits after the second. You can ask for it in a query: `SELECT qty, WRITETIME(qty) FROM ...` returns the value and its time in microseconds. [[14]](#r14) When two users see different values, ask each copy for this number first. It says at once whether a copy is behind or whether a rule dropped a change.

<a id="mr-15"></a>
## `MR-15` Tombstones & the Return of the Deleted
<!-- Merging |  | Why a delete is a write, how long it has to be kept, and what comes back -->
"Gone" pages take up room, so one day somebody throws them out. If one sister hasn't seen them by then, the eel is back.

That's no toy problem. A group at Xerox described it in 1987 for a directory that lay on servers all over the company's network, and called the notes **death certificates**. Just removing an item doesn't work, they wrote: the old copies elsewhere spread it back to where it was deleted. They proposed to keep the certificates for a fixed time such as 30 days, and named the risk: whatever is older than that can rise again. [[15]](#r15)

In Cassandra the time is called `gc_grace_seconds`, by default 864,000 s = 10 days. That's the earliest moment: a tombstone is really thrown out when the store next rewrites its files after that (a compaction). [[9]](#r9)

![Two time lines of 14 days. On day 0 a row is deleted and three copies get a tombstone. In the upper one the fourth copy returns on day 8 and takes over the tombstone. In the lower one it returns on day 12, the tombstones were thrown out on day 10, and the deleted row spreads back to all copies](./figures/grace.svg)
*Figure 15: After day 10 nobody knows any more that something was deleted. The old row then looks like news.*

Step 5 of [Build your own](#build-your-own) plays this with weeks for days, with the same border: back in week 10 all is well, back in week 11 all four books have the aspic again. Three rules follow:

- **Repair every copy more often than the tombstones' lifetime.** Being back isn't enough. The hints were given up after 3 hours, so D gets the tombstone from a repair, and that has to be finished before day 10. Once a week against 10 days leaves 3 days for a repair that fails and has to run again.
- **A copy that was away for longer, or so long that no repair can finish in time, doesn't come back with its old data.** Empty it and fill it from the others.
- **Don't shorten the time before the repair is faster.** Discord went down from 10 days to 2, because a repair ran every night anyway. [[16]](#r16) Keeping tombstones for long costs time: a read has to step over each of them.

Cassandra can also tie the two together: with `only_purge_repaired_tombstones` a tombstone is only thrown out after its data was repaired. [[9]](#r9) Then a forgotten repair costs disk space and not correctness.

<a id="ap-16"></a>
## `AP-16` Invariant Confluence
<!-- Rules That Need a Call | Which rules survive the copies | How to tell which rules hold without coordination -->
Lemon without a call, dessert with one. How do you see which kind a rule is, before two cakes stand on the table?

Bailis and others gave a test for it, with the long name **invariant confluence**. An invariant is a rule that must always hold. Take two copies that both keep the rule, let each make a change that's allowed by what it knows, and merge them. **If the merged copy always keeps the rule too, no call is needed. If you find one case in which it breaks, one is.** That holds in both directions: without coordination no trick can save such a rule. [[17]](#r17)

| Rule | Copy 1 | Copy 2 | Merged | Call needed? |
|---|---|---|---|---|
| "every line has a date" | adds one with a date | adds one with a date | all have a date | no |
| account ids are unique, the store picks them | takes `A-17` | takes `B-17` | both unique | no |
| user names are unique, the user picks | "ada" | "ada" | two owners | **yes** |
| numbers without gaps: 7, 8, 9 | takes 8 | takes 8 | 8 twice | **yes** |
| stock ≥ 0, only refills | + 5 | + 3 | grows | no |
| stock ≥ 0, sales (1 left) | - 1 | - 1 | -1 | **yes** |
| each order belongs to a customer, add an order | adds an order for Ana | adds one for Ben | both fine | no |
| each order belongs to a customer, delete a customer | deletes Ana | adds an order for Ana | an order without a customer | **yes** |

Rows 2 and 3 are the same rule with a different question. If the store may pick the value, it puts its own name in front and never collides. So the first way out is to ask for less: an id instead of a name, "one of the four sisters" instead of "Berit".

The second way out is to share out in advance. If there are 100 teapots, each copy gets 25 that it can sell without asking. The sum never falls below 0. Only when a copy has sold its 25 does it have to call. The price: a copy that's cut off keeps its remaining teapots, and the shop says "sold out" too early.

The third is to make the call, for this one rule only. Asking alone isn't enough: whoever answers also has to promise the caller that she'll say no to the next one. With such promises three of four are enough, because two callers can't both get three. So one broken copy no longer blocks everything. How to do that with copies that crash and messages that get lost is the business of [Raft](../../consensus/raft/README.md).

<a id="ap-17"></a>
## `AP-17` Compensating Actions
<!-- Rules That Need a Call |  | When an apology is cheaper than a call, with the last teapot -->
Two cakes on the table are no disaster. Somebody takes one home. Often that's cheaper than a round of calls before every dessert.

One teapot is left. Copy A sells it and tells the others, which takes 40 ms on average. How likely is it that the next buyer gets it too? They have to reach one of the other three copies, and be faster than the message:

```text
P(next buyer gets it too) = 3/4 × (rate × 40 ms) / (1 + rate × 40 ms)

50 buyers a second:   50 × 0.040 = 2,   3/4 × 2 / 3 = 0.50
```

"Sold twice" is more than that, because the buyer after the next can still be lucky. At 50 a second each of the other three copies gets 12.5 buyers a second, and the message needs 1/25 s on average. So a buyer is faster than the message at 12.5 / (12.5 + 25) = 1/3 of these copies. That none of the three sells has the chance (2/3)³ = 0.296, so in 70.4 % of the cases the teapot is sold at least twice (**calc**).

```text
$ python3 sale.py
buyers            next buyer gets it too    sold twice    teapots sold
                  formula     simulated     or more       on average
1 a minute          0.05%       0.04%        0.04%          1.00
1 a second          2.88%       2.86%        2.91%          1.03
50 a second        50.00%      50.18%       70.62%          1.88
1,000 a second     73.17%      73.19%       99.94%          3.53
```

- **One buyer a minute**: 1 last teapot in 2,000 is sold twice. (That's the formula's 0.05 %. The simulated 0.04 % rests on fewer than 20 cases in 40,000.) An e-mail with a voucher costs less than a call for each order.
- **50 buyers a second**, the first minute of a sale: the very next buyer gets it too every second time. With the later ones, in 70.62 % of the runs the teapot is sold at least twice. On average 1.88 teapots are sold where there was one.
- **1,000 a second**: almost every copy sells it, 3.53 teapots on average. It can't be more than four, because each copy knows of its own sale.

So the same rule is fine in the shop and wrong in the sale. What decides is the product of rate and window, not one of them.

An apology that works is a part of the program and not an e-mail written at night. It's called a **compensating action**, and it needs four things:

1. **It finds the conflict.** The merge must keep both sales. "The later one wins" would hide the first customer.
2. **It decides the same way everywhere**, for example: the earlier order gets the teapot. Otherwise two copies cancel both.
3. **It runs once.** A refund that's repeated because its answer got lost is the next bug.
4. **It's allowed.** Money can be given back. A seat on a plane that has left, a secret that was shown and a medicine that was given can't.

Banks do it this way with cash machines: a machine without a connection may still pay out, and an overdrawn account is charged afterward. [[2]](#r2) The limit per withdrawal is what caps the damage.

<a id="rc-18"></a>
## `RC-18` Amazon S3, 2006 to 2020
<!-- Real Cases | What it did to people | What 14 years of old lists did to data tools, and what changed -->
**What people saw.** Amazon S3 stores files, called objects, and one can ask for the list of all objects whose names begin alike. In 2014 Netflix ran tens of thousands of jobs on such files, where one job writes a folder and the next one lists it and reads what's there. Sometimes files were missing in the list. The second job didn't stop. It computed with what it found, and "there is no indication that a problem occurred". [[18]](#r18)

```mermaid
sequenceDiagram
    participant P1 as Job 1
    participant S as Amazon S3
    participant P2 as Job 2
    P1->>S: PUT part-1, part-2, part-3
    S-->>P1: 200 OK, three times
    P1->>P2: I'm done, you can start
    P2->>S: LIST the folder
    S-->>P2: part-1, part-3
    Note over P2: reads two of<br/>three files,<br/>reports success
```
*Figure 16: Every answer was allowed by S3's manual. The number of three files is ours.*

**What was promised.** The manual of September 2020 still said: a **new** object can be read at once after it was written, unless somebody asked for this name before it existed. **Overwritten and deleted** objects were eventual, and so were **lists**. [[19]](#r19) In 2014 it was less: Netflix worked in the region US Standard, the one that didn't promise even new objects at once. [[18]](#r18)

**What happened inside.** The details came in 2021, from Werner Vogels. S3 keeps the data about its objects in a store of its own, with a cache in front, a fast memory for what was asked recently. The cache was built so that it goes on working when parts of it fail. So on rare occasions a write went through one part of it and the read asked another. That was the main source of the old answers. [[20]](#r20)

**What users built around it.** Netflix's s3mper noted the names of all new files in a second database that always answers with the newest state, and compared each list with it. If something was missing, the job waited. In many cases all files were there within a few minutes. [[18]](#r18) Hadoop had S3Guard, Amazon's own EMR had EMRFS Consistent View. All of them did the same: a second book that's always right, next to the big one.

**What was changed.** On December 1, 2020 Amazon announced that reads, writes and lists of objects are strongly consistent from now on, in all regions, at no extra charge. [[21]](#r21)[[24]](#r24) The cache stayed. A new part, the **witness**, is told of every change. Before the cache answers, it asks the witness whether its copy is still the newest. If it isn't, it's thrown away and read anew. The witness keeps only a little, in memory, and so it's fast. [[20]](#r20) S3Guard has been retired since. [[22]](#r22)

**What's still open**: two plain writes to one object. The later time stamp wins, and there's no error. Settings of a bucket are still eventual. [[5]](#r5) Today a writer can guard against it: with `If-None-Match` S3 refuses the write if the object exists already, with `If-Match` if it has changed since it was read. The loser gets error 412. [[25]](#r25) How often old lists appeared isn't in these reports. Netflix writes "a tiny fraction of all S3 operations".

*In the kitchen: the sisters didn't stop comparing books. They put a slate on the wall that says for each recipe when it was last changed, and nobody cooks before looking at it.*

<a id="rc-19"></a>
## `RC-19` Discord's Messages Without an Author, 2017
<!-- Real Cases |  | One edit and one delete at the same time make half a row -->
**What people saw.** Discord moved its chat messages to Cassandra. For a test, the program wrote each message to the old and to the new database. Right after the start errors came in: `author_id` was null, empty. "How can it be null? It is a required field!" [[16]](#r16)

**What happened inside.** One user edited a message while another one deleted it. A plain edit in Cassandra doesn't look whether the message still exists. It just writes the new text. (There is a form with `IF EXISTS`, for which the copies have to vote, and that costs time. [[14]](#r14) The report doesn't mention it.) And the rule about the later time holds for **each column on its own**, not for the message as a whole.

![Three rows. Before: id, author, text. The delete marks everything up to its time as gone. The edit writes only the text, a moment later. Merged: the id and the new text are there, the author is missing](./figures/discord.svg)
*Figure 17: Both changes were applied exactly by the rule. The result is a message that nobody wrote. The numbers and names are ours.*

**The cause.** The delete covers all columns up to its time. The edit wrote one column, with a later time, so this one survives. What's left is the id and the text. (The report names the race and the result. That the edit has the later time is how we read it. The other way round, the delete wins and nothing is left.)

**What was changed.** Two ways were open. Writing the whole message with each edit would have brought deleted messages back to life. They chose the other: if the author is missing, the message is damaged, and the program deletes it.

**And then the tombstones.** Later the database stood still again and again for 10 seconds, and one channel took 20 seconds to load. There was one message in it. Its owners had deleted millions of others, and each read had to go through millions of tombstones. Discord shortened their life from 10 days to 2, because a repair ran every night, and changed its queries so that they skip empty stretches of time. [[16]](#r16)

*In the kitchen: Berit writes "gone" on the page, and a day later Dagny writes "4 eggs" on it. The books agree on a page that says "4 eggs" and nothing else, not even of what dish.*

<a id="rc-20"></a>
## `RC-20` Amazon's Shopping Cart, 2007
<!-- Real Cases |  | How often copies really disagreed, and a sum that doesn't add up -->
**What people saw.** Almost nothing, and that's the point. Amazon's paper about its store Dynamo describes the cart that this page's example comes from. A customer must always be able to put something in, even when disks fail and networks break. Refusing would cost sales. [[23]](#r23)

**What happened inside.** Dynamo keeps 3 copies and usually works with R = W = 2. When two copies have changes that don't know of each other, it doesn't drop one. It hands **both versions** to the program, which merges the carts: everything that's in either of them. So nothing that was added gets lost. But "deleted items can resurface". [[23]](#r23) That's the aspic without a tombstone, accepted on purpose. Our reading of the reason: an article too many in the cart annoys the customer less than one too few.

**How often?** For 24 hours they counted how many versions each request saw:

| Versions | Share of the requests |
|---:|---:|
| 1 | 99.94 % |
| 2 | 0.00057 % |
| 3 | 0.00047 % |
| 4 | 0.00009 % |

Add it up: 99.94 + 0.00113 = 99.94113 %. The remaining 0.05887 % aren't explained in the paper, and they are 52 times as many as all the split carts together. So quote it as "99.94 % saw exactly one version", and leave the small numbers alone. What it doesn't count at all is an **old** answer: a request that sees one version may still see an old one.

**The cause.** When the number of split versions rises, says the paper, it's not because of failures but because more writers are at work at the same time, and those are usually busy robots and rarely people. [[23]](#r23)

**What was changed.** The paper reports no change. It concludes that split carts are rare. What we take from it: they counted first, and then talked about whether it's a problem.

*In the kitchen: when two books differ, Amazon's sisters copy both recipes. Now and then somebody serves eel.*

# Build your own
Four cookbooks as four Python dictionaries, and sisters who meet at random. In five steps you get from "everybody keeps her own" to copies that always become equal, also after a delete. You need Python 3.9 or later and nothing else. Save each block under the name that stands in the command below it, `step1.py`, later `break1.py` and `ex1.py`, all in one folder, because each step imports the ones before it. Then open a terminal in this folder and type the command that follows the `$`.

<a id="by-21"></a>
## `BY-21` Four Books in Five Steps
<!-- Build Your Own | From a copy to a tombstone | Which rule makes copies equal, tried in all 46,080 orders -->
**Step 1: copy what's missing.** A book is a dictionary from a line to its text. Two who meet fill each other's gaps.

```python
# Step 1: four cookbooks. Two who meet copy the lines that they don't have yet.
import random

NAMES = ["Alma", "Berit", "Corinna", "Dagny"]

def fresh():
    return {name: {"eggs": "3 eggs", "aspic": "eel in aspic"} for name in NAMES}

def meet(book, other):
    for line in set(book) | set(other):
        if line not in book:
            book[line] = other[line]
        if line not in other:
            other[line] = book[line]

def equal(books):
    return all(books[name] == books["Alma"] for name in NAMES)

if __name__ == "__main__":
    random.seed(5)
    books = fresh()
    books["Alma"]["lemon"] = "add lemon"
    meetings = 0
    while not equal(books):
        a, b = random.sample(NAMES, 2)
        meet(books[a], books[b])
        meetings += 1
        print(f"{meetings}. {a} meets {b}. Lemon:", *[n for n in NAMES if "lemon" in books[n]])

    books["Berit"]["eggs"], books["Dagny"]["eggs"] = "2 eggs", "4 eggs"
    for _ in range(1000):
        a, b = random.sample(NAMES, 2)
        meet(books[a], books[b])
    print("eggs after 1,000 more meetings:", *[books[n]["eggs"] for n in NAMES], sep="  ")
```

```text
$ python3 step1.py
1. Corinna meets Dagny. Lemon: Alma
2. Corinna meets Dagny. Lemon: Alma
3. Alma meets Berit. Lemon: Alma Berit
4. Berit meets Corinna. Lemon: Alma Berit Corinna
5. Alma meets Dagny. Lemon: Alma Berit Corinna Dagny
eggs after 1,000 more meetings:  3 eggs  2 eggs  3 eggs  4 eggs
```

The lemon arrives everywhere after 5 meetings, two of them for nothing. The eggs never do, not after 1,000 meetings: both books have such a line, so nothing is missing. That's promise 1 without promise 2.

**Step 2: a rule that depends on the order.** Instead of one random run, the program tries every order in which six pairs can meet.

```python
# Step 2: a first rule for the eggs. The guest crosses out her line and writes what the host has.
from collections import Counter
from itertools import combinations, permutations, product
from step1 import NAMES

def all_orders():
    """Everybody meets everybody once: 6 meetings, in each order, and either of the two can be the guest."""
    for order in permutations(combinations(NAMES, 2)):
        for turned in product([False, True], repeat=6):
            yield [(b, a) if t else (a, b) for (a, b), t in zip(order, turned)]

if __name__ == "__main__":
    results = Counter()
    for meetings in all_orders():
        eggs = {"Alma": 3, "Berit": 2, "Corinna": 3, "Dagny": 4}
        for guest, host in meetings:
            eggs[guest] = eggs[host]
        left = set(eggs.values())
        results[f"all have {left.pop()}" if len(left) == 1 else "books differ"] += 1
    total = sum(results.values())
    for result, n in sorted(results.items()):
        print(f"{result:<13}{n:7,} of {total:,} orders {n / total:7.1%}")
```

```text
$ python3 step2.py
all have 2     6,708 of 46,080 orders   14.6%
all have 3    16,544 of 46,080 orders   35.9%
all have 4     6,708 of 46,080 orders   14.6%
books differ  16,120 of 46,080 orders   35.0%
```

**Step 3: a rule that doesn't.** A line is now three things: date, writer, text. Python compares such triples from left to right, so `max` is the whole rule.

```python
# Step 3: a rule that doesn't care about the order. Each line carries its date and its writer, the later one wins.
from collections import Counter
from itertools import product
from step1 import NAMES
from step2 import all_orders

def later(x, y):                       # (date, writer, text): compared from left to right
    return max(x, y)

def meet(book, other):
    for line in set(book) | set(other):
        both = [b[line] for b in (book, other) if line in b]
        book[line] = other[line] = later(both[0], both[-1])

if __name__ == "__main__":
    old, two, four = ("1950-01-01", "Grandma", "3 eggs"), ("2026-04-12", "Berit", "2 eggs"), ("2026-04-19", "Dagny", "4 eggs")
    results = Counter()
    for meetings in all_orders():
        books = {"Alma": {"eggs": old}, "Berit": {"eggs": two}, "Corinna": {"eggs": old}, "Dagny": {"eggs": four}}
        for a, b in meetings:
            meet(books[a], books[b])
        results[" ".join(sorted({books[n]["eggs"][2] for n in NAMES}))] += 1
    print("what the four books say, over all orders:", dict(results))

    for x, y, z in product([old, two, four], repeat=3):
        assert later(x, y) == later(y, x)                          # who is the guest doesn't matter
        assert later(later(x, y), z) == later(x, later(y, z))      # who met first doesn't matter
        assert later(x, x) == x                                    # meeting twice changes nothing
    print("the three laws hold for these 27 triples")
```

```text
$ python3 step3.py
what the four books say, over all orders: {'4 eggs': 46080}
the three laws hold for these 27 triples
```

The three `assert` lines are the properties from [`MR-13`](#mr-13). If you invent a merge rule of your own, put it into `later` and see which one breaks first.

**Step 4: delete.** First the page is torn out, then it's marked.

```python
# Step 4: Berit doesn't want the eel in aspic. First she tears the page out, then she writes "gone" on it.
from collections import Counter
from step1 import NAMES
from step2 import all_orders
from step3 import meet

ASPIC = ("1950-01-01", "Grandma", "eel in aspic")
GONE = ("2026-04-12", "Berit", None)                               # a line without a text: gone

def readable(book):
    return {line: text for line, (_, _, text) in book.items() if text is not None}

if __name__ == "__main__":
    for title, change in [("page torn out", {}), ("page marked gone", {"aspic": GONE})]:
        results = Counter()
        for meetings in all_orders():
            books = {n: {"aspic": ASPIC} for n in NAMES}
            books["Berit"] = dict(change)
            for a, b in meetings:
                meet(books[a], books[b])
            results[sum("aspic" in readable(books[n]) for n in NAMES)] += 1
        for n, orders in results.items():
            print(f"{title:<17} {n} of 4 books show the aspic, in {orders:,} of 46,080 orders")
```

```text
$ python3 step4.py
page torn out     4 of 4 books show the aspic, in 46,080 of 46,080 orders
page marked gone  0 of 4 books show the aspic, in 46,080 of 46,080 orders
```

There's no order at all in which a torn-out page stays away. A marked one stays away in every order. Note that `meet` didn't change: a delete is just one more write.

**Step 5: throw the marks out.** The sisters keep "gone" pages for 10 weeks. Dagny is away.

```python
# Step 5: "gone" pages take up room, so they are thrown out after 10 weeks. Dagny is away for a while.
import sys
from step4 import ASPIC, GONE, readable
from step3 import meet

def aspic_after(away, keep):
    """Berit marks the page in week 0. Three sisters meet every week, Dagny joins again after `away` weeks."""
    books = {n: {"aspic": ASPIC} for n in ("Alma", "Berit", "Corinna", "Dagny")}
    books["Berit"]["aspic"] = GONE
    for week in range(1, away + 5):
        for book in books.values():
            if week > keep and book.get("aspic") == GONE:
                del book["aspic"]                                  # the page is really thrown out now
        here = ["Alma", "Berit", "Corinna"] + (["Dagny"] if week >= away else [])
        for a, b in zip(here, here[1:] + here[:1]):
            meet(books[a], books[b])
    return sum("aspic" in readable(b) for b in books.values())

if __name__ == "__main__":
    keep = 10
    for away in [2, 9, 10, 11, 12, 20]:
        n = aspic_after(away, keep)
        print(f"Dagny comes back in week {away:>2}: {n} of 4 books show the aspic" + ("   <- it's back" if n else ""))
```

```text
$ python3 step5.py
Dagny comes back in week  2: 0 of 4 books show the aspic
Dagny comes back in week  9: 0 of 4 books show the aspic
Dagny comes back in week 10: 0 of 4 books show the aspic
Dagny comes back in week 11: 4 of 4 books show the aspic   <- it's back
Dagny comes back in week 12: 4 of 4 books show the aspic   <- it's back
Dagny comes back in week 20: 4 of 4 books show the aspic   <- it's back
```

In week 10 she's just in time. One week later the other three have forgotten that there was something to forget, and her old page spreads to all of them.

<a id="by-22"></a>
## `BY-22` Break It: Two Desserts
<!-- Build Your Own |  | Copies that agree perfectly on something wrong -->
Now use the good rule of step 3 for the question that it can't answer.

```python
# Break it: "only one of us brings the dessert". Each looks into her own book, sees no name, and writes hers.
from step1 import NAMES
from step2 import all_orders
from step3 import meet

def write_first():
    books, baked = {n: {} for n in NAMES}, []
    for day, name in enumerate(["Berit", "Dagny"], 1):
        if "dessert" not in books[name]:                           # her own book is all that she asks
            books[name]["dessert"] = (f"2026-07-0{day}", name, "brings the dessert")
            baked.append(name)
    for a, b in next(all_orders()):
        meet(books[a], books[b])
    return baked, {books[n]["dessert"][1] for n in NAMES}

def call_first(reachable):
    books, baked = {n: {} for n in NAMES}, []
    for day, name in enumerate(["Berit", "Dagny"], 1):
        if any(other not in reachable for other in NAMES):
            continue                                               # somebody didn't answer: she doesn't know, so no
        if all("dessert" not in books[other] for other in NAMES):
            for other in NAMES:
                books[other]["dessert"] = (f"2026-07-0{day}", name, "brings the dessert")
            baked.append(name)
    return baked

if __name__ == "__main__":
    baked, books_say = write_first()
    print("write first:              baked by", *baked, "| all four books say", *books_say)
    print("call first:               baked by", *call_first(NAMES))
    print("call first, Alma is away: baked by", *(call_first(NAMES[1:]) or ["nobody"]))
```

```text
$ python3 break1.py
write first:              baked by Berit Dagny | all four books say Dagny
call first:               baked by Berit
call first, Alma is away: baked by nobody
```

In the first line all four books agree, on Dagny. The program's promise is kept to the letter, and two sisters have baked. In the second line the call prevents it. In the third Alma can't be reached, and nobody dares to bake although nobody has a dessert yet. That's what the call costs, and it's the choice of the [CAP Theorem](../../fundamental-limits/cap-theorem/README.md) in one line. (Two calls at the very same moment would need more than this program: promises and votes, as in [`AP-16`](#ap-16) and [Raft](../../consensus/raft/README.md).)

<a id="by-23"></a>
## `BY-23` Exercises
<!-- Build Your Own |  | A tie, a counter and a guest with a good memory -->
**1. The same day.** Berit and Dagny both write on April 12, and the rule looks only at the date. On a tie everybody keeps her own. In how many of the 46,080 orders do the books differ at the end?

<details><summary>Answer</summary>

In all of them. Berit never takes over the 4 and Dagny never the 2, whoever they meet. With the name as a second criterion the books are always equal.

```python
# Exercise 1: both write on the same day, and the rule looks only at the date.
from step1 import NAMES
from step2 import all_orders
from step3 import later

def date_only(mine, hers):
    return hers if hers[0] > mine[0] else mine                     # same date: everybody keeps her own

def differ(rule):
    n = 0
    for meetings in all_orders():
        old = ("1950-01-01", "Grandma", "3 eggs")
        eggs = {"Alma": old, "Berit": ("2026-04-12", "Berit", "2 eggs"), "Corinna": old, "Dagny": ("2026-04-12", "Dagny", "4 eggs")}
        for a, b in meetings:
            eggs[a], eggs[b] = rule(eggs[a], eggs[b]), rule(eggs[b], eggs[a])
        n += len(set(eggs.values())) > 1
    return n

print(f"date only:        books differ after {differ(date_only):,} of 46,080 orders")
print(f"date, then name:  books differ after {differ(later):,} of 46,080 orders")
```

```text
$ python3 ex1.py
date only:        books differ after 46,080 of 46,080 orders
date, then name:  books differ after 0 of 46,080 orders
```

</details>

**2. A number that all four raise.** The sisters count how often the dumplings were cooked: Alma 5 times, Berit 2, Dagny 4. "The larger number wins" has all three good properties: it doesn't matter who's the guest, who met first, or whether two meet twice. Is the result right? How do you get 11?

<details><summary>Answer</summary>

The books agree on 5, and 6 dinners are lost. The rule is fine, but the data is wrong: a single number doesn't say whose dinners are in it. Give each sister a line of her own that only she raises. Merged is the larger number per line, and the total is the sum of the lines. That's the simplest CRDT, a counter that only grows.

```python
# Exercise 2: how often have we cooked the dumplings? All four count, and nothing may get lost.
from step1 import NAMES
from step2 import all_orders

cooked = {"Alma": 5, "Berit": 2, "Corinna": 0, "Dagny": 4}         # 11 in all
one_number, own_lines = set(), set()
for meetings in all_orders():
    number = dict(cooked)
    lines = {n: {n: cooked[n]} for n in NAMES}                     # one line per sister, only she raises it
    for a, b in meetings:
        number[a] = number[b] = max(number[a], number[b])
        merged = {n: max(lines[a].get(n, 0), lines[b].get(n, 0)) for n in NAMES}
        lines[a], lines[b] = dict(merged), dict(merged)
    one_number |= set(number.values())
    own_lines |= {sum(l.values()) for l in lines.values()}
print("one number, the larger wins:", *one_number)
print("a line per sister, then add:", *own_lines)
assert own_lines == {sum(cooked.values())}
```

```text
$ python3 ex2.py
one number, the larger wins: 5
a line per sister, then add: 11
```

</details>

**3. Tilda gets a memory.** She remembers the latest date that she has seen for the dumplings, and doesn't eat where the book is older. What happens on May 10, once with Berit living around the corner, and once with Dagny alone?

<details><summary>Answer</summary>

With Berit nearby she goes there, and time no longer runs backward. With Dagny alone she gets nothing to eat until Dagny's book is new enough. The memory doesn't make any copy faster. It turns an old answer into a wait, and you have to decide which of the two your user prefers.

```python
# Exercise 3: Tilda remembers the latest date that she has seen, and refuses a book that is older.
WEEK = {"Alma": 0, "Berit": 1, "Corinna": 6, "Dagny": 16}          # when the lemon reached each book
LEMON, OLD = "2026-04-05", "1950-01-01"

def read(name, week):
    return LEMON if week >= WEEK[name] else OLD

def eat(visits, remember):
    seen, plates = "", []
    for week, choices in visits:
        for name in choices:                                       # the first table that is new enough
            date = read(name, week)
            if not remember or date >= seen:
                seen = max(seen, date)
                plates.append(f"{name}: {'lemon' if date == LEMON else 'no lemon'}")
                break
        else:
            plates.append("nobody is new enough: wait")
    return " | ".join(plates)

print("forgets:         ", eat([(4, ["Berit"]), (5, ["Dagny", "Berit"])], False))
print("remembers:       ", eat([(4, ["Berit"]), (5, ["Dagny", "Berit"])], True))
print("only Dagny there:", eat([(4, ["Berit"]), (5, ["Dagny"])], True))
```

```text
$ python3 ex3.py
forgets:          Berit: lemon | Dagny: no lemon
remembers:        Berit: lemon | Berit: lemon
only Dagny there: Berit: lemon | nobody is new enough: wait
```

</details>

The programs for the tables of Level 3 lie next to this page: `window.py` (slow motion), `stale.py` (chance of an old answer), `outage.py` (cut-off copy), `wire.py` (two copies compare) and `sale.py` (the last teapot).

# Reference
Wrong sentences, formulas, words and sources, for looking things up.

<a id="rf-24"></a>
## `RF-24` What People Get Wrong
<!-- Reference | To look up | Sentences that sound right, and what's true -->
| What people say | What's true |
|---|---|
| "Eventual means after a few milliseconds" | that's how it usually is, not what's promised. A change that was made 4 hours into a cut of 5 hours needs 6 days in our store: [`WI-12`](#wi-12) |
| "If all copies talk to each other, they become equal" | only with a merge rule that doesn't depend on the order. With the polite rule, 35 % of the orders end with different books: [`MR-13`](#mr-13) |
| "The copies are equal, so the data is right" | all four books said "Dagny", and there were two cakes. Equal copies may have dropped a change, all in the same way |
| "Deleted is deleted" | a delete is a write that has to reach every copy, and has to be kept until it has: [`MR-15`](#mr-15) |
| "Strong eventual consistency is nearly strong consistency" | it says how copies merge. Old answers are as possible as before |
| "The database repairs itself" | hints are given up after 3 h, and Cassandra doesn't start a repair on its own |
| "We measured it, only 0.05 % of our reads are old" | on average over all reads. Right after a write it was 73 % in the same store, and that's when people look |
| "S3 is eventually consistent" | not for objects and lists, since December 1, 2020. Settings of a bucket still are |
| "We need strong consistency everywhere, then" | ask per rule: does merging two allowed changes break it? Most don't: [`AP-16`](#ap-16) |

<a id="rf-25"></a>
## `RF-25` Formulas
<!-- Reference |  | The sums of this page in one place -->
| What | Formula | With our values |
|---|---|---|
| chance of an old answer, W = R = 1 | (N - 1) / N × e^(-t / mean delay) | 58.4 % after 10 ms |
| wait for at most a share p of old answers | mean × ln((N - 1) / (N × p)) | 40 × ln 750 = 265 ms for 0.1 % |
| old answers over all reads, a write every T | (N - 1) / N × mean / T, if T is much longer than the delay | 0.05 % at one write a minute |
| old answers for a change that misses one copy | 1 / N, until hint or repair | 25 % |
| hints to replay | cut × writes per second × size, for at most 3 h | 720 MB after 2 h |
| the next buyer gets the last piece too | (N - 1) / N × rate × mean / (1 + rate × mean) | 50 % at 50 buyers/s |
| the last piece is sold twice or more | 1 - 1 / (1 + rate × mean / N)^(N - 1) | 70.4 % at 50 buyers/s |
| time to spare for a repair | tombstone lifetime - repair interval | 10 - 7 = 3 days |

The first three hold for exponential delays that don't depend on each other. In a real store they do: a busy server is late for all changes at once. Measure your own delays before you promise anything.

<a id="rf-26"></a>
## `RF-26` Glossary
<!-- Reference |  | Terms with an image from the kitchen -->
| Term | Meaning | In the kitchen |
|---|---|---|
| Anti-entropy, repair | two copies compare and exchange what differs | two books side by side |
| Convergence | copies with the same changes are equal | all four say 4 eggs |
| Coordination | asking other copies before acting | the call about the dessert |
| Compensating action | a program's apology after a conflict | somebody takes the second cake home |
| Hint | a change kept for a copy that can't be reached | "tell Dagny about the lemon" on Alma's fridge |
| Inconsistency window | from the confirmation until the last copy has it | Easter Sunday to July 26 |
| Invariant | a rule that must always hold | only one dessert |
| Last write wins | the change with the later time stays | the later date |
| Stale | older than the newest confirmed change | dumplings without lemon in May |
| Strong eventual consistency | equal as soon as the same changes are there, in any order | the rule with the dates |
| Tombstone, death certificate | the mark of a delete | the page that says "gone" |

<a id="rf-27"></a>
## `RF-27` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Vogels, "Eventually Consistent - Revisited", December 23, 2008 [link](https://www.allthingsdistributed.com/2008/12/eventually_consistent.html) | `read` |
| <a id="r2"></a>2 | Bailis, Ghodsi, "Eventual Consistency Today: Limitations, Extensions, and Beyond", ACM Queue, 2013 [link](https://queue.acm.org/detail.cfm?id=2462076) | `read` |
| <a id="r3"></a>3 | Bailis, Venkataraman, Franklin, Hellerstein, Stoica, "Probabilistically Bounded Staleness for Practical Partial Quorums", VLDB 2012 [link](http://www.vldb.org/pvldb/vol5/p776_peterbailis_vldb2012.pdf) | `read` |
| <a id="r4"></a>4 | Amazon DynamoDB Developer Guide, "DynamoDB read consistency", opened December 2026 [link](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/HowItWorks.ReadConsistency.html) | `read` |
| <a id="r5"></a>5 | Amazon S3 User Guide, "What is Amazon S3?", data consistency model, opened December 2026 [link](https://docs.aws.amazon.com/AmazonS3/latest/userguide/Welcome.html) | `read` |
| <a id="r6"></a>6 | AWS IAM User Guide, "Troubleshoot IAM", opened December 2026 [link](https://docs.aws.amazon.com/IAM/latest/UserGuide/troubleshoot.html) | `read` |
| <a id="r7"></a>7 | Apache Cassandra documentation, "Hints", opened December 2026 [link](https://cassandra.apache.org/doc/latest/cassandra/managing/operating/hints.html) | `read` |
| <a id="r8"></a>8 | Apache Cassandra documentation, "Repair", opened December 2026 [link](https://cassandra.apache.org/doc/latest/cassandra/managing/operating/repair.html) | `read` |
| <a id="r9"></a>9 | Apache Cassandra documentation, "Tombstones", opened December 2026 [link](https://cassandra.apache.org/doc/latest/cassandra/managing/operating/compaction/tombstones.html) | `read` |
| <a id="r10"></a>10 | Apache Cassandra 5.0.9, `Cells.java` [link](https://raw.githubusercontent.com/apache/cassandra/cassandra-5.0.9/src/java/org/apache/cassandra/db/rows/Cells.java) | `read` |
| <a id="r11"></a>11 | Apache Cassandra documentation, "Frequently Asked Questions", opened December 2026 [link](https://cassandra.apache.org/doc/latest/cassandra/overview/faq/index.html) | `read` |
| <a id="r12"></a>12 | Preguiça, Baquero, Shapiro, "Conflict-free Replicated Data Types (CRDTs)", 2018 [link](https://arxiv.org/pdf/1805.06358) | `read` |
| <a id="r13"></a>13 | Apache Cassandra documentation, "sstabledump", opened December 2026 [link](https://cassandra.apache.org/doc/latest/cassandra/managing/tools/sstable/sstabledump.html) | `read` |
| <a id="r14"></a>14 | Apache Cassandra documentation, "Data Manipulation", opened December 2026 [link](https://cassandra.apache.org/doc/latest/cassandra/developing/cql/dml.html) | `read` |
| <a id="r15"></a>15 | Demers and others, "Epidemic Algorithms for Replicated Database Maintenance", Xerox PARC CSL-89-1, 1989, first published 1987 [link](https://bitsavers.org/pdf/xerox/parc/techReports/CSL-89-1_Epidemic_Algorithms_for_Replicated_Database_Maintenance.pdf) | `read` |
| <a id="r16"></a>16 | Vishnevskiy, "How Discord Stores Billions of Messages", January 13, 2017 [link](https://discord.com/blog/how-discord-stores-billions-of-messages) | `read` |
| <a id="r17"></a>17 | Bailis, Fekete, Franklin, Ghodsi, Hellerstein, Stoica, "Coordination Avoidance in Database Systems", VLDB 2015 [link](http://www.vldb.org/pvldb/vol8/p185-bailis.pdf) | `read` |
| <a id="r18"></a>18 | The Netflix Tech Blog, "S3mper: Consistency in the Cloud", January 2014 [link](https://web.archive.org/web/2014/http://techblog.netflix.com/2014/01/s3mper-consistency-in-cloud.html) | `read` |
| <a id="r19"></a>19 | Amazon S3 Developer Guide, "Introduction to Amazon S3", as of September 2020 [link](https://web.archive.org/web/20200901000000/https://docs.aws.amazon.com/AmazonS3/latest/dev/Introduction.html) | `read` |
| <a id="r20"></a>20 | Vogels, "Diving Deep on S3 Consistency", April 2021 [link](https://www.allthingsdistributed.com/2021/04/s3-strong-consistency.html) | `read` |
| <a id="r21"></a>21 | AWS News Blog, "Amazon S3 Update - Strong Read-After-Write Consistency", December 1, 2020 [link](https://aws.amazon.com/blogs/aws/amazon-s3-update-strong-read-after-write-consistency/) | `read` |
| <a id="r22"></a>22 | Apache Hadoop 3.4.1, "S3Guard (retired)" [link](https://hadoop.apache.org/docs/r3.4.1/hadoop-aws/tools/hadoop-aws/s3guard.html) | `read` |
| <a id="r23"></a>23 | DeCandia and others, "Dynamo: Amazon's Highly Available Key-value Store", SOSP 2007 [link](https://www.allthingsdistributed.com/files/amazon-dynamo-sosp2007.pdf) | `read` |
| <a id="r24"></a>24 | AWS, "Amazon S3 now delivers strong read-after-write consistency automatically for all applications", December 1, 2020 [link](https://aws.amazon.com/about-aws/whats-new/2020/12/amazon-s3-now-delivers-strong-read-after-write-consistency-automatically-for-all-applications/) | `read` |
| <a id="r25"></a>25 | Amazon S3 User Guide, "How to prevent object overwrites with conditional writes", opened December 2026 [link](https://docs.aws.amazon.com/AmazonS3/latest/userguide/conditional-writes.html) | `read` |
