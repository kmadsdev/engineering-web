<!-- AD-08.59 | deep | M -->
# Consistent Hashing
`AD-08.59` [Distributed Systems](../../README.md) › Sharding › Sharding Strategies · about 59 minutes

Consistent hashing is a rule that tells everybody which of many servers has a thing, and that hardly changes when a server comes or goes. Caches, databases and load balancers live by it, because they gain and lose servers all the time. After this page you can place servers on a ring by hand, say what a new one costs, choose between the ring and its four rivals, and you've built a ring that you can break.

**Needs**: [Hash Partitioning](../hash-partitioning/README.md), [Cache-Aside](../../../system-design/caching-strategies/cache-aside/README.md), [Binary Search](../../../data-structures-algorithms/algorithm-paradigms/binary-search/README.md). **Leads to**: [Virtual Nodes](../../shard-operations/virtual-nodes/README.md), [Rendezvous Hashing](../rendezvous-hashing/README.md), [Distributed Caches (Redis, Memcached)](../../../system-design/cache-operations/distributed-caches/README.md), [Leaderless Replication (Dynamo-Style)](../../replication-topologies/leaderless-replication/README.md).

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
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Fifth Dairy</a></td><td>Why one more dairy gives nine of twelve farmers a bad week</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">First Dairy on the Road</a></td><td>A rule without a list, in which a new dairy touches only a few farms</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Fire, Luck & an Old Newspaper</a></td><td>Three things that still go wrong on the round road, and what helps</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">From Lake to Ring</a></td><td>Which part of a computer system is the road, the dairy and the card</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 15 minutes</td></tr>
    <!-- Hash Ring -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Hash Ring</h3>
    <h8>Who owns a key</h8></td>
    <td nowrap><code>HR-05</code></td><td><a href="#hr-05">Ring Lookup</a></td><td>Which server has farm:7, worked by hand</td></tr>
    <tr><td nowrap><code>HR-06</code></td><td><a href="#hr-06">Modulo vs Ring</a></td><td>What one more server costs with both rules, in moved keys and in load on the database</td></tr>
    <!-- Load Balance -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Load Balance</h3>
    <h8>Luck and its cure</h8></td>
    <td nowrap><code>LB-07</code></td><td><a href="#lb-07">Virtual Nodes</a></td><td>How many points a server needs, and who helps when one dies</td></tr>
    <!-- Alternatives -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Alternatives</h3>
    <h8>Five rules that keep keys in place</h8></td>
    <td nowrap><code>AL-08</code></td><td><a href="#al-08">Algorithm Comparison</a></td><td>Ring, jump, rendezvous, Maglev and fixed slots, and when to take which</td></tr>
    <tr><td nowrap><code>AL-09</code></td><td><a href="#al-09">nginx & HAProxy Settings</a></td><td>One word that switches the ring on, and what you get without it</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 21 minutes</td></tr>
    <!-- Ring Views -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Ring Views</h3>
    <h8>Two lists at once</h8></td>
    <td nowrap><code>RV-10</code></td><td><a href="#rv-10">Ring Change in Slow Motion</a></td><td>What web-1 and web-2 do to one price while their lists differ</td></tr>
    <tr><td nowrap><code>RV-11</code></td><td><a href="#rv-11">Announced Ring Change</a></td><td>The order of steps that leaves no old card behind</td></tr>
    <!-- Ring Internals -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Ring Internals</h3>
    <h8>Bytes, nanoseconds and chance</h8></td>
    <td nowrap><code>RI-12</code></td><td><a href="#ri-12">ketama Points in Memory</a></td><td>How a server's name becomes 160 numbers, and what a lookup in them costs</td></tr>
    <tr><td nowrap><code>RI-13</code></td><td><a href="#ri-13">Jump Hash</a></td><td>How a loop of a few lines finds the server without any list</td></tr>
    <tr><td nowrap><code>RI-14</code></td><td><a href="#ri-14">Arc Length & Preference List</a></td><td>How unfair chance is, by formula, and how a key finds three servers in three zones</td></tr>
    <tr><td nowrap><code>RI-15</code></td><td><a href="#ri-15">Bounded Loads</a></td><td>What to do when a server is full although the ring is fair</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>Four companies and their rings</h8></td>
    <td nowrap><code>RC-16</code></td><td><a href="#rc-16">MIT's Paper, 1997 & Last.fm, 2007</a></td><td>Where the idea comes from, and how one team stopped emptying its cache</td></tr>
    <tr><td nowrap><code>RC-17</code></td><td><a href="#rc-17">Discord's Ring Process, 2017</a></td><td>How a correct ring became the bottleneck of a chat service</td></tr>
    <tr><td nowrap><code>RC-18</code></td><td><a href="#rc-18">Vimeo's Popular Videos, 2016</a></td><td>Why a fair ring overloaded servers, and what a limit of the load saved</td></tr>
    <tr><td nowrap><code>RC-19</code></td><td><a href="#rc-19">Cassandra's 256 Tokens, 2018</a></td><td>Why more points made a database less available</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 10 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>Six steps and a broken one</h8></td>
    <td nowrap><code>BY-20</code></td><td><a href="#by-20">Division & Ring</a></td><td>Steps 1 and 2: count who moves, then put everybody on a circle</td></tr>
    <tr><td nowrap><code>BY-21</code></td><td><a href="#by-21">Collecting Points & Fire</a></td><td>Steps 3 and 4: many points per server, then one server burns down</td></tr>
    <tr><td nowrap><code>BY-22</code></td><td><a href="#by-22">Copies & Limits</a></td><td>Steps 5 and 6: three servers in three zones, and a server that says it's full</td></tr>
    <tr><td nowrap><code>BY-23</code></td><td><a href="#by-23">Break It: Two Lists</a></td><td>Make Nora read an old price twice, then repair it</td></tr>
    <tr><td nowrap><code>BY-24</code></td><td><a href="#by-24">Exercises</a></td><td>Four questions from easy to hard, with programs that check the answers</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 3 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Look it up</h8></td>
    <td nowrap><code>RF-25</code></td><td><a href="#rf-25">What People Get Wrong</a></td><td>Sentences that sound right, and what's true instead</td></tr>
    <tr><td nowrap><code>RF-26</code></td><td><a href="#rf-26">Formulas</a></td><td>The sums of this page, each with its worked value</td></tr>
    <tr><td nowrap><code>RF-27</code></td><td><a href="#rf-27">Glossary</a></td><td>Each term with its picture from the lake</td></tr>
    <tr><td nowrap><code>RF-28</code></td><td><a href="#rf-28">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A round lake with farms and dairies. No computer needed.

<a id="id-01"></a>
## `ID-01` Fifth Dairy
<!-- The Idea | A scene | Why one more dairy gives nine of twelve farmers a bad week -->
Twelve farms lie around a lake, and each has milk to deliver every morning. Four dairies buy it: Agnes, Birch, Cobalt and Dahlia. Nora has farm number 7. Which dairy is hers?

![Metal and green plastic milk cans stand at the edge of a gravel road, half covered by a dark red cloth. Behind them a meadow with dandelions](./figures/milk-cans.jpg)
*Figure 1: Milk cans wait at the roadside. Somebody has to know where they go. Photo: Stabulniece, [CC0](https://creativecommons.org/publicdomain/zero/1.0/), [source](https://commons.wikimedia.org/wiki/File:Milk_churn_stand_with_churns_in_Kalna_Gud%C4%BCevski.jpg). Scaled down.*

The farmers have a rule that needs no list: **divide the number of your farm by the number of dairies, and look at the rest.** Rest 0 is Agnes, 1 is Birch, 2 is Cobalt, 3 is Dahlia. Seven divided by four leaves 3, so Nora drives to Dahlia. Every dairy gets three farms, which is perfectly fair.

There's one more thing to know. Each dairy keeps a small **card** for each of its farms, with the price that was agreed. The card is a copy. The original is in a thick **book** in the office in town. If a dairy has no card for somebody, the office has to look up the farm and write one. The clerk there manages four cards a day, and on most days that's more than enough.

Then a fifth dairy opens. It's called Ember, and rest 4 is hers.

![Four pictures. On Sunday Nora reads that there are five dairies, and that her rest is now 2, Cobalt. On Monday Cobalt has no card for farm 7. In the office nine farms wait for a card, and the clerk writes four a day. On Wednesday her card is there](./figures/old-rule.svg)
*Figure 2: Nora has done nothing wrong, and neither has the clerk. The rule has sent nearly everybody somewhere else at the same time.*

Seven divided by five leaves 2, so Nora has to go to Cobalt from now on. There nobody has a card for her, and without a card the dairy can't take her milk. It stays in the cans and turns sour. The same happens to eight others: only farms 1, 2 and 3 keep their dairy. Nine farms stand in the office on Monday morning. Four cards on Monday, four on Tuesday, one on Wednesday: Nora is the last.

The strange thing is that nearly all of this was unnecessary. To give Ember a fair part, two or three farms would have had to change.

<a id="id-02"></a>
## `ID-02` First Dairy on the Road
<!-- The Idea |  | A rule without a list, in which a new dairy touches only a few farms -->
Around the lake runs a one-way road. So the farmers take a new rule: **drive in the direction of the arrows, and deliver your milk to the first dairy that you pass.**

![The round lake twice. Left with four dairies: farms 3 and 6 deliver to Agnes, 1 and 9 to Birch, 5, 7, 10, 8, 12 and 11 to Cobalt, 2 and 4 to Dahlia. Right, Ember has opened between Birch and Cobalt, and only farms 5, 7 and 10 have changed](./figures/lake.svg)
*Figure 3: Each color is the stretch of road that belongs to one dairy. Ember takes the front part of Cobalt's stretch, and nobody else notices.*

This rule needs no list either. A farmer only has to know where the dairies are. And when Ember opens between Birch and Cobalt, look at who changes: farms 5, 7 and 10. They pass Ember first now. For the nine others the road looks as it did yesterday. Three new cards fit into the clerk's Monday.

If a dairy closes, the same happens backwards. Its farmers simply drive on to the next one, and the farmers of all others don't care.

<a id="id-03"></a>
## `ID-03` Fire, Luck & an Old Newspaper
<!-- The Idea |  | Three things that still go wrong on the round road, and what helps -->
The new rule isn't perfect. Three things can go wrong.

**Luck decides who gets much milk.** Look at the left lake again. Cobalt had six farms and the others two each, only because of the places where the dairies happen to stand.

**The neighbor gets everything.** One night Cobalt burns down. Farms 8, 12 and 11 drive on, and the next dairy is Dahlia. So Dahlia gets three farms on top of its two, and Agnes, Birch and Ember get none.

There's one cure for both. Each dairy opens several small **collecting points** around the lake, and whoever stops at one of them has delivered to that dairy. Now each dairy has several short stretches instead of a long one. Long and short ones even out, if there are enough of them. And after a fire each short stretch goes to its own neighbor, so the work is spread.

![Cobalt has burnt down. Left, each dairy has one place, and farms 8, 12 and 11 all go to Dahlia, which has five farms now. Right, each dairy has three places, marked with its first letter. Cobalt's three are crossed out in red. Farm 1 goes to Birch and farm 11 to Dahlia](./figures/fire.svg)
*Figure 4: The lake after the fire. Farms with a thick ring were Cobalt's. With one place each they all end at one neighbor, with three places each they go to two different dairies.*

With three places Cobalt had other farms than with one, farms 1 and 11. Red crosses mark where its places were.

Three points each are too few to be fair, and the right lake shows it: Dahlia has long stretches at the top left. Real dairies of this kind have a hundred points or more.

**Not everybody has read the newspaper.** Nora's brother Emil drives the milk on some days. He was away when Ember opened.

![Three pictures. On Monday Nora delivers to the new dairy Ember, which gets a card with 46 cents. On Tuesday Emil still drives to Cobalt and agrees on 49 cents. On Wednesday Ember pays Nora 46, although Emil has agreed on 49](./figures/two-cards.svg)
*Figure 5: For two days farm 7 has two dairies and two cards. Only one of them was changed.*

The rule was right on both days. But Nora and Emil used it with two different lists of dairies. So the newspaper has to come *before* the opening: "Ember opens soon. From today, report a new price to both dairies."

![Three pictures. On Sunday Emil reads that new prices go to both dairies. On Tuesday he reports 49 cents to Cobalt and to Ember. On Wednesday Ember pays Nora 49](./figures/both-cards.svg)
*Figure 6: The cure is a time in which both dairies count. Then nobody has to know who has read what.*

How long do they go on with it? Until everybody drives to the right dairy, and after that until every card that was written up to then is gone. So each card gets a last day, after which it's thrown away. Otherwise an old card would lie at Cobalt for years, and it would count again on the day when Ember closes.

<a id="id-04"></a>
## `ID-04` From Lake to Ring
<!-- The Idea |  | Which part of a computer system is the road, the dairy and the card -->
Big websites have the same problem. They keep copies of what people often ask for in several fast computers, the **cache servers**. For every request, a program must know which of them has the copy, and it can't ask all of them.

So it does what Nora does. It turns the name of the thing, "farm 7", into a place on a circle. The computers have places on the same circle. The first computer after the thing is the one to ask. Only if it has no copy does somebody have to go to the slow **database**, the thick book in town. The computers that do the asking are called **web servers**. In the picture there are two, web-1 and web-2, and they play Nora and Emil.

![Web servers web-1 and web-2, which are Nora and Emil, both ask cache server ember for farm 7. Four more cache servers stand beside it. Only if ember has no copy, they ask the database](./figures/system.svg)
*Figure 7: Both web servers find ember on their own, because they compute the same place. Nobody keeps a list of a million farms.*

| Word | At the lake | In plain words |
|---|---|---|
| **Key** | farm 7 | the name of the thing that's looked for |
| **Server** | a dairy | a computer that keeps things for others |
| **Web server** | Nora, Emil | the computer that needs the thing and asks for it |
| **Cache** | the cards at the dairies | copies that are quick to reach |
| **Database** | the book in town | the original, slower to reach |
| **Hash** | the place on the shore | a number computed from a name, always the same for the same name |
| **Ring** | the round road | all these numbers, with the end joined to the beginning |
| **Virtual node** | a collecting point | one of many places that a server has on the ring |

**Where the picture stops being true.** Neighbors at a lake know each other, and their cows eat the same grass. Neighbors on the ring have nothing in common: farm 7 and farm 8 can land on opposite sides, because the computer mixes the places like dice. And no milk drives in a circle. The computer looks at its list once and goes straight to the right server.

**Where you've met it.** When you watch a video, a computer near you probably had a copy of it, and a rule like this one may have picked that computer. Discord used it to find the server where your group lives. Vimeo used it for videos, and Last.fm for its music site.

**In one breath**: put the servers and the things on the same circle, and give each thing to the next server. When a server comes or goes, only the things right before it move, and everything else stays where it is. Give each server many places on the circle, so that luck evens out and no single neighbor has to carry the load of a dead one.

How does a program find the first dairy among hundreds of points, and what does it cost if it gets it wrong?

# Level 2: How it works
The lake becomes a country. A million farms look up their price in an app, 20,000 times a second, and the cards lie in five cache servers.

These words come up from here on:

- A **web server** is a program that answers the app. It's the **client** of the cache: it asks. A **load balancer** is a program in front of several servers that decides which one gets a request. It can be the client that uses a ring too. `web-1` is Nora, `web-2` is Emil.
- A **cache server** keeps cards in its memory. Memcached and Redis are programs of this kind.
- A **hit** is a question that the cache can answer. A **miss** is one that it can't, so the web server asks the database and puts a card into the cache. This way of working is called [cache-aside](../../../system-design/caching-strategies/cache-aside/README.md).
- An **open request** is one that has been sent and has no answer yet. The more of them a server has, the busier it is.
- A **[hash function](../../../data-structures-algorithms/hash-based-structures/hash-functions/README.md)** makes a number from a text. A widely used one is called SHA-256, and it's part of every programming language. It makes 256 bits, and a **bit** is a 0 or a 1. This page keeps the first 64 of them, a number from 0 to 2^64 − 1.
- **Hexadecimal** is a way to write such numbers with 16 digits, 0 to 9 and a to f. 64 bits are 16 of these digits.
- **Modulo**, written `%`, is the rest of a division: `7 % 4` is 3. It's the farmers' old rule.
- `ms` is a thousandth of a second, `µs` a millionth, `ns` a billionth.

This is the way of one question, "what's the price of farm 7?":

1. `web-1` builds the key `farm:7` and computes its hash. That's the place on the ring.
2. It looks into its own sorted list of points and finds the first one at or after that place. The point belongs to `ember`.
3. It asks `ember`. Usually the card is there, and the answer comes after 0.25 ms.
4. On a miss it asks the database, which takes 2.25 ms, and puts a card at `ember`.

No server knows the ring. It exists only as a list in each web server, and the cache servers don't even know that there are others.

## Reference ring
| Parameter | Value | Origin |
|---|---|---|
| Cards | 1,000,000 farms, one card each, key `farm:1` to `farm:1000000` | set |
| Cache servers | agnes, birch, cobalt, dahlia, and later ember | set |
| Questions | 20,000/s, so 4,000/s for each of five servers | set, calc |
| Hits on a normal day | 99 of 100, so 200 misses/s | set, calc |
| Database | can do 6,000 loads/s | set |
| There and back | 0.25 ms to a cache server, 2.25 ms to the database | set |
| Points per server | 160, as in ketama, the best known program for rings. The lake has 1 | set, [[1]](#r1) |
| The example | `farm:7`, 46 cents per liter, later 49 and then 52 | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude. The names of the five servers were chosen so that the lake is easy to draw. All places on it are real hash values.

<a id="hr-05"></a>
## `HR-05` Ring Lookup
<!-- Hash Ring | Who owns a key | Which server has farm:7, worked by hand -->
A farmer looks along the road for the next dairy. A program looks into a sorted list for the next number.

You can compute the place of `farm:7` yourself. `shasum` is on every Mac, on Linux it's called `sha256sum`:

```text
$ printf 'farm:7' | shasum -a 256 | cut -c1-16
6dc6c09634216b81
```

The same function gives each server its place. Sorted, the five places are the whole ring:

![Five boxes in rising order: agnes 3774..., birch 548a..., ember 7cad..., cobalt a2bd..., dahlia ea9f.... The value 6dc6... of farm:7 lies between birch and ember, so ember is the owner](./figures/search.svg)
*Figure 8: The place of `farm:7` is greater than birch's and not greater than ember's. So ember is the first dairy on its road.*

- **By hand**: compare the first two digits. `6d` is more than `54` and less than `7c`. That's ember.
- **Around the end**: a key at `f0...` lies behind dahlia, the last point. Then the first one in the list is next, agnes. This one line of code makes a ring out of a list.
- **On a clock**: `6dc6...` divided by 2^64 is 0.429 of the circle, or 5.15 on a clock with 12 hours. That's where farm 7 stands in Figure 3.
- **With many points** the list is longer, but nothing else changes. A [binary search](../../../data-structures-algorithms/algorithm-paradigms/binary-search/README.md) halves the list at each step, so 800 points need 10 steps.

Any good hash function does, but all clients must use the same one, the same names and the same number of points. Otherwise they compute two different rings and don't notice.

<a id="hr-06"></a>
## `HR-06` Modulo vs Ring
<!-- Hash Ring |  | What one more server costs with both rules, in moved keys and in load on the database -->
Nine of twelve farms had to move under the old rule, and three under the new one. How does that go on with a million farms and more servers?

**Old rule, 4 to 5 servers.** The rests by 4 and by 5 start again together after 20 numbers, because 20 is the first number that both divide. Among those 20, only 0, 1, 2 and 3 have the same rest twice. So 4 of 20 stay and **80 %** move. In general 1 of N + 1 stays, so it gets *worse* the more servers there are.

**Ring, 4 to 5 servers.** The new server should have a fifth of all keys afterwards. It takes exactly the keys that it needs and no others move, so that's **20 %**, 1 of N + 1. It gets *better* the more servers there are. From 6 to 7 servers it's 14.3 % against 85.7 %.

![Two curves over the number of servers before one more joins. The old rule moves 67 % of the keys at 2 servers, 80 % at 4 and 98 % at 49. The ring moves 33 %, 20 % and 2 %](./figures/moved.svg)
*Figure 9: What one moves, the other keeps. Lines are the formulas N/(N + 1) and 1/(N + 1). Circles come from `shares.py`: all rests counted, and the mean of 200 random rings.*

20 % is an average. With one point per server it's a matter of luck: ember's stretch in the scene is only 15.8 % of the circle.

**What does a moved key cost?** Its next question is a miss, because the new server has no card. A moment after the change the database sees:

- Old rule: 80 % of the cards are at the wrong place. 20,000 × (0.80 + 0.20 × 0.01) = **16,040/s**, but the database can only do 6,000/s.
- Ring: 20,000 × (0.20 + 0.80 × 0.01) = **4,160/s**. That fits.

![Questions that reach the database after the change. The old rule starts at 16,040 per second and stays above the limit of 6,000 for 85 seconds. The ring starts at 4,160 and never reaches the limit](./figures/refill.svg)
*Figure 10: Every load brings one card back, so both curves fall. The old rule spends its first 85 s above what the database can do. Computed by `refill.py`.*

By hand: if a part c of the cards is missing, 20,000 × (c + (1 − c) × 0.01) questions reach the database. That's 6,000 when c = (0.30 − 0.01) / 0.99 = 29.3 %. Until then 80 − 29.3 = 50.7 %, so 507,000 cards, have to come back at 6,000/s. That's 85 s. During this time about a quarter of all questions are refused, 427,078 in all. This calc asks every card equally often. Real popular cards come back sooner and rare ones later, and refused users who try again make it worse. If refusals don't end the rush, it becomes a [cache stampede](../../../system-design/cache-operations/cache-stampede/README.md): a flood of misses that keeps itself going.

The ring has a limit too. Switch on two servers at once, from four to six, and a third of the cards is missing: 20,000 × (0.333 + 0.667 × 0.01) = 6,800/s, too much. So add one, wait until the misses are close to normal again, about four minutes here (233/s against 200/s), then add the next.

<a id="lb-07"></a>
## `LB-07` Virtual Nodes
<!-- Load Balance | Luck and its cure | How many points a server needs, and who helps when one dies -->
Dairies open collecting points around the lake. Servers do the same: `ember` gets places for `ember`, `ember+02`, `ember+03` and so on, up to 160. They're called **virtual nodes**. All of them point to the same machine.

![The load of the fullest server over the number of points per server. With one point the average ring gives it 2.3 times its fair share, an unlucky one 3.6 times. With 160 points it's 1.10 and 1.17 times](./figures/points.svg)
*Figure 11: With one point each, the fullest of five servers has to be 2.3 times as strong as the average. With 160 points it's 1.10 times. 400 random rings per value, computed by `shares.py`.*

They repair two things at once:

- **Fair shares.** The sum of many random stretches varies less than one. In this page's ring with 160 points the fullest server has 1.12 times the average.
- **Spread inheritance.** When cobalt dies with one point each, dahlia takes all of its farms. Its share grows from 28.1 % to 42.8 %. With 160 points, all four others take a part:

```text
$ python3 step4.py
...
160 points each: cobalt had 18,394 of 100,000
  agnes   takes  6,605
  birch   takes  3,737
  dahlia  takes  4,414
  ember   takes  3,638
  farms of other dairies that move: 0
```

The last line is the promise of the ring: not one farm of the other dairies moves.

- **Weights.** A machine with twice the memory gets twice the points, and so about twice the keys.

The price is a longer list, 800 entries instead of 5, and a rule that everybody has to know: how the names of the points are formed. In a database that also keeps copies, many points have another price: more pairs of servers share data, so two failures at once hit something more often. [Cassandra's 256 Tokens](#rc-19) tells that story, and token is only another word for point. Everything about their number and placement is in [Virtual Nodes](../../shard-operations/virtual-nodes/README.md).

<a id="al-08"></a>
## `AL-08` Algorithm Comparison
<!-- Alternatives | Five rules that keep keys in place | Ring, jump, rendezvous, Maglev and fixed slots, and when to take which -->
The ring isn't the only rule that keeps most keys in place. Four others are in use:

- **Jump hash**: servers have numbers instead of names. A short loop computes for each key which number is hers. There's no list at all.
- **Rendezvous**: for each server, hash the key together with the server's name. That gives one number per server, the score. The highest score wins.
- **Maglev**: a table with 65,537 lines says which server is responsible. The hash of the key picks the line. All clients compute the same table from the names of the servers. It's named after a load balancer of Google.
- **Fixed slots**: the same with fewer lines, for example 16,384. But nobody computes who's in a line. Somebody *decides* it and hands out the table.

Here all of them get the same 100,000 farms and five servers. Then a sixth server joins, or the second one leaves:

```text
$ python3 compare.py
             fullest   6th joins   birch leaves   (least possible: 16.7 % and what birch had, about 20 %)
modulo           1.01x        83.4%          80.2%
ring, 160        1.12x        16.9%          19.2%
jump             1.01x        16.6%          75.0%
rendezvous       1.01x        16.8%          20.2%
maglev           1.01x        16.8%          20.0%
fixed slots      1.01x        16.6%          20.0%
jump, ember gets birch's number: 35.0% move
```

Read it by columns. Everybody but modulo is close to the smallest possible movement when a server joins. The ring is the least even one. And jump hash fails when a server in the middle leaves: its servers have numbers and no names, so everybody behind the gap gets a new number. If the last server takes the lost one's number, it's 35 %, still more than needed.

| Rule | How it finds the server | Memory with 5 servers | What can leave | Take it when |
|---|---|---|---|---|
| **Ring** | next point in a sorted list | 800 points, 6.4 KB | any server | clients decide alone, servers have names and different sizes |
| **Jump hash** | a short loop, see [Jump Hash](#ri-13) | none | only the last one | numbered shards of a database that's only extended |
| **Rendezvous** | hash key and server together, highest score wins | the 5 names | any server | few servers: every question costs one hash per server |
| **Maglev** | one look into a table of 65,537 entries [[2]](#r2) | 131 KB with 2 bytes each | any server, with a few extra moves | load balancers that need the fastest lookup |
| **Fixed slots** | hash by 16,384, then a table says who has the slot | 33 KB with 2 bytes each | any server | somebody can keep the table: databases, Redis Cluster |

The row of Maglev has a condition. Envoy is a load balancer that offers both, and its documentation says that with Maglev roughly twice as many keys move as with a ring when a server is removed, and that its table is built about 10 times and read about 5 times faster than a ring of 256,000 entries [[2]](#r2). With five servers the table above hardly shows the extra moves.

```mermaid
flowchart TB
    A["Does somebody keep a table<br/>that all clients can read?"] -->|yes| S["Fixed slots"]
    A -->|no| B["Do servers only come<br/>and go at the end?"]
    B -->|yes| J["Jump hash"]
    B -->|no| C["Fewer than about<br/>20 servers?"]
    C -->|yes| R["Rendezvous"]
    C -->|no| D["Ring with 100 to 200 points"]
```
*Figure 12: The first question is about people and not about speed. A table can be changed on purpose, one slot at a time. A formula can't.*

The 20 is a rule of thumb (**typ**), not a limit. Rendezvous has its own page: [Rendezvous Hashing](../rendezvous-hashing/README.md). Fixed slots are explained in [Hash Partitioning](../hash-partitioning/README.md) and shown at work in [Distributed Caches](../../../system-design/cache-operations/distributed-caches/README.md).

<a id="al-09"></a>
## `AL-09` nginx & HAProxy Settings
<!-- Alternatives |  | One word that switches the ring on, and what you get without it -->
Most people never write a ring. They switch one on, and the most common mistake is to believe that it's on already.

```text
# nginx: requests for the same address ($request_uri, the part behind the name of the site)
# go to the same cache server
upstream cache {
    hash $request_uri consistent;
    server 10.0.1.5:8080;
    server 10.0.1.6:8080;
}

# HAProxy
backend cache
    mode http
    balance uri whole
    hash-type consistent
    hash-balance-factor 125
    server agnes 10.0.1.5:8080 id 1 check
    server birch 10.0.1.6:8080 id 2 check
```

Both are pieces of a larger file. nginx's belongs into its `http` block, and a `proxy_pass http://cache;` uses it. HAProxy's needs a `frontend` that sends requests to it.

- **nginx**: without the word `consistent`, `hash` follows the old rule, and its documentation warns that a new server may give most keys another place. With the word it's a ring in the style of ketama, and places keys like the Perl library Cache::Memcached::Fast with 160 points [[3]](#r3). It isn't the same ring as libketama's in [Level 3](#ri-12): nginx uses CRC32, libketama uses MD5 [[16]](#r16). Those are two other hash functions, so the places differ.
- **Two lists by default**: one failed attempt takes a server out of the ring for 10 s (`max_fails=1`, `fail_timeout=10s`), and each nginx decides that alone [[3]](#r3). For these 10 s one nginx has another ring than its neighbor. Without a `zone` line in the `upstream` block, even the worker processes inside one nginx count their failures separately.
- **HAProxy's `mode http`**: `balance uri` works only in an HTTP backend, and without this line a backend is in TCP mode. `whole` includes the part after the question mark, as `$request_uri` does in nginx [[4]](#r4).
- **HAProxy's rule**: the default of `hash-type` is `map-based`: a table of all living servers, and the hash picks a line. That's very even, but most keys change when a server comes or goes. `consistent` is the ring [[4]](#r4).
- **`hash-balance-factor`** is off by default. 125 means that no server gets more than 1.25 times the average number of open requests, see [Bounded Loads](#ri-15) [[4]](#r4).
- **`id`**: if several load balancers should choose the same servers, HAProxy's documentation asks for the same IDs in all of them [[4]](#r4). An ID that comes from the order in the file is a trap: insert a line, and the places change.

**What it costs to run**: a list of a few KB in each client, about 50 ns per lookup, one way to give all clients the same list, and a rule for changing it. The last two are the hard part. What happens if two clients have different lists for three seconds?

# Level 3: Under the hood
Nora and Emil with two lists, second by second. Then the bytes of a ring, the reason for bad luck, copies in several places, and four companies for which the ring mattered.

| Parameter | Value | Origin |
|---|---|---|
| Computer of the measurements | Apple M1 Max, macOS, C with `cc -O2`, Python 3.9 | |
| Versions | Apache Cassandra 5.0.9, HAProxy 3.3, Envoy 1.40.2, nginx documentation of December 2026 | |
| Zones for copies | north: agnes, ember. South: birch, cobalt. West: dahlia | set |
| The hottest key, for overload | `farm:7` gets 10 % of all questions, 2,000/s | set |

<a id="rv-10"></a>
## `RV-10` Ring Change in Slow Motion
<!-- Ring Views | Two lists at once | What web-1 and web-2 do to one price while their lists differ -->
Nora has read the newspaper, Emil hasn't. The same three days in a program, plus a sequel: a day at the lake is a second here. The ring has one point per server, as at the lake.

![Slow motion in ten steps. web-1 has the new list and creates a card with 46 at ember. web-2 with the old list changes the price to 49 and creates a card at cobalt. web-1 reads 46. Later the price becomes 52 and only ember's card is thrown away. When ember is switched off, web-1 finds the old card with 49 at cobalt](./figures/two-lists.svg)
*Figure 13: Two lists make two cards, and a write reaches only one of them. The second mistake comes later, when ember leaves. Times from the simulation `build/two_lists.py`, with the set latencies.*

| ms | What happens | Card at cobalt | Card at ember | Book |
|---:|---|---|---|---:|
| 0 | web-1 gets the list with ember, web-2 doesn't | 46 | none | 46 |
| 102.75 | web-1 missed at ember, and has put a card there | 46 | 46 | 46 |
| 1,102.50 | web-2 has written 49 and thrown away the card at cobalt | none | 46 | 49 |
| 1,202.75 | web-2 has asked again and put a card at cobalt | 49 | 46 | 49 |
| 2,100.25 | **web-1 reads 46**, a hit | 49 | 46 | 49 |
| 3,000 | web-2 gets the new list | 49 | 46 | 49 |
| 4,102.50 | web-2 has written 52 and thrown away the card at ember | 49 | none | 52 |
| 5,000 | ember is switched off, both use the old list | 49 | gone | 52 |
| 5,100.25 | **web-1 reads 49**, a hit | 49 | gone | 52 |

- **The first mistake** needs two lists at the same time. It lasts until somebody writes the price again or the card expires, not just until the lists agree: at 3,100 ms web-2 reads 46 as well.
- **The second mistake** needs no disagreement at all. A card that nobody asks for isn't deleted. It waits at cobalt until cobalt becomes the owner again. This hits teams that add a server, get nervous and take it away again.
- **Nothing reports an error.** Both reads are hits, and the hit rate looks fine.

In a cache the damage is an old price for a while. In a database, two lists mean that a write goes to a server that isn't the owner, and is missing later. That's why stores such as Dynamo pass the list on from server to server all the time and compare the copies of a key, see [Leaderless Replication](../../replication-topologies/leaderless-replication/README.md).

<a id="rv-11"></a>
## `RV-11` Announced Ring Change
<!-- Ring Views |  | The order of steps that leaves no old card behind -->
The newspaper has to come before the opening. For programs that means: the list has two versions for a while, and whoever writes takes care of both.

1. **Announce.** All clients get the new list as "coming". Reads still go to the old owner. A write throws the card away at the old *and* at the new owner.
2. **Wait** until every client has said that it has the announcement. One that doesn't answer is taken out of service.
3. **Switch.** Clients read from the new list, one after the other. It doesn't matter any more who's first, because writes clear both places.
4. **Clean up.** When the last client has switched, go on clearing both places until every card that was made up to then has expired. Then forget the old list.

**In a database** there's one more step, because a moved key can't be fetched again from somewhere else. The new server must first receive its part of the data. Meanwhile the old owner goes on answering, and new writes go to both. Only then does the ownership change. If five servers hold 300 GB each, a sixth takes 1,500 / 6 = 250 GB. At 125 MB/s that's 2,000 s, about 33 minutes (**calc**). The way there belongs to [Rebalancing & Resharding](../../shard-operations/rebalancing-resharding/README.md).

With the four steps the story of the slow motion ends well. The program's second run differs from line 5 on:

```text
$ python3 two_lists.py announced
...
 1102.75 ms  Emil throws the card at ember away                        cobalt=- ember=-
 1200.25 ms  Emil finds no card at cobalt: miss                        cobalt=- ember=-
 1202.75 ms  Emil has fetched 49 from the book, a card is at cobalt now cobalt=49 ember=-
 2100.25 ms  Nora finds no card at ember: miss                         cobalt=49 ember=-
 2102.75 ms  Nora has fetched 49 from the book, a card is at ember now cobalt=49 ember=49
                  the price is 49, Nora saw 49
                  t = 3000 ms: now Emil has the new list too
 3100.25 ms  Emil reads 49 at ember: hit                               cobalt=49 ember=49
 4102.25 ms  Emil writes 52 into the book                              cobalt=49 ember=49
 4102.50 ms  Emil throws the card at cobalt away                       cobalt=- ember=49
 4102.75 ms  Emil throws the card at ember away                        cobalt=- ember=-
                  t = 5000 ms: ember is switched off, everybody goes back to the old list
 5100.25 ms  Nora finds no card at cobalt: miss                        cobalt=- ember=-
 5102.75 ms  Nora has fetched 52 from the book, a card is at cobalt now cobalt=52 ember=-
                  the price is 52, Nora saw 52
```

- **It clears, and doesn't correct.** At the lake Emil has the new price written on both cards. A program throws both cards away instead. Two prices that are written at nearly the same time could reach the two servers in a different order, and then the cards would differ again.
- **It needs an expiry.** Cards without an end stay for ever, and step 4 never ends. If cards live for 24 hours, so does the old list.
- **It doesn't help against a crash.** Nobody announces a fire. Each client notices it by itself, after a question without an answer, and leaves the dead server's points out from then on. They don't notice at the same moment, so for some seconds there are two lists. When the server returns, it must come back **empty**, otherwise it brings cards from before the crash. That isn't enough either: the neighbors keep the cards that they made during the outage, and the next failure brings those back. Remove them, or don't trust the ring until they have expired.
- **It doesn't cure cache-aside itself.** A slow reader can still put an old card back after a write, with one list as well. That race belongs to [Cache Invalidation](../../../system-design/cache-operations/cache-invalidation/README.md).

A short expiry limits every one of these mistakes, also those that nobody has thought of. The price is more misses.

<a id="ri-12"></a>
## `RI-12` ketama Points in Memory
<!-- Ring Internals | Bytes, nanoseconds and chance | How a server's name becomes 160 numbers, and what a lookup in them costs -->
So far a point was "the hash of a name". ketama, written at Last.fm in 2007, saves work: one MD5 digest has 16 bytes, and that's enough for four points. So 40 digests make 160 points [[1]](#r1).

![The 16 bytes of one digest in four groups of four bytes: 2f 67 a6 dc, 01 a1 0b 00, fe 02 07 59 and 7d d3 58 fd](./figures/ketama.svg)
*Figure 14: MD5 of the text `10.0.1.5:11211-0`. Each group of four bytes is one place on a circle of 2^32.*

```text
$ python3 ketama.py
MD5("10.0.1.5:11211-0") = 2f 67 a6 dc 01 a1 0b 00 fe 02 07 59 7d d3 58 fd
  bytes  0 to  3: 2f 67 a6 dc  ->  0xdca6672f = 3,701,892,911
  bytes  4 to  7: 01 a1 0b 00  ->  0x000ba101 = 762,113
  bytes  8 to 11: fe 02 07 59  ->  0x590702fe = 1,493,631,742
  bytes 12 to 15: 7d d3 58 fd  ->  0xfd58d37d = 4,250,456,957
points of this server: 160, the key farm:7 is at 0xf29420db
    5 servers:     800 points x 8 bytes =      6.4 KB, 10 steps of the search
  100 servers:  16,000 points x 8 bytes =    128.0 KB, 14 steps of the search
 1000 servers: 160,000 points x 8 bytes =  1,280.0 KB, 18 steps of the search
```

The four bytes are read backwards: `2f 67 a6 dc` becomes `0xdca6672f`, because the lowest byte comes first (little-endian). A client that reads them the other way builds a perfectly good ring, only a different one. The same happens if one client says `10.0.1.5:11211` and the other `cache-1:11211`. So when two languages share a cache, compute ten keys in both and compare the owners before the first real request.

A point is 8 bytes here, 4 for the place and 4 for the number of the server. The search is the binary search of [Ring Lookup](#hr-05):

```text
$ python3 bench.py
servers   points   ring KB   modulo ns   jump ns   ring ns
      5      800       6.4        10.8      31.5      47.8
    100    16000     128.0        10.7      65.4      64.1
   1000   160000    1280.0        10.8      84.8     103.0
```

Measured with `lookup.c` on an Apple M1 Max. The times contain mixing the bits of the key (a few ns) but no hashing of a text. Expected were some tens of ns for 10 steps, and about twice as much for 18.

- 200 times as many servers make the ring only about twice as slow. That's what halving does.
- Even the slowest value is far below the 250,000 ns that the way to the cache takes. **Nobody should choose jump hash or Maglev for the speed of a lookup in front of a network request.** They matter in load balancers, which decide for millions of packets per second.
- Expensive is something else: building the list. 1,000 servers are 160,000 points that have to be hashed and sorted. So build it once per change and never per request. [Discord's Ring Process](#rc-17) shows what can go wrong besides.

<a id="ri-13"></a>
## `RI-13` Jump Hash
<!-- Ring Internals |  | How a loop of a few lines finds the server without any list -->
Imagine that a farm goes through the history of the dairies in fast motion. At each opening it throws dice: go to the new one or stay? When the 5th opens, it should move with a chance of 1 in 5. Then everybody has a fair share after each opening, and nobody ever moves between two old ones.

The dice must fall in the same way every time, so they come from the key itself. And because most openings end with "stay", the loop jumps right to the next one where the farm moves. That's the whole algorithm of Lamping and Veach, Google 2014 [[5]](#r5):

```python
def jump(key, buckets):                      # Lamping and Veach, 2014
    b, j = -1, 0
    while j < buckets:
        b = j
        key = (key * 2862933555777941757 + 1) % 2 ** 64
        j = int((b + 1) * (2 ** 31 / ((key >> 33) + 1)))
    return b


```

- `key >> 33` takes 31 random bits. The division makes a random number r between 0 and 1 out of them, and the next jump goes to (b + 1) / r, rounded down.
- For 5 servers the loop runs 1 + 1/2 + 1/3 + 1/4 + 1/5 = 2.28 times on average, for 1,000 servers 7.5 times (**calc**). That's why its time in the table above grows slowly.
- **What it can't do**: remove server 2 of 5. Servers are numbers, and numbers have no gaps. In [the comparison](#al-08) 75 % of the keys moved. The paper says it openly: it's better suited for data storage than for web caches [[5]](#r5). In a database a shard doesn't disappear, because its copies take over its number.

<a id="ri-14"></a>
## `RI-14` Arc Length & Preference List
<!-- Ring Internals |  | How unfair chance is, by formula, and how a key finds three servers in three zones -->
Throw five points on a circle, and you'd expect five similar arcs. Chance doesn't work like that: small gaps are common and a few are huge.

**The longest of N arcs** is on average (1 + 1/2 + ... + 1/N) times as long as the mean. For five servers that's 2.28. With v points each, the shares of N servers spread around the mean by about √((N − 1) / (N × v + 1)):

```text
$ python3 shares.py points
points  fullest server / average: mean, 5 %, 95 %    spread of a share, simulated and by formula
     1      2.30   1.50   3.60                      82.3%    81.6%
     3      1.75   1.28   2.48                      50.8%    50.0%
    10      1.41   1.15   1.78                      28.8%    28.0%
    30      1.22   1.09   1.41                      16.5%    16.3%
   100      1.12   1.05   1.20                       8.8%     8.9%
   160      1.10   1.04   1.17                       7.2%     7.1%
   300      1.07   1.03   1.13                       5.2%     5.2%
  1000      1.04   1.02   1.07                       2.8%     2.8%
one point each, by hand: 1 + 1/2 + 1/3 + 1/4 + 1/5 = 2.28
```

By hand for 160 points: √(4 / 801) = 7.1 %. Four times as many points halve it. The column `95 %` is the one to buy hardware with: an unlucky ring gives one server 1.17 times the average, so plan the average at 1 / 1.17 = 85 % of what a server can do, and then subtract what a crash adds. With four servers left instead of five, that's another factor of 1.25.

**Copies.** A database doesn't want one server per key but three. The rule continues naturally: drive on until you've passed three dairies. This list is called the **preference list**. With virtual nodes there's a trap: the next point often belongs to a server that you've already got. Three points in a row belong to three different servers only with a chance of 4/5 × 3/5 = 48 %. So the walk skips a server that it has, and Dynamo's paper from 2007 says so explicitly [[6]](#r6). It also skips a zone, a building with its own power, that already has a copy:

With 160 points per server, one of agnes's points lies between `farm:7` and ember's next one. So from here on farm 7 belongs to agnes, and ember comes second. At the lake, with one point each, it was ember.

![The walk from farm:7 over nine points: agnes copy 1, ember same zone, dahlia copy 2, ember, agnes, ember, agnes, agnes skipped, birch copy 3](./figures/walk.svg)
*Figure 15: Nine points for three copies. Without zones the walk would have ended after three points, with agnes and ember in the same building.*

Zones have a price that surprises many teams. West has only one server, so dahlia gets a copy of **every** card, twice as many as the others. The program of [Copies & Limits](#by-22) counts it. The rule: as many servers in each zone as in the others. And if dahlia fails, `owners` finds only two zones and returns two servers, without a warning. A real database has to decide what it does then: put two copies into one zone, or report an error.

<a id="ri-15"></a>
## `RI-15` Bounded Loads
<!-- Ring Internals |  | What to do when a server is full although the ring is fair -->
All rules so far spread the *farms* fairly. But if farm 7 delivers as much milk as all others in the village together, its dairy is full, and collecting points don't help. One key has one place.

The cure of Mirrokni, Thorup and Zadimoghaddam, 2016: **a full dairy sends the farmer on to the next one** [[7]](#r7). Full means more than c times the average, for example c = 1.25. The more a server may exceed the average, the fewer requests move on.

Here farm 7 gets 10 % of 10,000 requests that are open at the same time:

```text
$ python3 step6.py
farm:7 gets 10% of 10,000 open requests, the average is 2,000 per server
limit   agnes   birch  cobalt  dahlia   ember   farm:7 is served by
 none   2,891   1,711   1,623   1,737   2,038   agnes 992
  2.0   2,889   1,712   1,623   1,737   2,039   agnes 990, ember 2
 1.25   2,494   1,809   1,672   1,832   2,193   agnes 865, ember 127
 1.05   2,097   1,968   1,815   2,026   2,094   agnes 706, ember 247, dahlia 39
```

![Open requests of five servers, without a limit and with a limit of 1.25. agnes falls from 2,891 to 2,494, just under 2,500. ember takes the largest part of the rest and has 2,193](./figures/bounded.svg)
*Figure 16: agnes stays under the line, and what's too much moves on to its neighbors on the ring. Computed by `build/step6.py`.*

**By hand.** The other 9,000 requests give agnes its share of the ring, 20.5 %, so about 1,850. Farm 7 adds about 1,000, which makes 2,850. The limit is 1.25 × 2,000 = 2,500. So some 350 have to move on, those of farm 7 and those of others.

- **The second choice is always the same.** Farm 7 always overflows to ember first, so ember soon has its card too. Sending the overflow to a random server would create cards everywhere.
- **Each overflow makes another copy.** The first request at ember is a miss, and a write has to clear two places. If prices must be right at once, that's a real price.
- **Somebody has to know the loads.** A load balancer such as HAProxy sees its own open requests [[4]](#r4). A thousand web servers with a ring each see only their own. For them, a small cache inside the web server is the simpler cure, see [Hot Keys](../../../system-design/cache-operations/hot-keys/README.md).
- **c close to 1 isn't better.** At 1.05 farm 7 is served by three servers already, and other farms leave their server too. HAProxy's documentation calls 125 to 200 reasonable [[4]](#r4).

<a id="rc-16"></a>
## `RC-16` MIT's Paper, 1997 & Last.fm, 2007
<!-- Real Cases | Four companies and their rings | Where the idea comes from, and how one team stopped emptying its cache -->
**The idea.** In 1997 Karger, Lehman, Leighton, Panigrahy, Levine and Lewin at MIT looked for a way to spread web pages over many caches. Their paper names both problems of this page. With ordinary hashing, nearly every page gets a new place when the number of caches changes. And clients have different "views", their word for Emil's old newspaper [[8]](#r8). It also has the virtual nodes: each cache gets several points on the circle.

**What people saw at Last.fm.** The music site kept data in a pool of memcached servers. Its clients used `hash(key) % number of servers`. Whenever servers were added or removed, "everything hashed to different servers, which effectively wiped the entire cache", wrote its engineer RJ on 10 April 2007 [[9]](#r9). That happened often enough for them to write a library against it.

**The cause** was that one line. **What was changed**: a library called ketama, with 100 to 200 points per server. When he wrote, it had been in use for about ten days, just in time for moving many web servers between data centers. How much the hit rate improved isn't in the post.

*At the lake: the farmers stopped dividing and began to drive in a circle.*

![The back of a stack of flat servers in a dark cabinet, with green and black cables on both sides](./figures/cache-servers.jpg)
*Figure 17: The real dairies: servers of the Wikimedia Foundation in San Francisco, 2013. This data center is used for caching [[10]](#r10). Which server is next on a ring can't be seen here. The neighbor in the cabinet and the neighbor on the ring have nothing to do with each other. Photo: Mutante, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0), [source](https://commons.wikimedia.org/wiki/File:Wikimedia_racks_ULSFO_2013_06_20_06_servers.jpg). Scaled down.*

<a id="rc-17"></a>
## `RC-17` Discord's Ring Process, 2017
<!-- Real Cases |  | How a correct ring became the bottleneck of a chat service -->
Discord uses a ring to find the server on which a group (a "guild") lives. In July 2017 the company described how the lookup itself became too slow [[11]](#r11).

**What people saw.** When many users reconnected at once, the process that held the ring couldn't keep up, and the whole system became overloaded.

**What happened inside.** Discord's system is written in Elixir and runs on the virtual machine of Erlang. Processes there share no memory. One process owned the ring, and all others had to send it a message and wait. One such question cost about 12 µs. A machine could have 500,000 sessions, and an average user is in 5 guilds:

500,000 × 5 = 2.5 million lookups, times 12 µs = **30 s**, just to find servers after a restart.

![Three bars for 2.5 million lookups: 30 seconds when one process answers, 17.5 when the ring is copied out of a shared table, 0.75 when it's read in place](./figures/discord.svg)
*Figure 18: The ring was the same each time. Only the way to its bytes changed. Source: Discord's report [[11]](#r11).*

**What was changed.** First they put the ring into ETS, a table in shared memory. But a read copies the data, and the ring was large: 7 µs, 17.5 s in all. Then they stored it as constant data inside a compiled module, which every process can read without copying: 0.3 µs, 0.75 s in all. Building that module can take up to a second, which is fine for something that rarely changes.

**And then** the next part broke. The slow lookup had held back the sessions. Now nearly five million of them rushed to the ten processes that came after it, and those needed a limit for the number of open questions.

*At the lake: everybody knew the rule, but only one man had the map, and there was a queue in front of his house.*

<a id="rc-18"></a>
## `RC-18` Vimeo's Popular Videos, 2016
<!-- Real Cases |  | Why a fair ring overloaded servers, and what a limit of the load saved -->
Vimeo's program Skyfire cuts videos into short pieces while people watch. For each video it needs an index, which is expensive to make. So requests for the same video should reach the same server [[12]](#r12).

```mermaid
flowchart TB
    A["First tests<br/>HAProxy with a ring"] --> B["Popular videos can<br/>overload their servers"]
    B --> C["By November 2015<br/>fewest connections first,<br/>shared memcached for the indexes"]
    C --> D["August 2016<br/>the paper on bounded loads"]
    D --> E["26 October 2016<br/>part of HAProxy 1.7.0-dev5"]
    E --> F["Afterwards<br/>many more requests find<br/>the index on their server"]
```
*Figure 19: The way from the ring to the ring with a limit took more than a year. An own idea of August 2015 had failed in a simulation. Dates from Vimeo's report [[12]](#r12).*

**What people saw.** With the ring, all requests for a popular video went to the same few servers, which could overload them. Before Skyfire opened to more than a few chosen members, the team found that too serious to ignore. With "fewest connections first" the load was even, but the same video now reached all servers. So the indexes went into a shared cache, and that cache had to send up to 400 or 500 Mbit/s per server, about 8 Gbit/s in all.

**The cause** of the first problem was popularity. A ring spreads videos, not viewers.

**What was changed.** Andrew Rodland of Vimeo read the paper on bounded loads and built it into HAProxy. Afterwards each shared cache server stayed below 100 Mbit/s. The authors of the paper speak of a factor of almost 8 [[13]](#r13). Response times stayed the same, and the report says so: the gain was a bottleneck less, not speed.

*At the lake: a dairy whose yard is full waves the next milk cart on.*

<a id="rc-19"></a>
## `RC-19` Cassandra's 256 Tokens, 2018
<!-- Real Cases |  | Why more points made a database less available -->
Cassandra is a database that keeps three copies on a ring. A point is called a token there. For years its default was 256 per server. In 2018 Joseph Lynch and Josh Snyder of Netflix showed with a model why that's too many [[14]](#r14).

**What happens inside.** A question that needs two of three copies fails if two servers with the same data are down at once. With few tokens a server shares its data with few others. With 256 it shares some data with nearly every server outside its own zone. Then any second failure *in another zone* hits some data.

| Their example: 96 servers with 300 GB, each fails once in 4 years | 256 tokens | 4 tokens |
|---|---:|---:|
| Servers that share data with a given one | 64 | 7.5 |
| Expected outages in 100 years, of some part of the data | 2.98 | 0.35 |

By hand: 96 servers × 25 failures = 2,400 failures in 100 years. The model needs 2,457 s to refill a server. In that time one of 64 partners fails with a chance of 2,457 × 64 ÷ 126 million s = 0.125 %. 2,400 × 0.125 % = 3.0. It's a model and no incident report, and its rates are assumptions.

**What was changed.** Cassandra 4.0 lowered the default from 256 to 16, and it now chooses the places with care instead of by chance [[15]](#r15). That's how 16 can be enough for a fair load.

*At the lake: every farmer has three dairies, and a decision needs two of them. If each dairy shares farms with nearly every other one, two fires on different shores nearly always leave some farmer with only one.*

For a cache this case doesn't count, because a card has only one place and the original is in the database.

# Build your own
A ring in Python, from the farmers' division to a ring with copies and limits. Each step is a file that uses the ones before. Save them as `step1.py` to `step6.py` and `two_lists.py` in one folder and type along. You need Python 3.9 or later and nothing else.

<a id="by-20"></a>
## `BY-20` Division & Ring
<!-- Build Your Own | Six steps and a broken one | Steps 1 and 2: count who moves, then put everybody on a circle -->
**Step 1: the old rule.** One line of code, and a count of who has to move.

```python
# Step 1: the old rule. Divide the number of the farm by the number of dairies. The rest is the dairy.
FOUR = ["agnes", "birch", "cobalt", "dahlia"]
FIVE = FOUR + ["ember"]


def old_rule(farm, dairies):
    return dairies[farm % len(dairies)]


if __name__ == "__main__":
    print("farm  with 4  with 5")
    for farm in range(1, 13):
        before, after = old_rule(farm, FOUR), old_rule(farm, FIVE)
        print(f"{farm:>4}  {before:7} {after:7}", "" if before == after else "moves")
    for farms in (12, 1_000_000):
        moved = sum(old_rule(f, FOUR) != old_rule(f, FIVE) for f in range(1, farms + 1))
        print(f"{moved:,} of {farms:,} farms move = {moved / farms:.0%}")
```
```text
$ python3 step1.py
farm  with 4  with 5
   1  birch   birch
   2  cobalt  cobalt
   3  dahlia  dahlia
   4  agnes   ember   moves
   5  birch   agnes   moves
   6  cobalt  birch   moves
   7  dahlia  cobalt  moves
   8  agnes   dahlia  moves
   9  birch   ember   moves
  10  cobalt  agnes   moves
  11  dahlia  birch   moves
  12  agnes   cobalt  moves
9 of 12 farms move = 75%
800,000 of 1,000,000 farms move = 80%
```

Farm 7 goes from Dahlia to Cobalt, like Nora on Sunday evening. With a million farms the share settles at exactly 80 %.

**Step 2: the ring.** `place` is the hash, `Ring` is the sorted list, `owner` is the farmer who looks along the road.

```python
# Step 2: the ring. Dairies and farms get a place on the same circle, and each farm takes the next dairy.
import bisect
import hashlib
from step1 import FOUR, FIVE

CIRCLE = 2 ** 64
FARMS = [f"farm:{n}" for n in range(1, 13)]


def place(name):
    return int.from_bytes(hashlib.sha256(name.encode()).digest()[:8], "big")


class Ring:
    def __init__(self, servers):
        self.points = sorted((place(label), s) for s in servers for label in self.labels(s))
        self.places = [p for p, s in self.points]

    def labels(self, server):
        return [server]                                   # one point per server, for now

    def owner(self, key):
        i = bisect.bisect_left(self.places, place(key))   # the first point at or after the key
        return self.points[i % len(self.points)][1]       # behind the last point comes the first


def moved(keys, before, after):
    return [k for k in keys if before.owner(k) != after.owner(k)]


if __name__ == "__main__":
    four, five = Ring(FOUR), Ring(FIVE)
    for key in sorted(FARMS + FIVE, key=place):
        who = "a dairy" if key in FIVE else f"{four.owner(key):7} {five.owner(key):7}"
        print(f"{place(key):016x}  {place(key) / CIRCLE * 12:5.2f} o'clock  {key:8} {who}")
    print("moved:", ", ".join(moved(FARMS, four, five)))
    many = [f"farm:{n}" for n in range(1, 100_001)]
    print(f"moved of 100,000: {len(moved(many, four, five)) / 1000:.1f} %")
```
```text
$ python3 step2.py
263c1f475a76224f   1.79 o'clock  farm:3   agnes   agnes
2994fed23b7c8a6b   1.95 o'clock  farm:6   agnes   agnes
37742e00d990d888   2.60 o'clock  agnes    a dairy
3b110cc938a2c1e2   2.77 o'clock  farm:1   birch   birch
4e2bed90ec631443   3.66 o'clock  farm:9   birch   birch
548a42517fa28525   3.96 o'clock  birch    a dairy
695882ef598886bd   4.94 o'clock  farm:5   cobalt  ember
6dc6c09634216b81   5.15 o'clock  farm:7   cobalt  ember
720f3e497cde6134   5.35 o'clock  farm:10  cobalt  ember
7cadc15d609c4ae9   5.84 o'clock  ember    a dairy
8964bb03dff9eaff   6.44 o'clock  farm:8   cobalt  cobalt
95aa9722a19eedf1   7.02 o'clock  farm:12  cobalt  cobalt
9d8906d05da2212e   7.38 o'clock  farm:11  cobalt  cobalt
a2bdc78162b620e9   7.63 o'clock  cobalt   a dairy
b793a2e7e11fd604   8.61 o'clock  farm:2   dahlia  dahlia
cc7c08baa132ecf0   9.59 o'clock  farm:4   dahlia  dahlia
ea9f2e882b7f8fcd  11.00 o'clock  dahlia   a dairy
moved: farm:5, farm:7, farm:10
moved of 100,000: 15.8 %
```

This is the lake of Figure 3 as text: first the hash, then the same place on a clock, then the owner with four and with five dairies. The two important lines are in `owner`: `bisect_left` finds the first point at or after the key, and `% len(self.points)` closes the ring.

<a id="by-21"></a>
## `BY-21` Collecting Points & Fire
<!-- Build Your Own |  | Steps 3 and 4: many points per server, then one server burns down -->
**Step 3: many points.** Only `labels` changes. Everything else is inherited.

```python
# Step 3: collecting points. Each server gets many places on the circle instead of one.
from collections import Counter
from step1 import FOUR, FIVE
from step2 import Ring, moved

MANY = [f"farm:{n}" for n in range(1, 100_001)]


class PointRing(Ring):
    def __init__(self, servers, points=160):
        self.count = points
        super().__init__(servers)

    def labels(self, server):
        return [server] + [f"{server}+{i:02}" for i in range(2, self.count + 1)]


if __name__ == "__main__":
    print("points  " + "  ".join(f"{s:>6}" for s in FIVE) + "  fullest  moved by ember")
    for points in (1, 3, 10, 160, 1000):
        four, five = PointRing(FOUR, points), PointRing(FIVE, points)
        load = Counter(five.owner(k) for k in MANY)
        row = "  ".join(f"{load[s] / 1000:5.1f}%" for s in FIVE)
        gone = len(moved(MANY, four, five)) / len(MANY)
        print(f"{points:6}  {row}  {max(load.values()) / 20_000:6.2f}x  {gone:13.1%}")
```
```text
$ python3 step3.py
points   agnes   birch  cobalt  dahlia   ember  fullest  moved by ember
     1   30.1%   11.4%   14.7%   28.1%   15.8%    1.50x          15.8%
     3   16.7%   12.7%   15.7%   35.7%   19.1%    1.78x          19.1%
    10   15.0%   23.5%   21.3%   25.1%   15.1%    1.26x          15.1%
   160   20.5%   19.2%   18.4%   19.4%   22.5%    1.12x          22.5%
  1000   20.1%   20.2%   19.7%   20.0%   20.1%    1.01x          20.1%
```

The third line is worth a look: with 3 points dahlia has more than with 1. A few more points can be worse, if you're unlucky. The last column should come close to 20 %, and with 1,000 points it does.

**Step 4: the fire.** Take cobalt out and ask who has its farms now.

```python
# Step 4: Cobalt burns down. Who gets its farms?
from collections import Counter
from step1 import FIVE
from step2 import Ring
from step3 import PointRing, MANY

REST = [s for s in FIVE if s != "cobalt"]

if __name__ == "__main__":
    for title, before, after in (("1 point each", Ring(FIVE), Ring(REST)),
                                 ("160 points each", PointRing(FIVE), PointRing(REST))):
        lost = [k for k in MANY if before.owner(k) == "cobalt"]
        heirs = Counter(after.owner(k) for k in lost)
        others = sum(before.owner(k) != after.owner(k) for k in MANY) - len(lost)
        print(f"{title}: cobalt had {len(lost):,} of 100,000")
        for s in REST:
            print(f"  {s:7} takes {heirs[s]:6,}")
        print(f"  farms of other dairies that move: {others}")
```
```text
$ python3 step4.py
1 point each: cobalt had 14,657 of 100,000
  agnes   takes      0
  birch   takes      0
  dahlia  takes 14,657
  ember   takes      0
  farms of other dairies that move: 0
160 points each: cobalt had 18,394 of 100,000
  agnes   takes  6,605
  birch   takes  3,737
  dahlia  takes  4,414
  ember   takes  3,638
  farms of other dairies that move: 0
```

<a id="by-22"></a>
## `BY-22` Copies & Limits
<!-- Build Your Own |  | Steps 5 and 6: three servers in three zones, and a server that says it's full -->
**Step 5: three copies.** `walk` drives around the ring, `owners` picks. A zone is a building with its own power, so three copies in three zones survive the loss of a building.

```python
# Step 5: three copies. Walk on until three different servers in three different zones are found.
import bisect
from collections import Counter
from step1 import FIVE
from step2 import place
from step3 import PointRing

ZONE = {"agnes": "north", "ember": "north", "birch": "south", "cobalt": "south", "dahlia": "west"}


class CopyRing(PointRing):
    def walk(self, key):
        i = bisect.bisect_left(self.places, place(key))
        for step in range(len(self.points)):
            yield self.points[(i + step) % len(self.points)][1]

    def owners(self, key, copies=3, zones=False):
        found, steps = [], 0
        for server in self.walk(key):
            steps += 1
            same = server in found or (zones and ZONE[server] in {ZONE[s] for s in found})
            if not same:
                found.append(server)
            if len(found) == copies:
                break
        return found, steps


if __name__ == "__main__":
    ring = CopyRing(FIVE)
    walk = ring.walk("farm:7")
    print("next 8 points: ", " ".join(next(walk) for _ in range(8)))
    for title, zones in (("3 servers", False), ("3 servers in 3 zones", True)):
        found, steps = ring.owners("farm:7", zones=zones)
        print(f"{title}: {', '.join(found)} after {steps} points")
    for title, zones in (("3 servers", False), ("3 zones", True)):
        copies = Counter(s for n in range(1, 10_001) for s in ring.owners(f"farm:{n}", zones=zones)[0])
        print(f"{title}: part of all cards on each server:", ", ".join(f"{s} {copies[s] / 100:.0f}%" for s in FIVE))
    naive = sum(len(set(s for s, _ in zip(ring.walk(f"farm:{n}"), range(3)))) < 3 for n in range(1, 10_001))
    print(f"the next 3 points belong to fewer than 3 servers: {naive / 100:.1f} % of the farms")
```
```text
$ python3 step5.py
next 8 points:  agnes ember dahlia ember agnes ember agnes agnes
3 servers: agnes, ember, dahlia after 3 points
3 servers in 3 zones: agnes, dahlia, birch after 9 points
3 servers: part of all cards on each server: agnes 66%, birch 62%, cobalt 56%, dahlia 59%, ember 57%
3 zones: part of all cards on each server: agnes 54%, birch 53%, cobalt 47%, dahlia 100%, ember 46%
the next 3 points belong to fewer than 3 servers: 49.5 % of the farms
```

Dahlia is alone in the west and gets a copy of everything. Without the rule for zones, all five have between 56 and 66 %, close to the 60 % that three copies on five servers make. The last line is the trap of [Preference List](#ri-14): without skipping, 49.5 % of the farms would get fewer than three servers. Chance alone gives 100 − 48 = 52 %, and this one ring is a little luckier.

**Step 6: a limit.** Each request asks the servers on its walk, one after the other, until one has room.

```python
# Step 6: bounded loads. A server that has 1.25 times the average sends the request on to the next one.
import math
import random
import sys
from collections import Counter
from step1 import FIVE
from step5 import CopyRing


def spread(ring, requests, factor):
    open_now, where = Counter(), Counter()
    servers = len({s for _, s in ring.points})
    for m, key in enumerate(requests, 1):
        limit = math.ceil(factor * m / servers) if factor else m      # m counts this request too
        server = next(s for s in ring.walk(key) if open_now[s] < limit)
        open_now[server] += 1
        if key == "farm:7":
            where[server] += 1
    return open_now, where


if __name__ == "__main__":
    hot = float(sys.argv[1]) if len(sys.argv) > 1 else 0.10
    dice = random.Random(7)
    requests = ["farm:7" if dice.random() < hot else f"farm:{dice.randint(1, 1_000_000)}" for _ in range(10_000)]
    ring = CopyRing(FIVE)
    print(f"farm:7 gets {hot:.0%} of 10,000 open requests, the average is 2,000 per server")
    print("limit  " + "  ".join(f"{s:>6}" for s in FIVE) + "   farm:7 is served by")
    for factor in (None, 2.0, 1.25, 1.05):
        load, where = spread(ring, requests, factor)
        text = ", ".join(f"{s} {n}" for s, n in where.most_common())
        print(f"{factor or 'none':>5}  " + "  ".join(f"{load[s]:6,}" for s in FIVE) + f"   {text}")
```

```text
$ python3 step6.py
farm:7 gets 10% of 10,000 open requests, the average is 2,000 per server
limit   agnes   birch  cobalt  dahlia   ember   farm:7 is served by
 none   2,891   1,711   1,623   1,737   2,038   agnes 992
  2.0   2,889   1,712   1,623   1,737   2,039   agnes 990, ember 2
 1.25   2,494   1,809   1,672   1,832   2,193   agnes 865, ember 127
 1.05   2,097   1,968   1,815   2,026   2,094   agnes 706, ember 247, dahlia 39
```

The row `none` is the plain ring. With 1.25 no server goes over 2,500, and 127 of farm 7's requests go to ember.

<a id="by-23"></a>
## `BY-23` Break It: Two Lists
<!-- Build Your Own |  | Make Nora read an old price twice, then repair it -->
Now use the ring wrongly, and give two clients different lists. This is the program behind the slow motion.

```python
# Break it: Nora has the new list of dairies, Emil still has the old one. A day of the lake is a second here.
# python3 two_lists.py            the list reaches Emil three seconds late
# python3 two_lists.py announced  the list is announced first, and prices are cleared at both places
import sys
from step1 import FOUR, FIVE
from step2 import Ring

CACHE, BOOK = 0.25, 2.25                      # ms there and back: to a cache server, to the database
OLD, NEW = Ring(FOUR), Ring(FIVE)
KEY = "farm:7"


class Lake:
    def __init__(self):
        self.book = {KEY: 46}
        self.cards = {s: {} for s in FIVE}
        self.cards["cobalt"][KEY] = 46        # yesterday's card

    def read(self, t, who, ring):
        s = ring.owner(KEY)
        t += CACHE
        if KEY in self.cards[s]:
            self.say(t, who, f"reads {self.cards[s][KEY]} at {s}: hit")
        else:
            self.say(t, who, f"finds no card at {s}: miss")
            t += BOOK
            self.cards[s][KEY] = self.book[KEY]
            self.say(t + CACHE, who, f"has fetched {self.book[KEY]} from the book, a card is at {s} now")
        return self.cards[s][KEY]

    def write(self, t, who, price, rings):
        self.book[KEY] = price
        self.say(t + BOOK, who, f"writes {price} into the book")
        for n, s in enumerate(dict.fromkeys(r.owner(KEY) for r in rings), 1):
            self.cards[s].pop(KEY, None)
            self.say(t + BOOK + n * CACHE, who, f"throws the card at {s} away")

    def say(self, t, who, what):
        cards = " ".join(f"{s}={self.cards[s].get(KEY, '-')}" for s in ("cobalt", "ember"))
        print(f"{t:8.2f} ms  {who:4} {what:52} {cards}")


if __name__ == "__main__":
    lake, announced = Lake(), "announced" in sys.argv
    both = [OLD, NEW]
    lake.read(100, "Nora", NEW)
    lake.write(1100, "Emil", 49, both if announced else [OLD])
    lake.read(1200, "Emil", OLD)
    seen = lake.read(2100, "Nora", NEW)
    print("                  the price is 49, Nora saw", seen)
    print("                  t = 3000 ms: now Emil has the new list too")
    lake.read(3100, "Emil", NEW)
    lake.write(4100, "Emil", 52, both if announced else [NEW])
    print("                  t = 5000 ms: ember is switched off, everybody goes back to the old list")
    seen = lake.read(5100, "Nora", OLD)
    print("                  the price is 52, Nora saw", seen)
```
```text
$ python3 two_lists.py
  100.25 ms  Nora finds no card at ember: miss                         cobalt=46 ember=-
  102.75 ms  Nora has fetched 46 from the book, a card is at ember now cobalt=46 ember=46
 1102.25 ms  Emil writes 49 into the book                              cobalt=46 ember=46
 1102.50 ms  Emil throws the card at cobalt away                       cobalt=- ember=46
 1200.25 ms  Emil finds no card at cobalt: miss                        cobalt=- ember=46
 1202.75 ms  Emil has fetched 49 from the book, a card is at cobalt now cobalt=49 ember=46
 2100.25 ms  Nora reads 46 at ember: hit                               cobalt=49 ember=46
                  the price is 49, Nora saw 46
                  t = 3000 ms: now Emil has the new list too
 3100.25 ms  Emil reads 46 at ember: hit                               cobalt=49 ember=46
 4102.25 ms  Emil writes 52 into the book                              cobalt=49 ember=46
 4102.50 ms  Emil throws the card at ember away                        cobalt=49 ember=-
                  t = 5000 ms: ember is switched off, everybody goes back to the old list
 5100.25 ms  Nora reads 49 at cobalt: hit                              cobalt=49 ember=-
                  the price is 52, Nora saw 49
```

Look for the two lines that start with "the price is". Then run `python3 two_lists.py announced`: both are right. The only difference is the list of rings that `write` gets.

<a id="by-24"></a>
## `BY-24` Exercises
<!-- Build Your Own |  | Four questions from easy to hard, with programs that check the answers -->
**1.** Your cache uses the old rule. Would you rather go from 4 to 5 servers or from 4 to 8?

<details><summary>Answer</summary>

To 8, if you have to keep the old rule. The rests by N and by M repeat together after their least common multiple, and only the first min(N, M) rests are equal. From 4 to 5 that's 4 of 20, from 4 to 8 it's 4 of 8:

```python
# Exercise 1: the old rule from N to M servers. How many keys stay?
import math

for n, m in ((4, 5), (6, 7), (4, 6), (4, 8), (4, 12), (100, 101)):
    round_ = math.lcm(n, m)                                    # after so many numbers the two rests repeat
    stay = sum(r % n == r % m for r in range(round_))
    assert stay == min(n, m)
    print(f"{n} to {m}: {stay} of {round_} rests stay = {stay / round_:.1%}, so {1 - stay / round_:.1%} move")
```
```text
$ python3 ex1.py
4 to 5: 4 of 20 rests stay = 20.0%, so 80.0% move
6 to 7: 6 of 42 rests stay = 14.3%, so 85.7% move
4 to 6: 4 of 12 rests stay = 33.3%, so 66.7% move
4 to 8: 4 of 8 rests stay = 50.0%, so 50.0% move
4 to 12: 4 of 12 rests stay = 33.3%, so 66.7% move
100 to 101: 100 of 10100 rests stay = 1.0%, so 99.0% move
```

From 4 to 8 half of the keys still move, but the four new servers' fair share is half too. The same holds for 4 to 12. So if the new number is a multiple of the old one, keys move only to new servers, and the old rule moves none too many.

</details>

**2.** Ember's machine has twice the memory of the others. What do you change, and what share does it get?

<details><summary>Answer</summary>

Give it 320 points instead of 160. It then has 2 of 6 parts:

```python
# Exercise 2: ember has twice the memory, so it gets twice the points.
from collections import Counter
from step1 import FIVE
from step3 import PointRing, MANY


class WeightRing(PointRing):
    def labels(self, server):
        count = self.count * (2 if server == "ember" else 1)
        return [server] + [f"{server}+{i:02}" for i in range(2, count + 1)]


ring = WeightRing(FIVE)
load = Counter(ring.owner(k) for k in MANY)
print(", ".join(f"{s} {load[s] / 1000:.1f}%" for s in FIVE))
print(f"by the points: ember {2 / 6:.1%}, everybody else {1 / 6:.1%}")
```
```text
$ python3 ex2.py
agnes 16.9%, birch 15.3%, cobalt 15.6%, dahlia 16.2%, ember 36.1%
by the points: ember 33.3%, everybody else 16.7%
```

The rest of the difference is luck: 320 random places never add up to exactly a third, see [Arc Length](#ri-14). Remember that twice the keys also means twice the questions, so the network and the processor have to be twice as strong too.

</details>

**3.** The machine of cobalt is broken and gets replaced by a new one with another address. The clients name servers by address. How many farms move?

<details><summary>Answer</summary>

More than cobalt ever had. Its own farms move, and the new name also gets new places, where it takes farms from everybody:

```python
# Exercise 3: the machine of cobalt is replaced. Does the new one keep the name?
from step1 import FIVE
from step2 import moved
from step3 import PointRing, MANY

before = PointRing(FIVE)
had = sum(before.owner(k) == "cobalt" for k in MANY)
for name in ("cobalt", "10.0.1.9"):
    after = PointRing([name if s == "cobalt" else s for s in FIVE])
    gone = moved(MANY, before, after)
    print(f"new machine called {name}: {len(gone):,} of 100,000 farms change their server")
print(f"cobalt had {had:,}")
```
```text
$ python3 ex3.py
new machine called cobalt: 0 of 100,000 farms change their server
new machine called 10.0.1.9: 31,971 of 100,000 farms change their server
cobalt had 18,394
```

With a name that stays, no farm changes its server. Only the cards of cobalt have to be filled again. So name servers by their role and not by their address.

</details>

**4.** Farm 7 becomes famous and gets 40 % of all requests. How many servers does it need at least with a limit of 1.25, and how many does it get?

<details><summary>Answer</summary>

It has 4,000 of 10,000 open requests, and one server may hold 2,500. So at least 2. It gets 4, because the servers have other farms to serve as well:

```text
$ python3 step6.py 0.4
farm:7 gets 40% of 10,000 open requests, the average is 2,000 per server
limit   agnes   birch  cobalt  dahlia   ember   farm:7 is served by
 none   5,268   1,183   1,060   1,165   1,324   agnes 4038
  2.0   4,000   1,264   1,134   1,255   2,347   agnes 3058, ember 980
 1.25   2,500   1,494   1,305   2,201   2,500   agnes 1882, ember 1444, dahlia 710, birch 2
 1.05   2,100   2,099   1,601   2,100   2,100   agnes 1572, ember 1178, dahlia 853, birch 419, cobalt 16
```

Without a limit agnes would have 5,268, more than 2.6 times the average. In the lines for 1.25 and 1.05 you can see the price: farm 7 has a card at four and at five servers, and each new price has to clear all of them.

</details>

More programs lie in the folder of this page: `shares.py` and `refill.py` compute the graphs, `compare.py` the table of the rules, `ketama.py` the bytes and `bench.py` the lookup times.

# Reference
The mistakes, the sums, the words and the sources of this page.

<a id="rf-25"></a>
## `RF-25` What People Get Wrong
<!-- Reference | Look it up | Sentences that sound right, and what's true instead -->
| People say | What's true |
|---|---|
| "Consistent hashing spreads the load evenly" | It keeps keys in place. With one point per server the fullest of five has 2.3 times the average. Only many points make it fair |
| "With enough points no server is overloaded" | Points spread keys, not questions. One popular key still has one server |
| "When a server joins, 1/N of the keys move" | On average, and N counts the new one. In a single ring it's luck: with 160 points and 4 to 5 servers it was between 17.7 and 22.1 % in 90 of 100 rings |
| "The ring protects us when servers change" | From most misses, but not from two lists, and not from cards that wait at an old owner |
| "`hash` in nginx or HAProxy is consistent hashing" | Only with the word `consistent`. The default moves most keys |
| "More points are always better" | For a cache they only cost memory and time. For a database with copies they make it likelier that two failures hit the same data |
| "Jump hash is the better ring" | It can't remove a server in the middle, and servers have no names |
| "Consistent" means that everybody reads the same value | It has nothing to do with [consistency](../../consistency-models/linearizability/README.md) of data. It's the *placement* that stays consistent when servers change |

<a id="rf-26"></a>
## `RF-26` Formulas
<!-- Reference |  | The sums of this page, each with its worked value -->
| Question | Formula | On this page |
|---|---|---|
| Moved keys, old rule, N to N + 1 | N / (N + 1) | 4 / 5 = 80 % |
| Moved keys, old rule, N to M | 1 − min(N, M) / lcm(N, M) | 4 to 8: 1 − 4 / 8 = 50 % |
| Moved keys, ring, N to N + 1 | 1 / (N + 1) on average | 1 / 5 = 20 % |
| Load on the database after a change | questions × (moved + stayed × normal misses) | 20,000 × (0.2 + 0.8 × 0.01) = 4,160/s |
| Fullest server with one point each | (1 + 1/2 + ... + 1/N) × average | 2.28 × for N = 5 |
| Spread of a share with v points | √((N − 1) / (N × v + 1)) | √(4 / 801) = 7.1 % |
| Limit with bounded loads | c × open requests / servers, rounded up | 1.25 × 10,000 / 5 = 2,500 |
| Memory of a ring | servers × points × 8 bytes | 5 × 160 × 8 = 6.4 KB |

<a id="rf-27"></a>
## `RF-27` Glossary
<!-- Reference |  | Each term with its picture from the lake -->
| Term | Meaning | At the lake |
|---|---|---|
| Arc | the part of the ring before a point, whose keys it owns | a stretch of road |
| Bounded load | a server with more than c times the average passes requests on | a full yard waves carts on |
| Hot key | one key with a large part of all questions | a farm as big as a village |
| Ketama | a program library of 2007 with 160 points per server, today a name for rings in general | |
| Modulo | the rest of a division | the old rule |
| Orphan | a copy at a server that isn't the owner any more | the card at Cobalt after Emil read the newspaper |
| Preference list | the servers that keep the copies of a key, in order | the next three different dairies |
| Ring, continuum | the sorted list of all points, with the end joined to the beginning | the round road |
| Token, virtual node, point | one of several places of a server on the ring | a collecting point |
| View | the list of servers that a client knows | the newspaper that somebody has read |
| Zone | a building with its own power and network | a shore |

<a id="rf-28"></a>
## `RF-28` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | RJ, libketama, `ketama.c`, 40 digests with 4 points each [link](https://raw.githubusercontent.com/RJ/ketama/18cf9a7717dad0d8106a5205900a17617043fe2c/libketama/ketama.c) | `read` |
| <a id="r2"></a>2 | Envoy 1.40.2 documentation, Supported load balancers, Ring hash and Maglev [link](https://www.envoyproxy.io/docs/envoy/v1.40.2/intro/arch_overview/upstream/load_balancing/load_balancers) | `read` |
| <a id="r3"></a>3 | nginx documentation, ngx_http_upstream_module, `hash`, read in December 2026 [link](https://nginx.org/en/docs/http/ngx_http_upstream_module.html) | `read` |
| <a id="r4"></a>4 | HAProxy 3.3 Configuration Manual, `hash-type`, `hash-balance-factor` [link](https://docs.haproxy.org/3.3/configuration.html) | `read` |
| <a id="r5"></a>5 | Lamping, Veach, "A Fast, Minimal Memory, Consistent Hash Algorithm", 2014 [link](https://arxiv.org/abs/1406.2294) | `read` |
| <a id="r6"></a>6 | DeCandia and others, "Dynamo: Amazon's Highly Available Key-value Store", SOSP 2007, sections 4.2 and 4.3 [link](https://www.allthingsdistributed.com/files/amazon-dynamo-sosp2007.pdf) | `read` |
| <a id="r7"></a>7 | Mirrokni, Thorup, Zadimoghaddam, "Consistent Hashing with Bounded Loads", 2016 [link](https://arxiv.org/abs/1608.01350) | `read` |
| <a id="r8"></a>8 | Karger, Lehman, Leighton, Panigrahy, Levine, Lewin, "Consistent Hashing and Random Trees", STOC 1997 [link](https://www.akamai.com/site/en/documents/research-paper/consistent-hashing-and-random-trees-distributed-caching-protocols-for-relieving-hot-spots-on-the-world-wide-web-technical-publication.pdf) | `read` |
| <a id="r9"></a>9 | RJ, "libketama, a consistent hashing algo for memcache clients", Last.fm, 10 April 2007, archived copy [link](https://web.archive.org/web/2007/http://www.last.fm/user/RJ/journal/2007/04/10/rz_libketama_-_a_consistent_hashing_algo_for_memcache_clients) | `read` |
| <a id="r10"></a>10 | Wikitech, ulsfo data center, "Usage: Edge caching" [link](https://wikitech.wikimedia.org/wiki/Ulsfo_cluster) | `read` |
| <a id="r11"></a>11 | Vishnevskiy, "How Discord Scaled Elixir to 5,000,000 Concurrent Users", 6 July 2017 [link](https://discord.com/blog/how-discord-scaled-elixir-to-5-000-000-concurrent-users) | `read` |
| <a id="r12"></a>12 | Rodland, "Improving load balancing with a new consistent-hashing algorithm", Vimeo, December 2016, archived copy [link](https://web.archive.org/web/2017/https://medium.com/vimeo-engineering-blog/improving-load-balancing-with-a-new-consistent-hashing-algorithm-9f1bd75709ed) | `read` |
| <a id="r13"></a>13 | Google Research, "Consistent Hashing with Bounded Loads", 3 April 2017 [link](https://research.google/blog/consistent-hashing-with-bounded-loads/) | `read` |
| <a id="r14"></a>14 | Lynch, Snyder, "Cassandra Availability with Virtual Nodes", 2018 [link](https://jolynch.github.io/pdf/cassandra-availability-virtual.pdf) | `read` |
| <a id="r15"></a>15 | Apache Cassandra 5.0.9, NEWS.txt, CASSANDRA-13701 [link](https://raw.githubusercontent.com/apache/cassandra/cassandra-5.0.9/NEWS.txt) | `read` |
| <a id="r16"></a>16 | nginx 1.31.11, `ngx_http_upstream_hash_module.c` [link](https://raw.githubusercontent.com/nginx/nginx/release-1.31.11/src/http/modules/ngx_http_upstream_hash_module.c) | `read` |
