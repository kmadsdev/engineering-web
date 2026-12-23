<!-- AD-07.12 | deep | M -->
# Stateless vs Stateful Services
`AD-07.12` [System Design](../../README.md) › Design Process › Core Trade-offs · about 65 minutes

A waiter who keeps every order in his head is fast, until he goes home. A program that keeps things in its memory has the same problem several times a day, because every new version of it starts with an empty head. So somebody has to decide who remembers what: the program itself, the customer, or a shared board. After this page you can make that decision for a cart, a login, a game or an open document, compute what a restart costs, take a signed token apart byte by byte, and build all of it, up to a program that hands its memory over while it's working.

**Needs**: [Latency Numbers](../../capacity-estimation/latency-numbers/README.md). **Leads to**: [Sticky Sessions](../../../networking/load-balancing/sticky-sessions/README.md), [StatefulSets](../../../devops-platform/workloads/statefulsets/README.md), [Vertical vs Horizontal Scaling](../../scaling-techniques/vertical-vs-horizontal-scaling/README.md), [Graceful Shutdown](../../../reliability-performance/resilience-patterns/graceful-shutdown/README.md), [Distributed Caches](../../cache-operations/distributed-caches/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <tr><td colspan="4" align="left"><b>Level 1: The idea</b> · You've never heard of it · about 9 minutes</td></tr>
    <!-- The Idea -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>The Idea</h3>
    <h8>A scene</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Six Tables in One Head</a></td><td>Why table 7 waits for a soup that nobody else has heard of</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Strokes on a Coaster</a></td><td>What changes when the guest's own table remembers, and why each stroke is signed</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Board in the Kitchen</a></td><td>What one shared place costs: a walk for each question, and one thing that can fall down</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">Eleven Steaks</a></td><td>Why the cook at the grill keeps everything in his head, and how he goes home all the same</td></tr>
    <tr><td nowrap><code>ID-05</code></td><td><a href="#id-05">From Garden to Program</a></td><td>Which part of a web shop is the waiter, the coaster, the board and the grill</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 15 minutes</td></tr>
    <!-- Places -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Places</h3>
    <h8>Four places for one cart</h8></td>
    <td nowrap><code>PL-06</code></td><td><a href="#pl-06">What "Stateless" Promises</a></td><td>What an instance may keep, and the one test that tells the two kinds apart</td></tr>
    <tr><td nowrap><code>PL-07</code></td><td><a href="#pl-07">Memory & Sticky Sessions</a></td><td>Why a cart in memory needs a guard at the gate, and what the guard can't do</td></tr>
    <tr><td nowrap><code>PL-08</code></td><td><a href="#pl-08">Shared Store</a></td><td>What the walk costs at 9,000 requests a second, and what if the board falls</td></tr>
    <tr><td nowrap><code>PL-09</code></td><td><a href="#pl-09">Signed Token</a></td><td>How the browser carries the state, and what a signature does and doesn't promise</td></tr>
    <tr><td nowrap><code>PL-10</code></td><td><a href="#pl-10">State on Purpose</a></td><td>When even a quarter of a millisecond is too far, and which duties come with it</td></tr>
    <tr><td nowrap><code>PL-11</code></td><td><a href="#pl-11">Which State Goes Where</a></td><td>Eight kinds of state with size, use and what their loss means</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 27 minutes</td></tr>
    <!-- The Deploy -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>The Deploy</h3>
    <h8>Second by second</h8></td>
    <td nowrap><code>DS-12</code></td><td><a href="#ds-12">A Deploy in Slow Motion</a></td><td>What happens to 400 carts in the second in which four instances are replaced</td></tr>
    <tr><td nowrap><code>DS-13</code></td><td><a href="#ds-13">Lost Carts per Day</a></td><td>How many carts six deploys cost, and why letting visitors finish hardly helps</td></tr>
    <!-- The Coaster -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>The Coaster</h3>
    <h8>What's really on it</h8></td>
    <td nowrap><code>TK-14</code></td><td><a href="#tk-14">A Token, Byte by Byte</a></td><td>161 characters taken apart, and their size against an ID</td></tr>
    <tr><td nowrap><code>TK-15</code></td><td><a href="#tk-15">Old Copy, Two Tabs, Logout</a></td><td>Three ways to go wrong with a genuine signature</td></tr>
    <tr><td nowrap><code>TK-16</code></td><td><a href="#tk-16">Hidden State</a></td><td>Five things that make a "stateless" service remember after all</td></tr>
    <!-- The Grill -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>The Grill</h3>
    <h8>State on purpose</h8></td>
    <td nowrap><code>GR-17</code></td><td><a href="#gr-17">Handover at Work</a></td><td>How 30 GB change hands while 20 MB of it change every second</td></tr>
    <tr><td nowrap><code>GR-18</code></td><td><a href="#gr-18">Two Owners</a></td><td>Why "I think I'm the owner" isn't enough, and what has to refuse the old one</td></tr>
    <tr><td nowrap><code>GR-19</code></td><td><a href="#gr-19">Recovery Time</a></td><td>How long a crashed owner is away, by the size of its state</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>Who remembered what</h8></td>
    <td nowrap><code>RC-20</code></td><td><a href="#rc-20">GitHub, 8 March 2021</a></td><td>How an object that was used again logged people in as somebody else</td></tr>
    <tr><td nowrap><code>RC-21</code></td><td><a href="#rc-21">Figma, October 2022</a></td><td>State in memory on purpose, and a journal against the last minute</td></tr>
    <tr><td nowrap><code>RC-22</code></td><td><a href="#rc-22">Slack, 2019 to 2021</a></td><td>Connections that can't be handed over, and old processes that wait for hours</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 12 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>Python, four files</h8></td>
    <td nowrap><code>BY-23</code></td><td><a href="#by-23">Four Places in Four Steps</a></td><td>Head, coaster, board and grill, each one with a real restart</td></tr>
    <tr><td nowrap><code>BY-24</code></td><td><a href="#by-24">Break It</a></td><td>A changed key, and two cooks who both say yes</td></tr>
    <tr><td nowrap><code>BY-25</code></td><td><a href="#by-25">Exercises</a></td><td>Four tasks from easy to hard, with answers that run</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Look it up</h8></td>
    <td nowrap><code>RF-26</code></td><td><a href="#rf-26">What People Get Wrong</a></td><td>Eight sentences that sound right</td></tr>
    <tr><td nowrap><code>RF-27</code></td><td><a href="#rf-27">Formulas & Glossary</a></td><td>The sums and words of this page</td></tr>
    <tr><td nowrap><code>RF-28</code></td><td><a href="#rf-28">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A garden restaurant on a warm evening. No computer needed.

<a id="id-01"></a>
## `ID-01` Six Tables in One Head
<!-- The Idea | A scene | Why table 7 waits for a soup that nobody else has heard of -->
The restaurant has thirty tables under old trees, and five waiters with six tables each. Tables 5 to 10 belong to Paulo.

![A garden restaurant with trees at its edge: wooden tables with benches stand around a circle of paving, with flower pots and a yellow parasol](./figures/beer-garden.jpg)
*Figure 1: Count the tables, and imagine that you alone have to remember what each of them has ordered. The restaurant in the story is invented and larger. Photo: Mtaylor848, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:Beer_garden,_Royal_Oak,_Wetherby_%286th_August_2021%29_001.jpg). Scaled down.*

Paulo is proud that he never writes anything down. Six tables, who had what, who's still waiting: it's all in his head. That's quick. He never walks anywhere to look something up, and he doesn't need a pen.

At table 7 sit Nadia and Joel. They've had three lemonades, and at five to nine Nadia orders a soup.

![Four pictures. At five to nine Nadia orders a soup, and Paulo keeps it in his head. At nine his shift ends and he goes home. At ten past nine Amina comes, and she knows nothing of a soup. At half past nine nobody can say what table 7 has to pay](./figures/shift.svg)
*Figure 2: Nobody made a mistake. The order was in the one place that went home at nine.*

At nine his shift ends. Amina takes over his tables, friendly and awake, and she knows nothing: not the soup, not the three lemonades. The same thing would have happened if Paulo had felt ill at half past seven. And as long as he's here, only *he* can serve table 7. If he's busy with table 5, Joel waits, even when four other waiters have nothing to do.

What a waiter has to know about the tables is called **state**: everything from before that matters for what comes next. The question of this page is where to keep it. The restaurant tries three other places.

<a id="id-02"></a>
## `ID-02` Strokes on a Coaster
<!-- The Idea |  | What changes when the guest's own table remembers, and why each stroke is signed -->
The first idea is old. Every guest has a coaster under the glass. For each lemonade the waiter draws a stroke on it, a dish is written down as a word, and what has been served is crossed out.

![On the left Amina reads the coaster of table 7 while Paulo walks home: three strokes, the word soup, and the signature "3 + soup, Paulo". On the right two strokes are rubbed out, but the signature still says 3, and Amina doesn't accept it](./figures/coaster.svg)
*Figure 3: Amina has never seen table 7 before. One look at the coaster, and she can go on where Paulo stopped. And she sees at once if somebody has rubbed out a stroke.*

Now any waiter can serve any table. Any waiter can add up what table 7 has to pay. Paulo goes home, and the coaster stays.

But the coaster lies in front of the *guest*, and a guest has fingers. Joel could rub out two strokes. So the waiters sign what's on it, all of it: "3 + soup, Paulo", in a way that guests can't imitate. A bare "Paulo" would be worth nothing, because it would still be there after the strokes are gone. If the strokes and the signature don't fit together, the coaster isn't accepted.

Two weaknesses stay. A coaster is small: a family that orders forty things needs a stack of them. And everybody at the table can read it.

<a id="id-03"></a>
## `ID-03` Board in the Kitchen
<!-- The Idea |  | What one shared place costs: a walk for each question, and one thing that can fall down -->
The second idea is a big board in the kitchen, with a line for every table. Whoever takes an order walks in and writes it down. Whoever needs to know something walks in and reads.

![The kitchen board with lines for tables 5, 7 and 23. Paulo writes and Amina reads. On the right the board has fallen down, and nobody knows who ordered what](./figures/board.svg)
*Figure 4: The board forgets nobody when a waiter goes home. In return everybody walks there for every question, and everybody depends on it.*

The guests can't change anything here, there's room for a hundred dishes, and Amina knows everything on her first evening. The price is the walk: half a minute there and back, for every question. And one evening the board falls off the wall. Then it isn't one waiter who has forgotten six tables. The whole garden stops.

<a id="id-04"></a>
## `ID-04` Eleven Steaks
<!-- The Idea |  | Why the cook at the grill keeps everything in his head, and how he goes home all the same -->
Ivo stands at the grill. He has eleven steaks on the fire and all of them in his head: which one was turned when, which one is for whom. Every steak has to be turned every two minutes, so there's one to turn about every eleven seconds. If he walked to the board and back each time, half a minute, they'd burn.

So Ivo keeps the state in his head *on purpose*. It has to be where the work is. But then two rules follow. All steaks are his, and nobody else touches them. And he can't just go home at nine.

![Ivo and Dora stand side by side at the grill with eleven steaks. Ivo explains, Dora repeats, and then she takes the tongs](./figures/grill.svg)
*Figure 5: For five minutes two cooks stand at one grill, but only one of them holds the tongs. When Dora knows everything, the tongs change hands.*

At five to nine Dora comes and stands next to him. He tells her about all the steaks, and he goes on turning them while he talks. Then he tells her what has changed in the meantime. When there's nothing left to tell, he hands her the tongs. From that moment on she's the cook, and he touches nothing any more. No steak notices.

<a id="id-05"></a>
## `ID-05` From Garden to Program
<!-- The Idea |  | Which part of a web shop is the waiter, the coaster, the board and the grill -->
Nadia sits at home and puts three lemonade glasses and a soup bowl into the cart of a web shop. The shop's program is the waiter. It runs on many computers at once, and each running copy is one waiter.

Several times a day the programmers have a new version. Then every copy is stopped and a new one is started: the shift ends. If the cart was in the memory of the program, it's gone now, as if Nadia had never been there.

A service that keeps nothing between two questions is called **stateless**. Any copy can answer, and any copy can go home. One that does keep something is **stateful**. The name "stateless" is a little unfair. The cart hasn't disappeared, somebody else remembers it.

| Word | In the garden | In plain words |
|---|---|---|
| **State** | strokes, the soup, the steaks | everything from before that matters for what comes next |
| **Instance** | Paulo, Amina | one running copy of a program |
| **Deploy** | the end of the shift | a new version replaces the running one, and its memory starts empty |
| **Stateless** | a waiter who reads the coaster or the board each time | keeps nothing between two questions, so any copy will do |
| **Stateful** | Paulo without a pen, Ivo at the grill | keeps something, so it has to be *this* copy |
| **Token** | the signed coaster | a note that the customer carries, which only the shop can write |
| **Shared store** | the board in the kitchen | one place that all copies ask |
| **Handover** | Dora next to Ivo | the new copy learns everything before the old one stops |

**Where the picture stops being true.** There's only one coaster on the table, but a token can be copied. Whoever keeps an old copy with one stroke can show it again tomorrow, and its signature is still genuine. Paulo can be called at home, while a program that has ended can't be asked anything. And a new waiter needs an evening to learn his job. A new copy of a program can be ready within a second, so shops change them all the time.

**Where you've met it.** You're filling in a long form, the shop is updated in the meantime, and when you send it you're logged out and the form is empty: that may well have been a head. You put something into a cart on your phone, and it's there on your laptop too: that's a board. You log in once and stay logged in for days, often because your browser shows a signed note with every click. And when a video call freezes for a moment and goes on, a new copy may just have taken the tongs.

**In one breath**: every service has something to remember, and the only choice is who does it. The program's own memory is quick but goes home with every new version, a signed note at the customer's survives that but is small and can be shown again, and a shared board knows everything but costs a walk each time and must not fall down. Where even the walk is too long, the state stays in one head on purpose, and then it has to be handed over like a grill full of steaks.

How much does the walk cost, how does a program sign a note, and what belongs where?

# Level 2: How it works
The garden is now a web shop called Maré. Instead of thirty tables it has 300,000 open carts, and instead of five waiters 24 copies of a program that's called `cart`. One of the carts is Nadia's, with three lemonade glasses and a soup bowl.

These words come up from here on:

- A **server** is a computer, or a program on it, that answers others over a network. A **request** is one question to it. An **instance** is one running copy of the program.
- **ms** is a millisecond, a thousandth of a second. **KB**, **MB** and **GB** are a thousand, a million and a billion bytes, and a byte is about one letter.
- The **memory** of a program is where it keeps its things while it runs. When it ends or crashes, they're gone. What's on a **disk** stays.
- A **load balancer** stands in front of the instances and chooses one for each request, like somebody at the garden gate.
- A **cookie** is a short text that a server gives to a browser. The browser sends it back with every later request to the same shop. [Cookies](../../../apis-backend/http-messages/cookies/README.md) has the details.
- A **session** is what a server remembers of one visitor between two clicks: the login, the cart.
- A **connection** is an open line between two programs, like a phone call that nobody has ended yet. Both ends keep it in their memory.
- A **cache** is a place for copies that are quicker to reach than the original. When it's full, it throws some away, and they're fetched again when somebody needs them.
- A **health check** is a small question that the balancer asks each instance every few seconds: "are you all right?" Who doesn't answer gets no more visitors.
- A **database** keeps data in tables on a disk. A **[key-value store](../../../data-storage/database-families/key-value-stores/README.md)** is simpler: it gives you what's stored under one name, usually out of memory, and quickly. **Redis** is a widely used one.

![The parts. Nadia's browser with its cookie asks the load balancer, which picks one of 24 instances of cart. The instances read and write the carts in a shared store. Below, the orders database](./figures/parts.svg)
*Figure 6: The same garden with the board. The cookie holds only a number, and the store knows the cart that belongs to it. Any of the 24 instances can answer.*

One click of Nadia's, one more glass, goes like this:

1. **Click.** Her browser sends "one more glass", and her cookie with the number of her cart.
2. **Choose.** The balancer gives the request to any instance, say number 17.
3. **Read.** Instance 17 asks the store for the cart with this number. It has never heard of Nadia.
4. **Change.** It adds the glass and writes the cart back.
5. **Answer.** The new cart goes to the browser, and instance 17 forgets it.
6. **Next click.** It lands at instance 4, which does the same.

## Reference cart service
Maré is invented. The page uses these values everywhere:

| Parameter | Value | Origin |
|---|---|---|
| Instances of `cart` | 24, all alike | set |
| New carts per day | 3.6 M, of which 1 M become orders | set |
| A cart is open for | 2 hours on average | set |
| Open carts | 3.6 M / 24 h × 2 h = 300,000, or 12,500 per instance | calc |
| Requests that need the cart | 9,000/s on a strong evening: every page shows how many things are in it | set |
| Deploys | 6 a day, one every 4 hours. All 24 instances are replaced, in 4 groups of 6 | set |
| One question to the shared store | 0.25 ms, there and back inside one building | set, [Latency Numbers](../../capacity-estimation/latency-numbers/README.md) |
| A cart in the store | 1 KB, thrown away a day after its last change | set |
| The shared store | there 99.95 % of the time | set |
| A game | 500 things that move, 60 steps a second | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude. A cart is *open* while somebody is shopping with it. The store keeps it longer, in case they come back.

<a id="pl-06"></a>
## `PL-06` What "Stateless" Promises
<!-- Places | Four places for one cart | What an instance may keep, and the one test that tells the two kinds apart -->
Amina may keep an order in her head while she walks from the table to the kitchen. That's fine, because it ends with the walk. A stateless service may use as much memory as it likes *during* a request. It just mustn't rely on finding anything there at the next one.

HTTP, the language between browser and server, is built that way. Its standard calls it a stateless protocol: each request can be understood without knowing the ones before. [[1]](#r1) So everything that's needed has to come with the request, or be fetched from somewhere. The well-known rules for web apps called "[The Twelve-Factor App](../../code-organization-styles/twelve-factor-app/README.md)" say the same of the program: whatever has to last belongs in a separate service, usually a database. [[2]](#r2)

There's a simple test. **Stop any instance between two clicks. Does any customer notice?** If not, it's stateless. What you win:

- **Any instance will do.** The balancer can give each request to whoever is least busy.
- **More instances help at once.** Number 25 serves customers in its first second. How far that carries: [Vertical vs Horizontal Scaling](../../scaling-techniques/vertical-vs-horizontal-scaling/README.md).
- **A crash is small.** The requests that were under way fail, and the browser can ask again. No cart is lost.
- **A deploy needs no permission.** At eleven in the morning is as good as at three at night.

And what you pay is a place for the state, outside. The next four topics are the four places.

<a id="pl-07"></a>
## `PL-07` Memory & Sticky Sessions
<!-- Places |  | Why a cart in memory needs a guard at the gate, and what the guard can't do -->
Paulo's head is the easiest place of all: a dictionary in the program, two lines of code. On the programmer's laptop it works perfectly, because there's only one instance.

With 24 it fails at the second click. The cart is in the memory of instance 17, and the next request goes to any of the 24. The chance that it's 17 again is 1 in 24, about 4 %. Nadia's cart is there, then empty, then empty, then there again.

The usual repair is a **sticky session**. The balancer remembers, mostly with a cookie of its own, which instance a visitor had first, and it sends them there every time. That's the garden's rule that table 7 belongs to Paulo. Now the cart is always found. But the rule only fixes the routing, and three things stay as they were:

- **The shift still ends.** At the next deploy instance 17 is stopped, with 12,500 carts. All 24 are replaced, so in the end every open cart is gone. Level 3 counts them.
- **New instances don't help the old ones.** Double the number at eight in the evening: whoever is stuck to an old, crowded instance stays there. Only new visitors go to the new ones.
- **One bad instance has regular customers.** Say number 17 answers everything with an error, while it still answers the health check with "fine", because that small question doesn't touch what's broken.

```text
$ python3 carts.py sticky
one of 24 answers every request with an error, and its health check says yes
sticky:     4.2% of the visitors get nothing but errors = 12,500 of 300,000
not sticky: 4.2% of the clicks fail, for everybody. After a second try 0.17%
a visitor with 10 clicks sees at least one error: 35%
```

The two rows fail equally many clicks. But without stickiness a visitor tries again and lands elsewhere, so of 1,000 clicks only about 2 fail twice. With it, 12,500 people can click as often as they like. For them the shop is closed, and the average shows 96 % of good answers. The last line is the price of spreading: a third of all visitors see one error in ten clicks, if nothing repeats the request for them.

Stickiness is fine where losing the state only costs time, such as a cache that's already filled with the visitor's product pictures. Then it's a tip for the balancer and not a promise to the customer. How balancers do it: [Sticky Sessions](../../../networking/load-balancing/sticky-sessions/README.md).

<a id="pl-08"></a>
## `PL-08` Shared Store
<!-- Places |  | What the walk costs at 9,000 requests a second, and what if the board falls -->
The board is the usual answer for carts, and its cost is smaller than most people expect. A question takes 0.25 ms. A page that takes 100 ms doesn't notice.

Only about two questions are on their way at any moment: 9,000/s × 0.00025 s = 2.25. (If 10 people come into a shop per minute and each stays 3 minutes, there are always about 30 inside: [Little's Law](../../../reliability-performance/performance-laws/littles-law/README.md).) The open carts take 300,000 × 1 KB = 300 MB, and the 2.6 M that nobody buys in a day another 2.6 GB. That fits into the memory of one machine. If a cart is changed five times, there are 3.6 M × 5 / 86,400 s = 208 writes per second (**calc**). A single machine of a store like Redis manages this easily: an example in its manual counts 180,000 simple writes a second, with the asking program on the same computer. [[22]](#r22)

So the walk isn't the problem. The wall is.

- **When the store is away, all 24 instances are.** A store that's there 99.95 % of the time is missing for 0.0005 × 30 days = 21.6 minutes a month (**calc**). Decide beforehand what the shop does then. Maré shows the page without the number on the cart, and lets people browse.
- **It needs a second copy.** On another machine a **replica** follows along and takes over within seconds or minutes if the first one fails. But Redis says "yes" to the shop first and sends the change to the replica a moment later. [[4]](#r4) If the machine breaks down in that moment, the last changes are missing. The customer's last glass may be gone, and the shop can live with that. How to wait for the second copy, and what that costs: [Synchronous vs Asynchronous Replication](../../../distributed-systems/replication-mechanics/synchronous-vs-asynchronous-replication/README.md).
- **A store isn't a cache.** A cache may throw things away when it's full, since the original is elsewhere. Here the cart *is* the original. Redis can work either way, and a setting decides: with `maxmemory-policy noeviction` it refuses new data when it's full, instead of dropping old carts to make room. [[3]](#r3)
- **"In memory" is a question of how much you can lose** when the machine restarts. With the setting `appendonly yes` Redis writes each change to a file on its disk as well, and with `appendfsync everysec` a crash then costs about the last second. Without that file, Redis still saves a picture of everything now and then, and the last minutes are lost. [[5]](#r5) For a cart one second is fine. For a payment it isn't, that belongs in the database.
- **Give every cart an end.** Maré keeps it for a day. Two weeks would be friendlier, but then 2.6 M × 14 × 1 KB = 36 GB lie there (**calc**), more than ten times as much. With no end at all the store fills up, and then it refuses everybody's cart.

Most web shops are written with a **framework**, a ready-made skeleton for web programs. It decides for you if you say nothing, and the decisions differ:

| If you say nothing | Sessions are | In the garden | So |
|---|---|---|---|
| Express (JavaScript), `express-session` | in the memory of the instance. Its manual warns that this store "is purposely not designed for a production environment" [[6]](#r6) | Paulo's head | set a `store` |
| PHP | in files on the server's own disk [[7]](#r7) | Paulo's notebook in Paulo's pocket | set `session.save_handler` to a shared store |
| Django (Python) | in the database [[8]](#r8) | the board | fine |

<a id="pl-09"></a>
## `PL-09` Signed Token
<!-- Places |  | How the browser carries the state, and what a signature does and doesn't promise -->
The coaster saves the walk. The instance gives the browser the *whole* state as a cookie, and the browser brings it along with each click. No instance has to ask anybody.

So that nobody rubs out a stroke, the server adds a signature. It takes the text and a secret key, which only the instances know, and computes 32 bytes from both with a method called **HMAC**. Whoever changes one letter of the text would need other 32 bytes, and can't compute them without the key. Here are the first 8 of the 32 bytes, for two coasters and the key `garden-key`:

```text
$ python3 coaster.py sign
3 + soup -> eeae4f7e55b9d0c5 ...
1 + soup -> ad44f3012beee481 ...
```

One digit in the text, and nothing in the signature is like before. When the cookie comes back, the instance computes the signature again. If it's the same, the text is genuine.

That takes a few millionths of a second (Level 3 measures it). The walk to the store takes 250 millionths. But look at what the signature promises: *we wrote this*. It doesn't promise three other things.

| Not promised | In the garden | What follows |
|---|---|---|
| that nobody else can read it | the coaster lies open on the table | no secrets inside. The text is only packed, not locked |
| that it's the newest one | a copy of yesterday's coaster | an old cookie is accepted until it expires. Put an end date in, and never "voucher used: no" |
| that you still want it | the guest is banned, the coaster is still good | you can't call it back. Keep its life short, 15 minutes for example |

And it's small. Browsers only have to accept 4,096 bytes per cookie [[9]](#r9), and the cookie travels *with every request*, also with those that don't need the cart.

So it suits what's small, seldom changes and may be a few minutes old. "This is Nadia, until 9:15" is the perfect case. Her cart, which changes and grows, is better off on the board. Then the cookie holds only the number of the cart: 16 random bytes that nobody can guess.

<a id="pl-10"></a>
## `PL-10` State on Purpose
<!-- Places |  | When even a quarter of a millisecond is too far, and which duties come with it -->
Some work is a grill. A game server computes the world 60 times a second, so it has 16.7 ms for each step. Say 500 things move in it. If each one were read from a store and written back, one after the other, that would be 500 × 2 × 0.25 ms = 250 ms (**calc**). Fetching the whole world at once would work, but then it travels twice through the network for every step, 60 times a second, for each game.

The other reason is order. When two people type in the same document, somebody has to decide who was first. One owner in whose memory the document lives does that without asking anybody.

Services of this kind are games, shared documents, stock exchanges, video calls, programs that count clicks as they come in, and every database. At the bottom of every "stateless" system stands a stateful one. The state was moved to where somebody looks after it.

Whoever keeps state on purpose takes on four duties, and each one has a topic in Level 3:

1. **One owner.** Each document has exactly one instance, and everybody's requests are led there by the *document*, not by the visitor. That's the difference to a sticky session: Nadia and Joel have to reach the same instance.
2. **Handover.** Before a planned stop, a new owner learns everything.
3. **Recovery.** A crash gives no warning. So there's a copy outside, and a list of what has changed since.
4. **A long goodbye.** Deploys take minutes or hours instead of seconds.

Kubernetes is the program that starts, stops and replaces instances in many companies. You tell it which kind you have. As a *Deployment*, all instances are alike, and any may be replaced by any other. As a *StatefulSet*, each has a name of its own, and if you wish a disk, and gets them back after a restart. They're "not interchangeable", as the manual says, and by default they're started one after the other. [[10]](#r10) The handover itself is still up to your program.

<a id="pl-11"></a>
## `PL-11` Which State Goes Where
<!-- Places |  | Eight kinds of state with size, use and what their loss means -->
Three questions decide: how big is it, how often is it used, and what does it mean if it's gone? Go through your service with them, because hardly any service has only one kind of state.

| State | Size | Used | If it's lost | Place |
|---|---|---|---|---|
| "This is Nadia" | 150 bytes | every request | log in again | signed token for 15 minutes, and behind it a longer login on the board that can be ended |
| Cart | 1 KB | every page | an annoyed customer, perhaps a lost sale | shared store that also writes to disk |
| Order, payment | 2 KB | a few times | money is missing | database |
| Upload under way, a video | 2 GB | once per part | start again from 0 % | each part straight into the file storage, the list of parts in the database |
| "3 wrong passwords" | 16 bytes | every try | somebody gets a few more tries | shared store, no disk needed |
| Open document | 5 MB | many times a second | the work of an afternoon | memory of one owner, and a list of changes on a disk elsewhere |
| Running game | 1 MB | 60 times a second | the round is over | memory of one owner. Only the result goes to the database |
| Copy of a product page | 50 KB | thousands of times a second | the next one is slower | memory of each instance, it's only a copy |

Sizes and frequencies are **typ**. The last row matters: a stateless service may keep *copies*. Its memory only mustn't be the one place where something is. And an open connection isn't in the table, since it can't be stored anywhere. It lives in one instance and ends with it, so the client has to be able to open a new one: [WebSockets](../../../apis-backend/push-streaming-styles/websockets/README.md).

For Maré that makes: login on the coaster, cart on the board, order in the database, nothing in the heads. What exactly happens to Nadia's cart in the second in which a head goes home, and how does somebody take over a grill of 30 GB without a steak burning?

# Level 3: Under the hood
The end of Paulo's shift again, in milliseconds. Then the bytes of a coaster, a grill of 30 GB that changes hands, and three companies in which the question "who remembers it?" was the whole story.

For the measurements and calculations of this level:

| Parameter | Value | Origin |
|---|---|---|
| Computer of all measurements | Apple M1 Max, macOS, Python 3.9 or later with its SQLite | |
| Toy deploy | 4 instances with 100 carts each, replaced one after the other | set |
| Stateful service `trends` | counts in memory what visitors click, 30 GB per instance, 20 MB of changes per second | set |
| Copy between two machines, the whole state or changed blocks of it | 1 GB/s | set |
| Replaying single changes from a list | 50 MB/s, because each one is read and computed again | set |

<a id="ds-12"></a>
## `DS-12` A Deploy in Slow Motion
<!-- The Deploy | Second by second | What happens to 400 carts in the second in which four instances are replaced -->
At nine Paulo went home and table 7 was forgotten. Here Paulo is a real process with 100 carts, one of them Nadia's, and three colleagues have 100 each. A **process** is a running program with a memory of its own. Then a new version is rolled out, one instance after the other. First with the carts in memory, then with a shared store.

![Slow motion in ten steps. First the store isn't used, and each instance that ends takes 100 carts with it, until 0 of 400 are left. Then the carts are in the store, the instances hold nothing, and 400 of 400 carts are left](./figures/deploy.svg)
*Figure 7: Both halves start and stop the same four processes. What differs is what a process takes with it. Times from one run each of `deploy.py head` and `deploy.py board`.*

| Step | In memory | With the store | In the garden |
|---|---|---|---|
| New first instance is ready | 72 ms, its memory is empty | 73 ms, nothing to learn | Amina arrives |
| The old one ends | 73 ms, 100 carts are gone | 74 ms, no cart is gone | Paulo goes home |
| Nadia clicks | her cart is empty | her cart is there | "Which soup?" |
| Second instance replaced | 149 ms | 150 ms | the next shift ends |
| Third | 227 ms | 224 ms | |
| Fourth | 300 ms, 0 of 400 left | 297 ms, 400 of 400 left | nobody of the old shift is left |

```text
$ python3 deploy.py head
waiter 1: new one ready at   72 ms, old one gone at   73 ms, Nadia's cart is EMPTY
waiter 2: new one ready at  148 ms, old one gone at  149 ms, Nadia's cart is EMPTY
waiter 3: new one ready at  226 ms, old one gone at  227 ms, Nadia's cart is EMPTY
waiter 4: new one ready at  298 ms, old one gone at  300 ms, Nadia's cart is EMPTY
head: 0 of 400 carts left

$ python3 deploy.py board
waiter 1: new one ready at   73 ms, old one gone at   74 ms, Nadia's cart is there
waiter 2: new one ready at  149 ms, old one gone at  150 ms, Nadia's cart is there
waiter 3: new one ready at  223 ms, old one gone at  224 ms, Nadia's cart is there
waiter 4: new one ready at  296 ms, old one gone at  297 ms, Nadia's cart is there
board: 400 of 400 carts left
```

Look at what's *missing* in the first run: an error. Every request was answered, with "200 OK" and an empty cart. No alarm rings. The programmers see a successful deploy, and only somebody who counts carts sees the hole. So count them: the number of open carts belongs on the same screen as the deploys.

The new instance was ready before the old one stopped, and that didn't help. Overlap protects *requests*. It protects state only if somebody uses the time to pass it on.

<a id="ds-13"></a>
## `DS-13` Lost Carts per Day
<!-- The Deploy |  | How many carts six deploys cost, and why letting visitors finish hardly helps -->
Six deploys a day and 300,000 open carts: is that 1.8 million lost carts? A little less, because after each deploy the carts have to fill up again.

By hand, with carts that stay open for 2 hours on average: if they end at random moments, the share that's still open after 4 hours is e^(−4/2) = 13.5 %. So 4 hours after a deploy 86.5 % of the usual number are open again, 259,400. Six times that is 1.56 M a day, or 43 % of the 3.6 M carts that are begun (**calc**). Not each of them is a lost sale. Some customers fill their cart again, and nobody knows how many don't.

![Curves of the carts lost per day against the number of deploys. In memory and with five minutes of draining they climb almost together, to 1.56 million at six deploys and towards 3.6 million. With an hour of draining it's 0.94 million at six, and there the curve ends, because more deploys don't fit into a day. With a shared store it's zero](./figures/lost.svg)
*Figure 8: The faster a company ships, the more an instance's memory costs it. Five minutes of draining can hardly be told from none. Computed by `carts.py`.*

**Draining** means that an instance that's about to stop gets no new visitors. Amazon's Application Load Balancer then waits 300 seconds, if you say nothing, so that *requests* under way can finish. The next click of a regular visitor already goes to another instance, which has never heard of the cart. [[11]](#r11) So with this balancer draining saves no cart at all. HAProxy and NGINX can do it differently. In their state `drain` the old instance still gets its regular visitors, and only them. [[23]](#r23) [[24]](#r24) The table computes that best case:

```text
$ python3 carts.py lost
deploys a day   memory   5 min of draining   1 hour of draining   store
            1  299,998             287,755              181,958       0
            2  598,513             574,087              363,016       0
            4 1,140,256           1,093,721              691,600       0
            6 1,556,396           1,492,879              944,002       0
           12 2,275,634           2,182,764          doesn't fit       0
           24 2,832,979           2,717,364          doesn't fit       0
6 deploys, single carts simulated: 1,560,620
```

After 5 minutes e^(−1/24) = 96 % of the carts are still open and get lost all the same. After an hour it's 61 %. And time is short: Maré replaces its instances in 4 groups, one after the other. With one hour per group a deploy takes 4 hours, and then the next one begins. That's the end of the curve, more than six a day don't fit. To save nearly all carts you'd have to wait 8 hours per group, and a single deploy would take 32.

The last line of the output is a check: the same day with single, random carts instead of a formula. It comes out within half a percent.

<a id="tk-14"></a>
## `TK-14` A Token, Byte by Byte
<!-- The Coaster | What's really on it | 161 characters taken apart, and their size against an ID -->
A coaster with Nadia's cart looks like this on its way to the browser and back:

```http
HTTP/1.1 200 OK
Set-Cookie: cart=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiJuYWRpYSIsImNhcnQiOnsiZ2xhc3MiOjMsImJvd2wiOjF9LCJleHAiOjE3OTgwMDAwMDB9.wCO0xpfvDLns-VoQAv88Mj_Sr3WXTedprs7NyJ-bsc0; Max-Age=900; Path=/; Secure; HttpOnly; SameSite=Lax

GET /cart HTTP/1.1
Host: shop.example
Cookie: cart=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiJuYWRpYSIsImNhcnQiOnsiZ2xhc3MiOjMsImJvd2wiOjF9LCJleHAiOjE3OTgwMDAwMDB9.wCO0xpfvDLns-VoQAv88Mj_Sr3WXTedprs7NyJ-bsc0
```

The format is a [JSON Web Token](../../../security/authentication/json-web-tokens/README.md), JWT. [[12]](#r12) Two dots divide it into three parts.

![The token in three colored parts: header with 36 characters, payload with 80, signature with 43. Next to each part stands what it means](./figures/token.svg)
*Figure 9: The first two parts only look secret. Anybody can turn them back into text. Only the third part needs the key. Made by `coaster.py parts`, with the key `garden-key`.*

- **Base64url** writes 3 bytes as 4 letters, digits, `-` or `_`, so that nothing gets lost in a cookie. The header has 27 bytes, 27 × 4 / 3 = 36 characters.
- **`exp`** is the end date, in seconds since 1 January 1970. 1798000000 is in December 2026. On that second and after it, the token must not be accepted.
- **The signature** covers header, dot and payload together. 32 bytes are 43 characters.
- **`HttpOnly`** keeps scripts in the page away from the cookie, **`Secure`** sends it over encrypted connections only.

The header is a trap. It says how the token is signed, and it's written by whoever sends the token. Some libraries believed it: with `"alg":"none"` they accepted a token without any signature. So the program has to fix the method itself and never read it from the token. [[13]](#r13) The programs of this page do that: they never look at `alg`.

**What it costs**, as the cart grows, against 16 random bytes as an ID:

```text
$ python3 coaster.py
lines in the cart   token   ID   token at 9,000 requests/s   ID
                2     161   32              1.4 MB/s            0.3 MB/s
               10     283   32              2.5 MB/s            0.3 MB/s
               50     869   32              7.8 MB/s            0.3 MB/s
              200    3069   32             27.6 MB/s            0.3 MB/s
```

A cart with two lines costs 5 times as many bytes as the ID, one with 200 lines 96 times. That's a good deal of traffic, and it comes from the visitors' phones, where sending is slowest. In return each request saves a trip to the store. How much is a trip? Without the network, one look into each place takes:

```text
$ python3 bench.py
head: a dictionary                            0.09 µs
coaster: check the signature, read JSON       4.78 µs
board: SQLite in the same process             9.21 µs
a question to another thread and back         8.16 µs
```

All four are tiny against the 250 µs of a real trip through the network. It isn't the looking up that costs time, it's the way. The last line is a question to another thread inside one computer, so it shows the least that asking somebody costs.

**The same trick before computers.** For centuries the English treasury gave receipts of wood. The amount was cut as notches across a stick, and then the stick was split lengthwise, through the notches. The payer took one half, the treasury kept the other. [[14]](#r14)

![Flat sticks of dark wood with rows of notches along the edge](./figures/tally-sticks.jpg)
*Figure 10: Medieval tally sticks. Look at the notches at the edge: whoever cut one more into their half would find that it's missing on the other. Photo: Winchester City Council Museums, [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0), [source](https://commons.wikimedia.org/wiki/File:Medieval_tally_sticks.jpg).*

The holder can carry it, everybody can read it, and nobody can change it alone. One thing is different: the treasury had to keep its halves, while a server that signs keeps only one key for all.

<a id="tk-15"></a>
## `TK-15` Old Copy, Two Tabs, Logout
<!-- The Coaster |  | Three ways to go wrong with a genuine signature -->
Joel has understood the signature. He doesn't rub anything out. He takes a copy of the coaster while there's one stroke on it.

![Three pictures. At ten to eight Joel has a coaster with one stroke. At nine it has three strokes and a soup, but he has kept a copy. At half past nine he shows the copy to Amina, who accepts it](./figures/old-coaster.svg)
*Figure 11: The signature is genuine, because Paulo really wrote it. It just isn't the last thing that he wrote.*

**The old copy.** This is called a **replay**. Django's manual warns of it for sessions in cookies: a signature can't guarantee that you get back the *last* thing you sent. [[8]](#r8) For a cart that's harmless, Joel only gets fewer glasses. For "voucher used: no" or "3 wrong passwords" it's a hole. An end date shortens the time, and only a note on the server's side closes it.

**Two tabs.** Nadia clicks in two tabs at once. Both requests carry the same coaster with three strokes, two instances each add something of their own, and both send back a new one. The browser keeps the later answer, and the other change is gone. With a shared store the same happens if you read, change and write without care. There it can be cured, with a version number that's compared at the moment of writing: [Optimistic vs Pessimistic Locking](../../../data-storage/isolation-locking/optimistic-vs-pessimistic-locking/README.md), and exercise 2. In a cookie there's nobody who could compare.

**Logout.** "Log out" deletes the cookie in this browser. A stolen copy goes on working until `exp`. A list of ended tokens would help, and every instance would have to look into it with each request. That's the walk to the board again. So most services take the middle way:

| Part | Lives | Checked | Can be ended |
|---|---|---|---|
| Token "this is Nadia" | 15 minutes | in the instance, no trip | no, it runs out |
| Renewal ID, 16 random bytes | 30 days | in the database, once per 15 minutes | yes, at once |

At one click every 30 seconds that's one trip instead of 30 (**calc**, 15 × 60 / 30), and a stolen token is worth at most 15 minutes.

**The key** is state too, the one thing that all heads must share. If it's changed in one step, every coaster in the garden is worthless. And while the deploy runs, instances with the new key and instances with the old one refuse each other's cookies. Django therefore has a list for old keys, `SECRET_KEY_FALLBACKS`: new cookies are signed with the new key, old ones are still accepted. [[15]](#r15) Break it, part 1, shows why that takes two rounds.

<a id="tk-16"></a>
## `TK-16` Hidden State
<!-- The Coaster |  | Five things that make a "stateless" service remember after all -->
Nobody writes "stateful" on these. The service is called stateless, its carts are on the board, and still something stays in the heads:

| What | Why nobody notices at first | What happens | Instead |
|---|---|---|---|
| **A file on the local disk**, such as an uploaded photo | works with one instance | 23 of 24 instances don't have it | file storage for all |
| **A counter**, "5 tries, then wait" | counts correctly, for itself | with 24 instances an attacker gets 24 × 5 = 120 tries | counter in the shared store |
| **A timer**, "every night at two" | runs once on the laptop | runs 24 times, customers get 24 mails | one scheduler, or a lock |
| **A cache in memory** | everything is fast, once it's filled | after a deploy all 24 start empty at once and storm the database: [Cache Stampede](../../cache-operations/cache-stampede/README.md) | replace a few at a time, fill it first |
| **An object that's used again** for the next request | saves a little work | one customer's data shows up at another's | a new object for each request |

The last one is the nastiest. This small program has one dictionary for the data of the current request, and empties it before each new one. That looks clean. But a piece of background work still holds it from request 1:

```python
# State that nobody meant to keep: one dictionary, used again for each request. Run: python3 hidden.py
def serve(shared):
    box = {}
    def request(cookie):                        # what a web server hands to the program
        env = box if shared else {}
        env.clear(); env.update(cookie=cookie, answer=None)
        return env
    def background(env):                        # a report from request 1 that's finished late
        who = env["cookie"]                     # reads the cookie ...
        yield
        if who: env["answer"] = f"you are {who}"                        # ... and writes the answer's cookie
        yield
    first = request(None)                       # 1: somebody who isn't logged in
    late = background(first)
    request("nadia")                            # 2: Nadia. The background work starts now
    next(late)
    third = request("joel")                     # 3: Joel. The background work ends now
    next(late)
    return third["answer"]

print("one dictionary for all requests: Joel's browser is told:", serve(shared=True))
print("a new one for each request:      Joel's browser is told:", serve(shared=False))
```

```text
$ python3 hidden.py
one dictionary for all requests: Joel's browser is told: you are nadia
a new one for each request:      Joel's browser is told: None
```

The late work begins while Nadia's cookie is in the dictionary and ends when Joel's request is using it. So Joel's browser is told that it's Nadia. With a new dictionary for each request, the late work still holds its own old one, with no cookie in it, and nothing happens. This is more than a toy, as the first real case shows.

A test that finds most of these: run at least two instances on the programmer's laptop too, without stickiness, and restart one of them all the time.

<a id="gr-17"></a>
## `GR-17` Handover at Work
<!-- The Grill | State on purpose | How 30 GB change hands while 20 MB of it change every second -->
Ivo doesn't put the tongs down to tell Dora everything. He tells her while he's working, and stops only for the last sentence. Programs do it the same way. The state of our reference service `trends` is 30 GB, and copying that takes 30 s. Nobody wants to wait 30 s.

![Slow motion in eight steps. Ivo copies 30 GB to Dora and goes on working. In those 30 s, 600 MB change, and they're sent in 0.6 s. In that time 12 MB change. Then Ivo closes, sends the last 12 MB in 12 ms, and Dora is the owner](./figures/handover.svg)
*Figure 12: Each round is 50 times smaller than the one before, because changes come in at a 50th of the speed of the copy. Computed by `carts.py handover`.*

| Time | Who has the tongs | What happens | Still missing at Dora |
|---:|---|---|---:|
| 0 s | Ivo | the big copy begins, and Ivo writes down what changes | 30 GB |
| 30 s | Ivo | the copy is there | 600 MB, 30 s × 20 MB/s |
| 30.6 s | Ivo | those 600 MB are there too | 12 MB, 0.6 s × 20 MB/s |
| 30.6 s | nobody | Ivo **closes**: from now on he accepts nothing | 12 MB |
| 30.612 s | Dora | the rest is there, the guests are sent to her | nothing |

So the guests wait 12 ms instead of 30 s. What's sent in the later rounds are the changed blocks of memory, simply copied over the old ones, and that's as fast as the first copy. A formula says when that works: after n rounds, state / speed × (changes / speed)ⁿ is left to wait for. Here that's 30 s × (20 / 1,000)² = 12 ms (**calc**). If changes come in as fast as you can copy, the rounds never get smaller, and you have to slow the guests down. And if Ivo sent a list of single changes instead, at 50 MB/s, each round would only be 2.5 times smaller: after eight rounds 30 s × (20 / 50)⁸ = 20 ms (**calc**). That works too, it only takes longer.

Whole computers are moved this way. In 2005 researchers moved a running game server, a virtual machine with Quake 3 and its players, to another computer. The network connections stayed open, and it stood still for about 60 ms. [[16]](#r16)

Two details decide whether it really works:

- **The copy is blurred.** It takes 30 s, so its first part is older than its last. That's all right only because *all* changes since the beginning of the copy are applied afterwards, and because each says "set steak 4 to 7" and not "one more". Then applying one twice does no harm.
- **The clock of Kubernetes.** It asks an instance to stop and kills it after 30 seconds, if you say nothing. [[17]](#r17) The big copy alone takes 30 s here. So raise `terminationGracePeriodSeconds`, and let the new one start copying *before* the old one is asked to stop. A StatefulSet does it the other way round: it deletes the old instance first and then starts the new one under the same name. [[10]](#r10) There the tongs have to go to a colleague who's already at work.

<a id="gr-18"></a>
## `GR-18` Two Owners
<!-- The Grill |  | Why "I think I'm the owner" isn't enough, and what has to refuse the old one -->
The dangerous moment is the one in which the tongs change hands. If Dora begins and nobody has told Ivo, two cooks turn the same steaks, and each believes that they know them all. That's called a [split brain](../../../distributed-systems/failure-models/split-brain/README.md).

It doesn't take a mistake in the program. Ivo's computer stops for ten seconds, somebody decides that he's dead, and Dora takes over. Then Ivo wakes up in the middle of a sentence. He can't know that ten seconds have passed, so he finishes his write.

![Four pictures. Ivo is cook number 1 and freezes in the middle of a movement. Dora takes over, and the book now knows number 2 as the newest. Dora's entry with number 2 is accepted. Ivo wakes up and writes with number 1, and the book refuses](./figures/frozen.svg)
*Figure 13: Ivo does nothing wrong. He just doesn't know that it's later than he thinks. The book knows. The same numbers come out of `build/answer4.py`.*

That's why it isn't enough to ask Ivo. The *place that both write to* has to refuse him. Each new owner gets a higher number, every write carries it, and the store accepts only the highest: a **fencing token**. Exercise 4 builds one, and [Distributed Locks & Fencing Tokens](../../../distributed-systems/coordination-services/distributed-locks-fencing-tokens/README.md) has the whole story.

And the guests have to find the right cook. The balancer needs the document in the request, for example `/doc/4711`, and a table that says "4711 is at instance 9". While that table changes, some requests still go to the old owner. It answers "moved", and they ask again. In `build/step4.py` that's one line.

<a id="gr-19"></a>
## `GR-19` Recovery Time
<!-- The Grill |  | How long a crashed owner is away, by the size of its state -->
A handover needs an owner who's still alive. After a crash there's only what lies outside: a copy, and a list of the changes. The clicks of the visitors wait in that list too, until somebody works again. How long does it take, for `trends`?

```text
$ python3 carts.py recover
GB    copy alone   + changes, copy 1 min old   copy 10 min old   log of the newest values
1            1 s                       42 s             402 s                        33 s
10          10 s                       57 s             417 s                       333 s
30          30 s                       90 s             450 s                     1,000 s
100        100 s                      207 s             567 s                     3,333 s
all changes of one day, whatever the size: 16 hours
```

- **The copy alone** is quick, and forgets everything since it was made.
- **The copy, then the changes since** forgets nothing. By hand for 30 GB: the copy takes 30 s to load. It was a minute old, that's 60 × 20 = 1,200 MB of changes, and 30 × 20 = 600 MB more came in while it was loading. 50 MB/s are replayed and 20 MB/s of new ones arrive, so the pile shrinks by 30 MB/s, and 1,800 / 30 = 60 s. In all 90 s (**calc**). If the copy is ten minutes old, it's 450 s.
- **Only the list of changes** grows with the *history*, not with the state. After one day it's 86,400 s × 20 MB/s = 1.7 million MB, and replaying it at 30 MB/s takes 16 hours. Some lists are tidied up and keep only the newest value of each name. Then the list is about as large as the state: 30,000 / 30 = 1,000 s, almost 17 minutes.

![Three lines: minutes until an instance works again, against the size of its state. With a tidied list of changes 16.7 minutes at 30 GB and 56 at 100 GB. With a copy that's ten minutes old 7.5 minutes at 30 GB. With a copy that's one minute old 1.5 minutes](./figures/recover.svg)
*Figure 14: Two things decide how long this owner's visitors wait: how large the state is, and how old the last copy. At 30 GB with a fresh copy, loading takes 30 s and the changes 60 s. Computed by `carts.py`, with the set speeds of the table above. Put in your own.*

Three things follow. **Keep each owner small**: ten instances with 3 GB come back sooner than one with 30, and only a tenth of the visitors wait. If 90 s are too long, let a second instance follow along all the time, a **standby**, like a cook who watches the grill all evening. It costs double the memory. And **measure your own time to recover**, by killing an instance on a quiet morning. How a list of changes is written so that it survives a crash: [Write-Ahead Log](../../../data-storage/engine-internals/write-ahead-log/README.md).

<a id="rc-20"></a>
## `RC-20` GitHub, 8 March 2021
<!-- Real Cases | Who remembered what | How an object that was used again logged people in as somebody else -->
**What people saw.** On 2 March 2021 a user of GitHub, the platform for program code, reported something frightening. They were logged in as themselves, and suddenly as somebody else. A few hours later a second report came in. [[18]](#r18) Six days after the first one, *everybody* was logged out.

**What happened inside.** Each process of GitHub's web servers handles one request at a time, and the web server Unicorn kept one object for the data of the request, the `env`. It wasn't made new each time, it was emptied and used again. The worst that had come of it was a wrong value in an internal error report. Then a performance improvement added a background thread to the same process. When that thread had an error to report, the report still pointed at the object of an earlier request:

```mermaid
sequenceDiagram
    participant R as Requests
    participant E as env, used again
    participant B as Background thread
    R->>E: 1: a visitor without login
    B->>E: has an error, keeps a<br/>pointer to env for its report
    R->>E: 2: Nadia, logged in
    E->>B: the report reads the<br/>session cookie: Nadia's
    R->>E: 3: Joel, logged in
    B->>E: the report writes the<br/>session cookie: Nadia's
    E->>R: the answer to Joel<br/>carries Nadia's session
```

*Figure 15: Three requests and one late report, in just this order. The names are ours, the order is GitHub's. It's the program `hidden.py` in real life.*

| 2021 | |
|---|---|
| 8 February to 5 March | the mistake is live at various times, for less than two weeks in all [[19]](#r19) |
| 2 March | two reports, hours apart |
| 5 March | the new background thread is removed, so the order above can't happen any more |
| 5 to 8 March | GitHub searches its logs for affected sessions |
| 8 March | a changed Unicorn no longer shares `env` between requests. All sessions made before 12:03 UTC are ended [[19]](#r19) |

**The cause** was state between two requests that nobody had meant to keep, plus a thread that was new. The report counts five conditions that had to meet, and GitHub took these two away. [[18]](#r18) By its estimate it hit fewer than 0.001 % of the logged-in sessions. [[19]](#r19) The logs couldn't prove that there were no others, so everybody had to log in again. That was possible *because* the sessions were in a place where the company could end them all.

*In the garden: every waiter uses the same notepad and wipes it after each table. Somebody was still copying from it.*

<a id="rc-21"></a>
## `RC-21` Figma, October 2022
<!-- Real Cases |  | State in memory on purpose, and a journal against the last minute -->
**What people saw.** Figma is a drawing program in the browser, in which many people work on one file at the same time. What they saw was mostly nothing. The engineers saw a gap: if a server crashed, up to 60 seconds of everybody's work could be lost. [[20]](#r20)

**What happened inside.** For each open file, one server process holds the whole state in memory and decides the order of the changes. That's the grill, on purpose. Every 30 to 60 seconds it stored a complete copy of the file. That was also hard on deploys: all files were closed at the same time, each one had to be copied first, and the load on the database jumped.

![Two time lines of 60 seconds with a crash after 50. Above, only one big copy at the beginning, so 50 seconds of work are lost. Below, a small entry every half second, so only the last changes are lost](./figures/figma.svg)
*Figure 16: The copy is still there. The journal fills the time in between. Drawn after Figma's description, the moment of the crash is an example.*

**What was changed.** Figma added a journal. Every change gets a number and is written to a store outside, about every half second, and each copy notes the number up to which it goes. After a crash the server loads the copy, and then all changes with higher numbers. When the article appeared, 95 % of the changes were stored within about 600 ms, and there were more than 2.2 billion a day, 25,500 a second on average (**calc**). For a deploy the servers close the connections and wait until the journal has everything, for 99 % of them less than a second.

**Two owners** are named in the report as a danger of their own: two servers could write contradicting stories into one journal. So a server first writes its own random mark into a table, "this file is mine", and every write to the journal is accepted only if that mark is still there. The store refuses the old cook.

*In the garden: Ivo keeps all steaks in his head, and an assistant next to him writes down every turn.*

<a id="rc-22"></a>
## `RC-22` Slack, 2019 to 2021
<!-- Real Cases |  | Connections that can't be handed over, and old processes that wait for hours -->
**What people saw.** Nothing, and that was the plan. Slack, the chat for companies, has millions of people connected at peak times. Each one holds an open line, a WebSocket, so that messages arrive at once. In 2019 the company decided to replace the balancer in front of those lines. [[21]](#r21)

**What happened inside.** The balancer, HAProxy, looked stateless: it only passed things on. But every open connection is state, it lives in one process, and it can't be written on a board. Servers behind the balancer came and went all the time. In the way Slack used it for these lines, each change of the list meant a new configuration and new processes. The old processes had to stay for many hours, until their users had gone home.

![Four processes, one below the other. Each change of the server list starts a new one that takes the new connections. The older ones stay for hours, only because old connections are still open](./figures/slack.svg)
*Figure 17: Draining for hours, and the next change comes long before it's over. Drawn after Slack's description, the number of changes is an example.*

**The cause of the trouble** was that each old process still worked with the list of servers from the moment it was started. Slack didn't want many of them side by side, all with outdated lists. So it ended old processes from time to time, and limited how often there could be a new list. [[21]](#r21)

**What was changed.** The new balancer, Envoy, takes a new server list while it's running, without a restart. If its own program changes, a new process can take over without dropping connections. Slack built the new balancers next to the old ones and led the visitors there step by step through DNS, the address book of the internet: 10, 25, 50, 75, 100 %, region by region. Several times they went back, repaired a detail such as a time limit, and started again. After six months everything had moved, in Slack's words "with zero customer impact". [[21]](#r21)

**The lesson** isn't the product. It's to change the *list* without ending the *process* that holds the state.

*In the garden: when the menu changes, you give Ivo a new menu. You don't send him home.*

# Build your own
You'll build the garden in four steps. The first three are the same shop with another place for the cart, and only two functions change: `load` and `save`. The fourth is the grill, the hardest one. If you stop after three, you have a working shop. You need Python 3.9 or later and nothing else. Put all files into one folder, with the names `step1.py` to `step4.py`: the later ones use functions of the first. You only start them as shown. They start their waiters themselves, by calling the same file with the word `serve`.

<a id="by-23"></a>
## `BY-23` Four Places in Four Steps
<!-- Build Your Own | Python, four files | Head, coaster, board and grill, each one with a real restart -->
**Step 1: the head.** Each waiter is a program of its own that answers requests. The cart lives in a dictionary.

```python
# Step 1: the cart is in the waiter's head. Run: python3 step1.py
import http.client, json, secrets, subprocess, sys
from http.server import BaseHTTPRequestHandler, HTTPServer

class Head:                                     # a dictionary in the memory of this process
    def __init__(self): self.carts = {}
    def load(self, cookie): return self.carts.get(cookie, {})
    def save(self, cookie, cart):
        cookie = cookie or secrets.token_hex(16)
        self.carts[cookie] = cart
        return cookie

def serve(place):                               # one waiter: a program that answers requests
    class Waiter(BaseHTTPRequestHandler):
        def do_GET(self): self.answer(add=None)
        def do_POST(self): self.answer(add=self.path[1:])            # POST /glass: one more glass
        def answer(self, add):
            cookie = self.headers["Cookie"]
            try:
                cart = place.load(cookie) if cookie else {}
                if add:
                    cart[add] = cart.get(add, 0) + 1
                    cookie = place.save(cookie, cart)
                code = 200
            except ValueError as error:         # needed from step 2 on
                code, cart = 400, {"refused": str(error)}
            self.send_response(code)
            if cookie: self.send_header("Set-Cookie", cookie)
            self.end_headers()
            self.wfile.write(json.dumps(cart).encode())
        def log_message(self, *args): pass
    server = HTTPServer(("127.0.0.1", 0), Waiter)                    # port 0: any free one
    print(server.server_port, flush=True)
    server.serve_forever()

def hire(file, *args):                          # start a waiter, wait until it's ready
    process = subprocess.Popen([sys.executable, file, "serve", *args], stdout=subprocess.PIPE, text=True)
    process.port = int(process.stdout.readline())
    return process

def go_home(waiter):
    waiter.terminate(); waiter.wait(); waiter.stdout.close()

def ask(waiter, method, path, cookie=None):     # what Nadia's browser does
    line = http.client.HTTPConnection("127.0.0.1", waiter.port, timeout=5)
    line.request(method, path, headers={"Cookie": cookie} if cookie else {})
    answer = line.getresponse()
    cart = json.loads(answer.read()); line.close()
    return cart, answer.getheader("Set-Cookie")

def order(waiter, cookie=None):                 # three lemonade glasses and a soup bowl
    for item in ["glass", "glass", "glass", "bowl"]:
        cart, cookie = ask(waiter, "POST", "/" + item, cookie)
    return cart, cookie

if __name__ == "__main__":
    if sys.argv[1:] == ["serve"]: serve(Head())
    paulo, amina = hire(__file__), hire(__file__)
    cart, cookie = order(paulo)
    print("Paulo, after four clicks ", cart)
    print("Amina is asked           ", ask(amina, "GET", "/", cookie)[0])
    print("Paulo is asked           ", ask(paulo, "GET", "/", cookie)[0])
    go_home(paulo); paulo = hire(__file__)
    print("a new Paulo, same program", ask(paulo, "GET", "/", cookie)[0])
    go_home(paulo); go_home(amina)
```

```text
$ python3 step1.py
Paulo, after four clicks  {'glass': 3, 'bowl': 1}
Amina is asked            {}
Paulo is asked            {'glass': 3, 'bowl': 1}
a new Paulo, same program {}
```

The second line is Amina's empty head: with two instances the cart is there or not, depending on who's asked. The last line is the deploy. It's the same program, started again, and it answers politely that the cart is empty.

**Step 2: the coaster.** `save` now returns the whole cart as a signed cookie, and `load` checks the signature. The waiters are the old ones, only the class changes.

```python
# Step 2: the cart is on the coaster, in the browser, and it's signed. Run: python3 step2.py
import base64, hashlib, hmac, json, sys
from step1 import ask, go_home, hire, order, serve

def pack(data): return base64.urlsafe_b64encode(data).decode().rstrip("=")
def unpack(text): return base64.urlsafe_b64decode(text + "=" * (-len(text) % 4))

class Coaster:
    def __init__(self, secret): self.secret = secret.encode()
    def sign(self, text): return pack(hmac.new(self.secret, text.encode(), hashlib.sha256).digest())
    def save(self, cookie, cart):
        text = pack(b'{"alg":"HS256"}') + "." + pack(json.dumps({"cart": cart}).encode())
        return text + "." + self.sign(text)
    def load(self, cookie):
        text, _, signature = cookie.rpartition(".")
        if not hmac.compare_digest(self.sign(text).encode(), signature.encode()):
            raise ValueError("not our signature")
        return json.loads(unpack(text.split(".")[1]))["cart"]

if __name__ == "__main__":
    if sys.argv[1:2] == ["serve"]: serve(Coaster(sys.argv[2]))
    paulo, amina = hire(__file__, "garden-key"), hire(__file__, "garden-key")
    early = ask(paulo, "POST", "/glass")[1]                 # Nadia keeps a copy of her first coaster
    cart, cookie = order(paulo)
    print("the cookie     ", cookie)
    print("Amina is asked ", ask(amina, "GET", "/", cookie)[0])
    go_home(paulo); paulo = hire(__file__, "garden-key")
    print("a new Paulo    ", ask(paulo, "GET", "/", cookie)[0])
    head, body, signature = cookie.split(".")
    cheap = pack(unpack(body).replace(b'"glass": 3', b'"glass": 1'))
    print("two rubbed out ", ask(paulo, "GET", "/", f"{head}.{cheap}.{signature}")[0])
    print("the early copy ", ask(paulo, "GET", "/", early)[0])
    go_home(paulo); go_home(amina)
```

```text
$ python3 step2.py
the cookie      eyJhbGciOiJIUzI1NiJ9.eyJjYXJ0IjogeyJnbGFzcyI6IDMsICJib3dsIjogMX19.euyktuF2bna4urQOT30D6lHJSUoIRqQLxgVzrpqBeWU
Amina is asked  {'glass': 3, 'bowl': 1}
a new Paulo     {'glass': 3, 'bowl': 1}
two rubbed out  {'refused': 'not our signature'}
the early copy  {'glass': 1}
```

Amina can read what Paulo wrote, because both know the same key. A new Paulo can too. Nadia changes the 3 into a 1 and is refused. But the early copy, from the time when there was only one glass, is accepted: that's the **replay**, a genuine old message used again. `compare_digest` compares in the same time whether the first letter is wrong or the last one, so that nobody can find out a signature letter by letter, by measuring how long the "no" takes.

**Step 3: the board.** The cookie holds only a random ID. The cart is in a database file that all waiters open. SQLite stands in for the shared store here.

```python
# Step 3: the cart is on the board, in a database for all waiters. Run: python3 step3.py
import json, os, secrets, sqlite3, sys, tempfile
from step1 import ask, go_home, hire, order, serve

class Board:
    def __init__(self, file):
        self.db = sqlite3.connect(file, isolation_level=None)       # every statement is its own commit
        self.db.execute("create table if not exists carts (id text primary key, cart text)")
    def load(self, cookie):
        row = self.db.execute("select cart from carts where id = ?", [cookie]).fetchone()
        return json.loads(row[0]) if row else {}
    def save(self, cookie, cart):
        cookie = cookie or secrets.token_hex(16)                    # 16 random bytes, nobody can guess them
        self.db.execute("insert or replace into carts values (?, ?)", [cookie, json.dumps(cart)])
        return cookie

if __name__ == "__main__":
    if sys.argv[1:2] == ["serve"]: serve(Board(sys.argv[2]))
    with tempfile.TemporaryDirectory() as folder:
        file = os.path.join(folder, "board.db")
        paulo, amina = hire(__file__, file), hire(__file__, file)
        cart, cookie = order(paulo)
        print("the cookie is", len(cookie), "characters long, whatever is in the cart")
        print("Amina is asked", ask(amina, "GET", "/", cookie)[0])
        go_home(paulo); go_home(amina)
        paulo = hire(__file__, file)
        print("everybody new ", ask(paulo, "GET", "/", cookie)[0])
        go_home(paulo)
```

```text
$ python3 step3.py
the cookie is 32 characters long, whatever is in the cart
Amina is asked {'glass': 3, 'bowl': 1}
everybody new  {'glass': 3, 'bowl': 1}
```

*All* waiters were replaced, and the cart is still there. If you count the lines: head, coaster and board differ in about ten.

**Step 4: the grill.** Ivo owns 400,000 steaks in his memory, and guests change one every few milliseconds. Then Dora takes over, in two ways. With `stop`, Ivo puts down the tongs first and then tells her everything. With `overlap`, he tells her while he works.

Four things to know before you read the code. Every change gets a number, its place in the list `changes`. Dora first notes the number at which she starts, then fetches the big copy in 200 parts, and then asks again and again "what came after number n?". Ivo serves each request in a **thread**, a second pair of hands inside the same program, so he can answer Dora and the guests at once. And a **lock** makes sure that a change is either finished before he closes, or refused.

```python
# Step 4: the grill. One cook owns the state, in memory, and hands it over at work.
# Run: python3 step4.py stop   or   python3 step4.py overlap
import json, sys, threading, time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from step1 import ask, go_home, hire

STEAKS, PART = 400_000, 2_000

class Cook:
    def __init__(self):
        self.steaks, self.changes, self.open = [0] * STEAKS, [], True
        self.lock = threading.Lock()
    def turn(self, steak, value):               # one change, numbered by its place in the list
        with self.lock:
            if not self.open: return "moved"
            self.steaks[steak] = value
            self.changes.append([steak, value])
            return len(self.changes)
    def close(self):                            # from here on this cook changes nothing any more
        with self.lock: self.open = False
        return len(self.changes)

def take_over(cook, old, mode):                 # the new cook learns what the old one knows
    if mode == "stop": ask(old, "GET", "/close")
    seen, closed = ask(old, "GET", "/count")[0], mode == "stop"
    for start in range(0, STEAKS, PART):        # the big copy, in parts, while the old cook works on
        cook.steaks[start:start + PART] = ask(old, "GET", f"/part/{start}")[0]
    while True:                                 # what has changed since, again and again
        news = ask(old, "GET", f"/since/{seen}")[0]
        for steak, value in news: cook.steaks[steak] = value
        seen += len(news)
        if closed: break                        # this was the rest: nothing can follow
        if len(news) < 20: closed = ask(old, "GET", "/close") is not None

def serve(cook):
    class Grill(BaseHTTPRequestHandler):
        def do_GET(self):
            what, *numbers = self.path[1:].split("/")
            n = [int(x) for x in numbers]
            answer = (cook.turn(*n) if what == "turn" else cook.close() if what == "close" else
                      cook.steaks[n[0]:n[0] + PART] if what == "part" else
                      cook.changes[n[0]:] if what == "since" else len(cook.changes))
            self.send_response(200); self.end_headers()
            self.wfile.write(json.dumps(answer).encode())
        def log_message(self, *args): pass
    server = ThreadingHTTPServer(("127.0.0.1", 0), Grill)
    print(server.server_port, flush=True)
    server.serve_forever()

class At:                                       # an address, like the one a balancer keeps
    def __init__(self, port): self.port = port

if __name__ == "__main__":
    if sys.argv[1:2] == ["serve"]:
        cook = Cook()
        if len(sys.argv) > 2: take_over(cook, At(int(sys.argv[3])), sys.argv[2])
        serve(cook)
    ivo = hire(__file__)
    grill, yes, longest, done = At(ivo.port), {}, 0, False
    def guests():                               # a change every 2 ms or so, and a note of each "yes"
        global longest
        n, last = 0, time.perf_counter()
        while not done:
            n += 1
            while ask(grill, "GET", f"/turn/{n * 7919 % STEAKS}/{n}")[0] == "moved": time.sleep(0.001)
            now = time.perf_counter()
            longest, last = max(longest, now - last), now
            yes[n * 7919 % STEAKS] = n
            time.sleep(0.001)
    work = threading.Thread(target=guests); work.start()
    time.sleep(0.3)
    before, start = len(yes), time.perf_counter()
    dora = hire(__file__, sys.argv[1], str(ivo.port))
    grill.port = dora.port                      # the switch
    took = time.perf_counter() - start
    during = len(yes) - before
    time.sleep(0.3); done = True; work.join()
    now = [x for start in range(0, STEAKS, PART) for x in ask(dora, "GET", f"/part/{start}")[0]]
    lost = sum(now[steak] != n for steak, n in yes.items())
    print(f"{sys.argv[1]:7}  handover {took * 1000:4.0f} ms  changes meanwhile {during:4}  "
          f"longest wait of a guest {longest * 1000:4.0f} ms  lost {lost}")
    go_home(ivo); go_home(dora)
```

```text
$ python3 step4.py stop
stop     handover  216 ms  changes meanwhile   38  longest wait of a guest  145 ms  lost 0

$ python3 step4.py overlap
overlap  handover  194 ms  changes meanwhile  106  longest wait of a guest    5 ms  lost 0
```

Nothing is lost either way, but the longest wait of a guest is 145 ms in the first run and 5 ms in the second. Your numbers will differ, and a busy computer makes both longer, but the gap stays. The state here is about a megabyte. With 30 GB, the first number would be half a minute.

The heart is the end of `take_over`: first close, then fetch once more. Imagine it the other way round. Dora asks "anything new?", Ivo says "no", and before she can tell him to stop, he turns one more steak for a guest and says yes. Then he closes. Dora never hears of that steak. If he closes *first*, nothing can be added any more, and what she fetches after that is complete. An earlier version of this program had exactly that mistake, and lost 2 changes in its first run.

<a id="by-24"></a>
## `BY-24` Break It
<!-- Build Your Own |  | A changed key, and two cooks who both say yes -->
**1. Change the key.** A thousand visitors have a cookie, and the programmers replace the secret, because somebody has seen it.

```python
# Break it, 1: the secret key is changed. Run: python3 break1.py
from step2 import Coaster

class TwoKeys(Coaster):                         # signs with the first key, accepts all of them
    def __init__(self, *secrets): self.keys = [Coaster(s) for s in secrets]
    def save(self, cookie, cart): return self.keys[0].save(cookie, cart)
    def load(self, cookie):
        for key in self.keys:
            try: return key.load(cookie)
            except ValueError: pass
        raise ValueError("not our signature")

def refused(cookies, waiter):
    count = 0
    for cookie in cookies:
        try: waiter.load(cookie)
        except ValueError: count += 1
    return count

old, new = Coaster("garden-key"), Coaster("new-key")
before = [old.save(None, {"glass": n}) for n in range(1000)]
during = [new.save(None, {"glass": n}) for n in range(1000)]
print("old cookies at a waiter with only the new key  ", refused(before, new), "of 1000 refused")
print("new cookies at a waiter that isn't changed yet ", refused(during, old), "of 1000 refused")
first = TwoKeys("garden-key", "new-key")        # round 1: everybody learns the new key, signs with the old one
second = TwoKeys("new-key", "garden-key")       # round 2: everybody signs with the new one
mixed = [w.save(None, {"glass": n}) for n in range(500) for w in (first, second)]
print("two rounds, any cookie at any waiter           ", refused(mixed, first) + refused(mixed, second), "of 2000 refused")
```

```text
$ python3 break1.py
old cookies at a waiter with only the new key   1000 of 1000 refused
new cookies at a waiter that isn't changed yet  1000 of 1000 refused
two rounds, any cookie at any waiter            0 of 2000 refused
```

The first line is the morning on which everybody is logged out. The second is less known: a rolling deploy, one instance after the other, with a new key breaks cookies in *both* directions while it lasts. The third needs two rounds. First all instances learn to accept the new key, and still sign with the old one. When the last one knows both, they begin to sign with the new one. The old key is dropped after the longest-lived cookie has run out. If the key was really stolen, you can't wait that long. Then line one is the right choice, on purpose.

**2. Forget to tell Ivo.** Dora takes over, but `close` is left out.

```python
# Break it, 2: Dora takes over, and nobody tells Ivo. Run: python3 break2.py
from step4 import Cook

ivo, dora = Cook(), Cook()
for n in range(100): ivo.turn(n, "rare")
dora.steaks = list(ivo.steaks)                  # the handover, without ivo.close()
said_yes = 0
for n in range(100, 200): said_yes += ivo.turn(n, "medium") != "moved"   # guests who still know Ivo
for n in range(200, 300): said_yes += dora.turn(n, "well done") != "moved"
print("changes with a yes after the handover:", said_yes)
for name, cook in ("Ivo", ivo), ("Dora", dora):
    print(f"{name:5} knows", sum(s in ("medium", "well done") for s in cook.steaks), "of them")
```

```text
$ python3 break2.py
changes with a yes after the handover: 200
Ivo   knows 100 of them
Dora  knows 100 of them
```

200 guests got a yes, and no cook knows more than 100 of the changes. There's no error message here either. Whichever cook's list is kept, 100 promises are broken.

<a id="by-25"></a>
## `BY-25` Exercises
<!-- Build Your Own |  | Four tasks from easy to hard, with answers that run -->
**1. An end date (easy).** Make the coaster of step 2 worthless after 15 minutes. Which has to be checked first, the date or the signature?

<details><summary>Answer</summary>

```python
# Exercise 1: a coaster that's only good for a while. Run: python3 answer1.py
import json, time
from step2 import Coaster, pack, unpack

class Dated(Coaster):
    def __init__(self, secret, seconds, clock=time.time):
        super().__init__(secret); self.seconds, self.clock = seconds, clock
    def save(self, cookie, cart):
        text = pack(b'{"alg":"HS256"}') + "." + pack(json.dumps({"cart": cart, "exp": int(self.clock()) + self.seconds}).encode())
        return text + "." + self.sign(text)
    def load(self, cookie):
        cart = super().load(cookie)             # first the signature, then what it says
        if json.loads(unpack(cookie.split(".")[1]))["exp"] <= self.clock(): raise ValueError("too old")
        return cart

now = [1_000]
waiter = Dated("garden-key", 900, lambda: now[0])
cookie = waiter.save(None, {"glass": 1})
for now[0] in (1_899, 1_900):
    try: print(now[0] - 1_000, "s later:", waiter.load(cookie))
    except ValueError as error: print(now[0] - 1_000, "s later:", error)
```

```text
$ python3 answer1.py
899 s later: {'glass': 1}
900 s later: too old
```

First the signature. Before that, the date is just something that a stranger has written. 900 s are 15 minutes, and at exactly 900 it's over. The clock is passed in, so that the test doesn't have to wait.

</details>

**2. Two tabs (medium).** On the board of step 3, two requests of Nadia's read the same cart at the same moment. One adds a glass and the other a bowl. Show that one of them gets lost, and prevent it.

<details><summary>Answer</summary>

```python
# Exercise 2: two tabs, one cart. Run: python3 answer2.py
import json, sqlite3

db = sqlite3.connect(":memory:", isolation_level=None)
db.execute("create table carts (id text primary key, cart text, version integer)")

def load(): 
    cart, version = db.execute("select cart, version from carts where id = 'nadia'").fetchone()
    return json.loads(cart), version

def save(cart, version):                        # only if nobody was faster. Says if it worked
    return db.execute("update carts set cart = ?, version = version + 1 where id = 'nadia' and version = ?",
                      [json.dumps(cart), version]).rowcount == 1

def two_tabs(careful):
    db.execute("insert or replace into carts values ('nadia', '{}', 0)")
    tabs = [("glass", *load()), ("bowl", *load())]                  # both read before one of them writes
    for item, cart, version in tabs:
        cart[item] = 1
        if careful:
            while not save(cart, version):
                cart, version = load(); cart[item] = 1              # read again, put it in again
        else: db.execute("update carts set cart = ?", [json.dumps(cart)])
    return load()[0]

print("without a version", two_tabs(False))
print("with a version   ", two_tabs(True))
```

```text
$ python3 answer2.py
without a version {'bowl': 1}
with a version    {'glass': 1, 'bowl': 1}
```

Each cart has a version number, and every change adds 1 to it. The second writer says "write this, but only if the version is still 0", in one single statement. Its version is old, so nothing is changed, and it starts over with the cart as it is now.

</details>

**3. Five tries (medium).** `cart` has 24 instances, and each one counts wrong passwords in its memory: five, then it says no. An attacker's requests are spread evenly. How many tries do they get? And how many after the next deploy?

<details><summary>Answer</summary>

```python
# Exercise 3: "five wrong passwords, then wait", counted in 24 heads. Run: python3 answer3.py
def tries(waiters, shared):
    counters, allowed = [0] * waiters, 0
    for n in range(1000):                       # the attacker's tries, one waiter after the other
        mine = 0 if shared else n % waiters
        if counters[mine] < 5: counters[mine] += 1; allowed += 1
    return allowed

print("a counter in each of 24 heads:", tries(24, False), "tries before everybody says no")
print("one counter on the board:     ", tries(24, True))
```

```text
$ python3 answer3.py
a counter in each of 24 heads: 120 tries before everybody says no
one counter on the board:      5
```

24 × 5 = 120. And each deploy empties all counters, so with six deploys a day it's up to 7 × 120 = 840 between two midnights, instead of 5. The counter belongs on the board.

</details>

**4. Refuse the old cook (hard).** Write a book for changes that takes entries only from the newest owner, even if the old one has never heard that there's a new one.

<details><summary>Answer</summary>

```python
# Exercise 4: a book that only takes entries from the newest cook. Run: python3 answer4.py
class Book:
    def __init__(self): self.owner, self.entries = 0, []
    def take(self): self.owner += 1; return self.owner              # a higher number for each new cook
    def write(self, owner, entry):
        if owner != self.owner: return "refused"
        self.entries.append(entry); return "yes"

book = Book()
ivo = book.take()
print("Ivo, number", ivo, " turns steak 1:", book.write(ivo, "steak 1"))
dora = book.take()                              # Ivo doesn't hear of it
print("Dora, number", dora, "turns steak 2:", book.write(dora, "steak 2"))
print("Ivo, number", ivo, " turns steak 3:", book.write(ivo, "steak 3"))
```

```text
$ python3 answer4.py
Ivo, number 1  turns steak 1: yes
Dora, number 2 turns steak 2: yes
Ivo, number 1  turns steak 3: refused
```

Ivo still believes that he's the owner, and it doesn't matter. The book compares the number and refuses him. In a real store, comparing and writing have to be one step, like the `update ... where version = ?` of exercise 2.

</details>

The other programs lie next to this page: `deploy.py` (the slow motion), `carts.py` with `lost`, `sticky`, `recover`, `handover` or `sums` (all calculations), `coaster.py`, also with `parts` or `sign` (the token), `hidden.py` and `bench.py`.

# Reference
For looking something up: wrong beliefs, sums, words and sources.

<a id="rf-26"></a>
## `RF-26` What People Get Wrong
<!-- Reference | Look it up | Eight sentences that sound right -->
| You hear | But |
|---|---|
| "Our service is stateless, so there's no state." | It's somewhere else: in the cookie, the store, the database. Ask who looks after it there. |
| "Stateless means that the program uses no memory." | It uses as much as it likes during a request, and may keep copies. It mustn't be the only place. |
| "Sticky sessions solve it." | They solve finding the cart. At the next deploy it's gone all the same. |
| "We drain, so nothing gets lost." | Draining for 5 minutes saves requests. Of the open carts at least 96 % are still lost. |
| "A signed token is encrypted." | Everybody can read it. The signature only shows who wrote it. |
| "A token saves the database, so use it for everything." | It can't be called back, it can be old, and it travels with each request. |
| "A shared store makes everything slower." | By 0.25 ms per question. What it really costs is that everybody depends on it. |
| "Stateful is old-fashioned." | Games, shared documents and every database need it. It just takes more care: one owner, handover, recovery. |

<a id="rf-27"></a>
## `RF-27` Formulas & Glossary
<!-- Reference |  | The sums and words of this page -->
| Sum | Formula | Here |
|---|---|---|
| Open sessions | new per hour × hours that one lasts | 150,000 × 2 = 300,000 |
| Lost per deploy | open × (1 − e^(−time since the last deploy / life)) | 300,000 × 0.865 = 259,400 |
| Left after draining | e^(−time of draining / life) | e^(−1/2) = 61 % |
| Questions under way | requests per second × time of one | 9,000 × 0.00025 = 2.25 |
| Pause of a handover | state / speed × (changes / speed)^rounds | 30 s × 0.02² = 12 ms |
| Recovery with a copy | copy time + changes since it was made / (replay speed − speed of new ones) | 30 + 1,800 / 30 = 90 s |

| Word | Meaning | In the garden |
|---|---|---|
| **Checkpoint** | a complete copy of the state at one moment | a photo of the grill |
| **Draining** | no new visitors, what's under way may finish | "this table is closing" |
| **Externalize** | move state out of the program | from the head to the board |
| **Fencing token** | a number that rises with each new owner | the newest cook's apron number |
| **HMAC** | a signature made of a text and a secret key | Paulo's signature |
| **Journal** | a list of all changes, in order | the assistant's notes next to Ivo |
| **Replay** | using a genuine old message again. Also: applying a journal's changes once more | the copied coaster |
| **Replica** | a second copy on another machine that follows along | a second board, copied by an assistant |
| **Session** | what a server remembers of a visitor between two clicks | what Paulo knows of table 7 |
| **Split brain** | two owners, each of whom believes to be the only one | two cooks with tongs |
| **Standby** | a second instance that follows along | Dora, all evening |

<a id="rf-28"></a>
## `RF-28` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | RFC 9110, HTTP Semantics, June 2022, section 3.3 [link](https://www.rfc-editor.org/rfc/rfc9110.txt) | `read` |
| <a id="r2"></a>2 | "The Twelve-Factor App", VI. Processes [link](https://12factor.net/processes) | `read` |
| <a id="r3"></a>3 | Redis manual, "Key eviction", read in December 2026 [link](https://redis.io/docs/latest/develop/reference/eviction/) | `read` |
| <a id="r4"></a>4 | Redis manual, "Redis replication", read in December 2026 [link](https://redis.io/docs/latest/operate/oss_and_stack/management/replication/) | `read` |
| <a id="r5"></a>5 | Redis manual, "Redis persistence", read in December 2026 [link](https://redis.io/docs/latest/operate/oss_and_stack/management/persistence/) | `read` |
| <a id="r6"></a>6 | express-session 1.18.1, README [link](https://raw.githubusercontent.com/expressjs/session/v1.18.1/README.md) | `read` |
| <a id="r7"></a>7 | PHP manual, session configuration, `session.save_handler` [link](https://www.php.net/manual/en/session.configuration.php) | `read` |
| <a id="r8"></a>8 | Django 5.2 manual, "How to use sessions" [link](https://docs.djangoproject.com/en/5.2/topics/http/sessions/) | `read` |
| <a id="r9"></a>9 | RFC 6265, HTTP State Management Mechanism, April 2011, section 6.1 [link](https://www.rfc-editor.org/rfc/rfc6265.txt) | `read` |
| <a id="r10"></a>10 | Kubernetes manual, "StatefulSets", read in December 2026 [link](https://kubernetes.io/docs/concepts/workloads/controllers/statefulset/) | `read` |
| <a id="r11"></a>11 | Amazon Web Services, "Edit target group attributes for your Application Load Balancer", read in December 2026 [link](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/edit-target-group-attributes.html) | `read` |
| <a id="r12"></a>12 | RFC 7519, JSON Web Token, May 2015, sections 3.1 and 4.1.4 [link](https://www.rfc-editor.org/rfc/rfc7519.txt) | `read` |
| <a id="r13"></a>13 | RFC 8725, JSON Web Token Best Current Practices, February 2020, sections 2.1 and 3.1 [link](https://www.rfc-editor.org/rfc/rfc8725.txt) | `read` |
| <a id="r14"></a>14 | "Tally", Encyclopædia Britannica, 11th edition, 1911 [link](https://en.wikisource.org/wiki/1911_Encyclop%C3%A6dia_Britannica/Tally) | `read` |
| <a id="r15"></a>15 | Django 5.2 manual, settings, `SECRET_KEY_FALLBACKS` [link](https://docs.djangoproject.com/en/5.2/ref/settings/) | `read` |
| <a id="r16"></a>16 | Christopher Clark et al., "Live Migration of Virtual Machines", NSDI 2005 [link](https://www.usenix.org/legacy/event/nsdi05/tech/full_papers/clark/clark.pdf) | `read` |
| <a id="r17"></a>17 | Kubernetes manual, "Pod Lifecycle", read in December 2026 [link](https://kubernetes.io/docs/concepts/workloads/pods/pod-lifecycle/) | `read` |
| <a id="r18"></a>18 | Dirkjan Bussink, "How we found and fixed a rare race condition in our session handling", GitHub, 18 March 2021 [link](https://github.blog/engineering/infrastructure/how-we-found-and-fixed-a-rare-race-condition-in-our-session-handling/) | `read` |
| <a id="r19"></a>19 | GitHub, "GitHub security update: A bug related to handling of authenticated sessions", 8 March 2021 [link](https://github.blog/security/vulnerability-research/github-security-update-a-bug-related-to-handling-of-authenticated-sessions/) | `read` |
| <a id="r20"></a>20 | Darren Tsung, "Making multiplayer more reliable", Figma, 20 October 2022 [link](https://www.figma.com/blog/making-multiplayer-more-reliable/) | `read` |
| <a id="r21"></a>21 | Ariane van der Steldt, Radha Kumari, "Migrating Millions of Concurrent Websockets to Envoy", Slack, 15 March 2021 [link](https://slack.engineering/migrating-millions-of-concurrent-websockets-to-envoy/) | `read` |
| <a id="r22"></a>22 | Redis manual, "Redis benchmark", read in December 2026 [link](https://redis.io/docs/latest/operate/oss_and_stack/management/optimization/benchmarks/) | `read` |
| <a id="r23"></a>23 | HAProxy 3.0, "Management Guide", section 9.3, `set server ... state` [link](https://www.haproxy.org/download/3.0/doc/management.txt) | `read` |
| <a id="r24"></a>24 | NGINX manual, "Module ngx_http_upstream_module", `drain`, read in December 2026 [link](https://nginx.org/en/docs/http/ngx_http_upstream_module.html) | `read` |
