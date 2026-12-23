<!-- AD-07.15 | deep | M -->
# Fan-Out on Write vs on Read
`AD-07.15` [System Design](../../README.md) › Design Process › Core Trade-offs · about 58 minutes

One piece of news has many readers. Somebody has to bring the two together: the writer, once for each reader, or each reader, again and again. Every feed, group chat and notification rests on this choice. After this page you can compute both sides, say which accounts need the other way, and build a small feed that uses both.

**Needs**: [Access Patterns & Read/Write Ratio](../../requirements/access-patterns-read-write-ratio/README.md), [Push vs Pull](../push-vs-pull/README.md). **Leads to**: [Design a News Feed (X, Instagram)](../../medium-system-problems/design-a-news-feed/README.md), [Design a Notification Service](../../easy-system-problems/design-a-notification-service/README.md), [Social Graph Stores (TAO)](../../../internet-platforms/social-platforms/social-graph-stores/README.md), [Views & Materialized Views](../../../data-storage/sql/views-materialized-views/README.md), [Feed Ranking](../../../internet-platforms/social-platforms/feed-ranking/README.md).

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
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Twelve Cards & a Poster</a></td><td>Two ways to tell people something, and who does the walking</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Behind 5,000 Invitations</a></td><td>How a singer's mail keeps a baby's cards from arriving</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Letterbox, Doors & Column</a></td><td>Why the town uses cards for most news and a poster for Lua's</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">Number 9 & the Wrong Date</a></td><td>What copies cost after they've been delivered</td></tr>
    <tr><td nowrap><code>ID-05</code></td><td><a href="#id-05">From Town to App</a></td><td>Which part of a social app is the card, the letterbox and the column</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 17 minutes</td></tr>
    <!-- Both Ways -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Both Ways</h3>
    <h8>From the post or from the reader</h8></td>
    <td nowrap><code>BW-06</code></td><td><a href="#bw-06">Fan-Out on Write</a></td><td>116 posts a second become 23,100 copies a second</td></tr>
    <tr><td nowrap><code>BW-07</code></td><td><a href="#bw-07">Fan-Out on Read</a></td><td>5,787 opens a second become 1.7 million lookups a second</td></tr>
    <tr><td nowrap><code>BW-08</code></td><td><a href="#bw-08">Which One Is Rarer</a></td><td>One comparison per pair of author and reader decides which way is less work</td></tr>
    <!-- Mixing Them -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Mixing Them</h3>
    <h8>Cards and a poster</h8></td>
    <td nowrap><code>MX-09</code></td><td><a href="#mx-09">Hybrid Fan-Out</a></td><td>Where the line lies between copied and pulled accounts</td></tr>
    <tr><td nowrap><code>MX-10</code></td><td><a href="#mx-10">Sleeping Followers</a></td><td>When to stop copying for somebody who doesn't come back</td></tr>
    <tr><td nowrap><code>MX-11</code></td><td><a href="#mx-11">Reference or Full Copy</a></td><td>Deletes, edits and blocks when 20 million lists hold the post</td></tr>
    <tr><td nowrap><code>MX-12</code></td><td><a href="#mx-12">Beyond Feeds</a></td><td>The same choice in group chats, permissions, database views and old machines</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 21 minutes</td></tr>
    <!-- The Backlog -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>The Backlog</h3>
    <h8>Second by second</h8></td>
    <td nowrap><code>SM-13</code></td><td><a href="#sm-13">Lua, Ana & Rui in Slow Motion</a></td><td>The Monday of the 5,000 invitations, with 20 million copies</td></tr>
    <tr><td nowrap><code>SM-14</code></td><td><a href="#sm-14">Queue Behind a Celebrity</a></td><td>How long everybody waits, and what a second lane changes</td></tr>
    <!-- Bytes and Prices -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Bytes and Prices</h3>
    <h8>What's in a list</h8></td>
    <td nowrap><code>BL-15</code></td><td><a href="#bl-15">Entry, Byte by Byte</a></td><td>Sixteen bytes, the time inside an ID, and two traps in Redis</td></tr>
    <tr><td nowrap><code>BL-16</code></td><td><a href="#bl-16">Price of a Copy</a></td><td>One copy, one prepared list and 300 pulled lists, measured in PostgreSQL</td></tr>
    <tr><td nowrap><code>BL-17</code></td><td><a href="#bl-17">Pull from Memory</a></td><td>300 lists merged in microseconds, and what that means for the choice</td></tr>
    <tr><td nowrap><code>BL-18</code></td><td><a href="#bl-18">Late Copies & Moving Lines</a></td><td>Four ways in which a post gets lost or shown twice, and the rule for each</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>What companies wrote</h8></td>
    <td nowrap><code>RC-19</code></td><td><a href="#rc-19">Twitter, 2012 & 2013</a></td><td>A singer with 31 million followers, and the poster for the few</td></tr>
    <tr><td nowrap><code>RC-20</code></td><td><a href="#rc-20">LinkedIn, 2016</a></td><td>Why the feed of a network for jobs isn't copied at all</td></tr>
    <tr><td nowrap><code>RC-21</code></td><td><a href="#rc-21">Bluesky, 2025</a></td><td>The reader who follows hundreds of thousands, and copies dropped on purpose</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 8 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>Python, 100 lines</h8></td>
    <td nowrap><code>BY-22</code></td><td><a href="#by-22">Feed in Four Steps</a></td><td>Count both ways, meet the backlog, add the poster, delete a post</td></tr>
    <tr><td nowrap><code>BY-23</code></td><td><a href="#by-23">Break It</a></td><td>Whole posts in the boxes, a mark that's too simple, and a line that moves</td></tr>
    <tr><td nowrap><code>BY-24</code></td><td><a href="#by-24">Exercises</a></td><td>From one sum to a list that forgets nothing</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td nowrap><code>RF-25</code></td><td><a href="#rf-25">What People Get Wrong</a></td><td>Nine sentences that sound right</td></tr>
    <tr><td nowrap><code>RF-26</code></td><td><a href="#rf-26">Formulas & Glossary</a></td><td>The sums of this page, and its words</td></tr>
    <tr><td nowrap><code>RF-27</code></td><td><a href="#rf-27">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A small town with letterboxes and one advertising column. No computer needed.

<a id="id-01"></a>
## `ID-01` Twelve Cards & a Poster
<!-- The Idea | A scene | Two ways to tell people something, and who does the walking -->
Ana Moreno had a baby on Sunday. His name is Theo, and on Thursday there's a party for him. Ana writes twelve cards, one for each family that should know. In an ordinary week, twelve people find a card in their letterbox on the same day, and none of them has to do anything for it.

The town has a second way to spread news. On the way to the bakery stands an advertising column.

![A concrete advertising column with a green roof next to a path, covered with old and new posters](./figures/column.jpg)
*Figure 1: One poster here is read by everybody who comes past. The town in the story is invented. Photo: Abraham, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:20231019_Advertising_column_Franciszka%C5%84ska_Katowice.jpg). Scaled down.*

Both ways bring news to people. The difference is who does the work, and when:

- **With cards** the work is done when something happens, once for each reader. Twelve readers, twelve cards.
- **With a poster** the work is done when somebody wants to know. One poster, and everybody walks there and looks.

<a id="id-02"></a>
## `ID-02` Behind 5,000 Invitations
<!-- The Idea |  | How a singer's mail keeps a baby's cards from arriving -->
Lua grew up in this town, and today she's a famous singer. On Saturday she gives a concert here, and 5,000 people in and around the town are her fans. She has an invitation printed for each of them.

The town has one mail carrier, Nilda. She delivers 1,000 cards a day. On an ordinary day about 230 come in, so she's usually done before noon.

![Four pictures. On Monday at nine Lua hands Nilda 5,000 invitations. At five past nine Ana brings twelve cards, which go to the end of the pile. On Tuesday 4,000 of Lua's are left and Rui has no mail. On Thursday 2,000 are left, and nobody comes to Ana's party](./figures/pile.svg)
*Figure 2: Ana did nothing wrong, and Nilda didn't either. Twelve cards wait five days because of somebody else's 5,000.*

Nilda works through her pile in the order in which it came. Lua's cards keep her busy from Monday to Friday. Rui, a friend of Ana's, looks into his letterbox on Tuesday and finds nothing. Around Wednesday noon he gets Lua's invitation. Ana's card comes on Saturday, two days after the party.

And it isn't only Ana. Everybody who brings a card that week stands behind Lua's pile.

<a id="id-03"></a>
## `ID-03` Letterbox, Doors & Column
<!-- The Idea |  | Why the town uses cards for most news and a poster for Lua's -->
Then why not do without cards? Each family could pin its news to its own front door. That's one note per piece of news, whoever wants to read it, and Nilda could stay at home.

Rui knows 30 families, and each of them has news about once a month. If all of it hung on front doors, he'd have to walk past 30 doors every morning.

![Left: Rui walks past thirty houses, and one of them has a note on its door. Right: Rui stands at his letterbox with one card in it](./figures/doors.svg)
*Figure 3: On an average morning one door in 30 has something new. Rui looks far more often than people have news, so cards are less work.*

In a month that's 30 × 30 = 900 looks for 30 pieces of news. With cards it's 30 cards. People *look* much more often than something *happens*, and that's why cards are the better way for most news.

It can also be the other way round. Bento, the baker, changes the list of his cakes eight times a day, and Rui wants cake once a week. If Bento sent a card each time, Rui would get 56 a week and need one. So the list hangs in the bakery's window.

For Lua the town finds a third way. She puts **one poster on the column**. Rui goes to the bakery every morning and passes the column anyway. Usually four posters hang there, and one glance is enough for all of them.

![Nilda brings Ana's card to Rui's letterbox. Rui then passes the column with a large poster of Lua and three others on his way to the bakery](./figures/both.svg)
*Figure 4: The town does both. Cards for the many people with a few readers, a poster for the few people with thousands of readers.*

Now Nilda has only Ana's twelve cards and the ordinary mail in her bag, and all of it is delivered on Monday. Rui's morning is his letterbox and a glance at the column, and he has missed nothing.

<a id="id-04"></a>
## `ID-04` Number 9 & the Wrong Date
<!-- The Idea |  | What copies cost after they've been delivered -->
A card is a copy, and copies have two problems that a poster doesn't have.

![Left: a heap of cards in front of an empty house. Right: twelve cards with the wrong day on them, and below a card that only says "News at No. 4", with an arrow to a door where the right day is written](./figures/nine.svg)
*Figure 5: Left, work for nobody. Right, a mistake that was copied twelve times, and a card that can't be wrong because it only shows the way.*

**Number 9.** Nobody has lived there since March, but Nilda still brings cards. A pile lies in front of the door, and nobody will ever read it. After a few weeks she should stop. If somebody moves in again, they can walk to the doors of their friends once and collect the news.

**The wrong date.** Ana wrote "Friday" on her cards, but the party is on Thursday. Now twelve cards have to be corrected. With a poster it would be one stroke of a pen. There's a trick: a card that says only "News at number 4". The news itself hangs on Ana's door, once. If she corrects it there, it's right for everybody. For that, the reader goes to a few doors, but only to those that really have news.

<a id="id-05"></a>
## `ID-05` From Town to App
<!-- The Idea |  | Which part of a social app is the card, the letterbox and the column -->
A social app has the same problem. The town's things all have a counterpart in it:

![Above, the town: Ana's door, Nilda's pile, Nilda, Rui's letterbox and the column. Below each of them its counterpart in the app: Ana's own list, copies that wait, programs that copy, Rui's list, and Lua's list in every computer](./figures/map.svg)
*Figure 6: Each thing of the town, and below it the part of the app that does the same job.*

Ana puts a photo of Theo into the app. 200 people follow her, which means that they want to see what she posts. When Rui opens the app, he sees one list with the newest photos of everybody whom he follows. That list is his **feed**.

Somewhere, Ana's photo has to get into Rui's feed. Either the app writes it into 200 lists at the moment when she posts, one of them Rui's: that's his letterbox. Or it leaves the photo in Ana's own list, her front door, and collects when Rui looks. Lua's list is the column: each computer that puts feeds together has it at hand. This spreading from one to many is called **fan-out**, like the ribs of a fan that all start at one point.

| Word | In the town | In plain words |
|---|---|---|
| **Post** | the news about Theo | one photo or text that somebody puts into the app |
| **Follower** | a family that gets Ana's cards | somebody who wants to see what a person posts |
| **Feed** | what Rui knows after his morning round | the newest posts of everybody whom one person follows |
| **Copy** | a card in a letterbox | an entry in one follower's list |
| **Fan-out on write** | writing twelve cards | the work is done when somebody posts, once per follower |
| **Fan-out on read** | the walk past 30 doors | the work is done when somebody looks, once per person they follow |
| **Hybrid** | cards from Ana, a poster from Lua | most posts are copied, those of very popular accounts are looked up |
| **Backlog** | Nilda's pile | copies that should have been made already |

**Where the picture stops being true.** Nilda needs a day for 1,000 cards. The app in this page makes 100,000 copies a second. But its Lua has 20 million followers, so she still blocks everybody else, for minutes in place of days. A town has one column, while an app can hang the same poster in each of its computers. And a card in a letterbox is out of Ana's hands. A copy in an app can still be hidden or removed.

**Where you've met it.** An email to twenty people is put into twenty mailboxes: cards. A company's website has its news once, and you go there: a poster. In a group chat the message comes to your phone by itself. In a social app you've probably seen both without noticing. And if you've ever seen the answer to a post before the post itself, you may have met a backlog.

**In one breath**: news can be copied to each reader when it happens, or collected by each reader when they look. Copying is less work for most people, because they look far more often than their friends post. But for somebody with millions of followers the copies take so long that everybody else waits behind them, so apps put those few on a poster that each reader checks when they look.

How many followers are too many, and how do you find out without guessing?

# Level 2: How it works
The town becomes an app called Praça, with 50 million people a day. They write 116 posts a second, and they open their feed 5,787 times a second.

These words come up all the time from here on:

- A **server** is a computer, or a program on it, that answers others over a network. **ms** is a millisecond, a thousandth of a second.
- A **lookup** is one question to a store: "the newest entries of this list, please". To **pull** means to use lookups when somebody opens their feed. To **push** means to copy when somebody posts.
- A **queue** is a list of jobs that nobody has done yet. A **worker** is a program that takes jobs from it.
- The **line** is a number of followers. Accounts below it are pushed, accounts above it are pulled.
- The **peak** is the busiest time of the day. At Praça it has 2.94 times as much traffic as the average.
- An **ID** is the number of a post. Each one is used once. IDs grow with time, so the larger one is the newer post.

![Ana's phone sends a post to the post service, which stores it once and leaves a note in a queue. Copy workers take the note and write into the lists. Rui's phone asks the feed service, which reads Rui's list and the posters in its own memory](./figures/parts.svg)
*Figure 7: The upper half runs when Ana posts, the lower half when Rui looks. They meet in the lists.*

The way of Ana's photo:

1. **Post.** Ana's phone sends the photo to the post service.
2. **Store.** The post is stored once, with its text. It gets an ID.
3. **Note.** A note goes into the queue: "copy this ID to Ana's followers". Ana's phone gets its answer now, and she doesn't wait for the copies.
4. **Copy.** Workers look up her 200 followers and write the ID into each of their lists.
5. **Open.** Rui opens the app. One of the 54 servers of the feed service takes his request.
6. **Read.** It reads the newest IDs from Rui's list, and looks at the posters that lie in its own memory. A poster is the list of one very popular account.
7. **Fill in.** It fetches text and picture addresses for the 20 newest IDs, and sends the page to Rui.

## Reference app
| Parameter | Value | Origin |
|---|---|---|
| People per day | 50 million, each opens the feed 10 times: 5,787 opens/s | set |
| Posts | 10 million a day, 2 each from 5 million people: 116/s | set |
| Followers per post | 200 on average who still use the app, and 100 who don't | set |
| Accounts that one person follows | 300. On an average day 20 of them post, two posts each: 40 new entries a day | set |
| Lua | 20 million followers, 2 posts a day | set |
| Copy workers | together 100,000 copies/s | set |
| Goal | a copied post reaches its last follower within 5 s, also at the peak | set |
| Peak | 2.94 × the average: 68,100 copies/s, 17,000 opens/s | set |
| One entry in a list | 16 bytes: 8 for the post's ID, 8 for its author | set |
| A person's list | the newest 800 entries, stored three times on different servers | set |
| Feed service | 54 servers | set |
| A post with its text and links | 2 KB | set |
| Group chat, for comparison | each member writes 20 messages a day | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude.

<a id="bw-06"></a>
## `BW-06` Fan-Out on Write
<!-- Both Ways | From the post or from the reader | 116 posts a second become 23,100 copies a second -->
Cards for everybody: each post is copied into the list of each follower. When somebody looks, the list is ready.

![Left: Ana's post with arrows to 200 small boxes, 23,200 copies per second in all. Right: 300 small boxes, 20 of them dark, with arrows to Rui, 1.7 million lookups per second in all](./figures/ways.svg)
*Figure 8: The same feed, made at two different moments. On the right, 280 of the 300 lists have nothing new today.*

- **Work**: 116 posts/s × 200 followers = 23,200 copies/s. Without rounding the posts first it's 23,148 (**calc**).
- **A look costs almost nothing.** One lookup, whatever Rui follows. The list is short, sorted and in memory.
- **A post costs as much as its author is popular.** 200 copies for Ana, 20 million for Lua.
- **Space**: 50 million lists × 800 × 16 bytes = 640 GB, and 1.92 TB with three copies of each (**calc**). [Design a News Feed](../../medium-system-problems/design-a-news-feed/README.md) gets by with two, because a lost list can be built again from the posts. That's for lists alone, without a single text.
- **New is only what was copied.** Between the post and the last copy, some followers see it and others don't.

The post is never copied while its author waits. The work goes through a [queue](../../../distributed-systems/messaging-models/message-queues/README.md), so a slow store delays copies and not the button "Post". The post and its note have to be stored *together*. If the program dies between the two, the post exists and nobody is told ([Transactional Outbox](../../../distributed-systems/transaction-protocols/transactional-outbox/README.md)).

<a id="bw-07"></a>
## `BW-07` Fan-Out on Read
<!-- Both Ways |  | 5,787 opens a second become 1.7 million lookups a second -->
Notes on front doors: a post is written once, into its author's own list. Whoever opens their feed asks the lists of everybody they follow, and merges the answers by time.

- **Work**: 5,787 opens/s × 300 lists = 1,736,000 lookups/s, 75 times as many as copies on the other way (**calc**). At the peak it's 5.1 million.
- **A post costs the same for everybody.** One write, for Ana and for Lua. It's visible at once.
- **A look costs as much as the reader follows.** Nobody sends 300 single questions over a network. If the authors' lists are spread over 20 servers, the feed service sends 20 questions at the same time, each with about 15 authors in it.
- **It waits for the slowest answer.** Say 1 answer in 100 is slow. One answer is quick with a chance of 0.99, and all 20 are quick with 0.99²⁰ = 82 %. So 18 % of all opens have to wait for a slow one (**calc**). [Tail Latency](../../../reliability-performance/performance-laws/tail-latency/README.md) is the subject of these few slow answers.
- **Space**: each entry exists once. 10 million posts × 16 bytes = 160 MB a day.
- **Nothing gets old.** There are no copies that have to be corrected, and an account that Rui follows since a minute ago is in his feed at once.

<a id="bw-08"></a>
## `BW-08` Which One Is Rarer
<!-- Both Ways |  | One comparison per pair of author and reader decides which way is less work -->
It's tempting to say "many followers: pull, few followers: push". For the amount of work that's wrong. Look at one pair, an author and one of their followers:

- Pushed, the pair costs one copy for each **post** of the author.
- Pulled, the pair costs one lookup for each **look** of the follower.

So whatever happens *less often* is cheaper. The number of followers isn't in this comparison at all. Twice as many followers mean twice as many copies, and also twice as many lookups.

![Work per day for one follower against the posts per day of the author, both axes in steps of ten. Copies rise along a diagonal. The lookups of Rui, ten a day, are a flat line that crosses it at ten posts. For a reader who looks once a week the flat line lies much lower](./figures/pair.svg)
*Figure 9: Below the crossing copies are less work, above it lookups, if a copy and a lookup cost the same. Source: the reference table.*

| Pair | Copies a day | Lookups a day | Less work |
|---|---:|---:|---|
| the average author whom Rui follows, 40 entries / 300 accounts | 0.13 | 10 | push, 75 times |
| Lua → Rui | 2 | 10 | push, 5 times |
| weather robot, the app's Bento, with a post every ten minutes → Rui | 144 | 10 | pull, 14 times |
| Lua → somebody who looks once a week | 2 | 0.14 | pull, 14 times |

The second row surprises people. Even for Lua, copying is less work than asking her list each time: 40 million copies a day against 200 million lookups. With different costs, the crossing moves: push if posts × cost of a copy is less than looks × cost of a lookup.

This counts one lookup per author and look. If a server answers for 15 authors in one question, pushing one of them saves nothing as long as that server is asked anyway.

A group at Yahoo worked the choice out in 2010, and measured it on a prototype with the follow lists of 200,000 Twitter users [[1]](#r1):

- **A feed with the newest few posts of *each* author**: they prove that deciding pair by pair costs least. In their system it was best to push if the reader looks at least 3 times as often as the author posts. By that rule Lua is still pushed to Rui, who looks 5 times as often.
- **Measured**: with many posts, pushing everything made 47 % more load than pulling everything. With many looks, pulling everything made 23 % more than pushing everything. Deciding per pair was cheaper than both each time. More followers per author meant more load, but changed the decision for no pair.
- **A feed in the order of time**, like Praça's: here their proof decides once per *reader*, all authors pushed or all pulled. It compares the looks with the posts of all authors together, and spreads the cost of a pull over the entries that it brings. Rui's 3,000 lookups a day bring him 40 entries, so most bring nothing. That's why this page counts every lookup.

The number of followers isn't in either rule.

Then why does nobody want to copy Lua's posts 20 million times? For two reasons that aren't about the sum. The copies all come **at one moment**. And her list is **the same for everybody**, so it doesn't have to be fetched from a store each time.

Sources: [[1]](#r1)

<a id="mx-09"></a>
## `MX-09` Hybrid Fan-Out
<!-- Mixing Them | Cards and a poster | Where the line lies between copied and pulled accounts -->
Praça copies what Ana posts, and hangs Lua's list as a poster in every server of the feed service. A new photo of Lua is written to 54 servers and not to 20 million lists. When Rui looks, the server merges his list with the posters of the popular accounts that he follows. The posters are in its own memory, so that takes no trip over the network.

Where does the line go? The goal decides it: the last copy within 5 seconds, also at the peak. Say ordinary posts go first, and a large one gets what they leave. They need 68,100 of the 100,000 copies a second, and 31,900 are left. In 5 seconds that's 160,000 copies (**calc**). Praça takes a round number below it: **100,000 followers**.

```text
$ python3 line.py
exponent 0.870, the middle account has 54 followers, number 10 has 2,697,764
      line  accounts  of all copies  copies/s  lists per open  memory  last copy at the peak  copies/s to servers
      none         0          0.0%     23,148            0.0     0.0 MB               626.09 s                 0.00
 1,000,000        31          9.8%     20,870            2.0     0.4 MB                25.88 s                 0.04
   100,000       441         19.7%     18,587            3.9     5.6 MB                 2.20 s                 0.55
    10,000     6,225         33.6%     15,360            6.7    79.7 MB                 0.18 s                 7.78
     1,000    87,814         53.3%     10,808           10.7 1,124.0 MB                 0.01 s               109.77
```

How to read the row for 100,000, by hand:

- **441 accounts** lie above the line, out of 5 million who post on a day. That's fewer than 1 in 10,000.
- **They cause 19.7 % of all copies.** Without them 18,587 copies/s are left of 23,148.
- **Rui follows 3.9 of them on average**: 19.7 % of the 20 accounts in his feed that post on a day. These are the four posters on the column.
- **The posters are small**: 441 lists × 800 entries × 16 bytes = 5.6 MB in each server.
- **The largest post that's still copied** has its last copy after 2.2 s at the peak.

The table assumes that a few accounts have very many followers and most have few. The account at place k has 20 million / k^0.87 followers. With an exponent of 1, place 10 would have a tenth of place 1. With 0.87 it has a bit more, about a seventh: 20 million / 7.41 = 2.7 million. The one in the middle has 54. The shape of the curve is set, and the exponent 0.87 is the one that makes the average 200. With the numbers of your own accounts the table looks different, and the way to read it stays the same.

Why not put the line at 1,000, if posters are so cheap? Then each server holds 1.1 GB of posters, gets 110 updates a second, and merges about eleven lists for each look. That can work. But each server has to load all of it before it can answer after a restart, and each update that gets lost on one server is a post that some people don't see. The line belongs at the *highest* value that still reaches the goal, and the rest is copied, because copies are the simpler way.

<a id="mx-10"></a>
## `MX-10` Sleeping Followers
<!-- Mixing Them |  | When to stop copying for somebody who doesn't come back -->
Number 9 again. For each 200 followers who still use Praça, 100 haven't opened it for a month. Copying for them as well makes 34,700 copies/s and not 23,148. That's half as many again, for lists that nobody reads. At the peak it would be 102,000 a second, more than the workers can do, and the queue would grow every evening (**calc**).

So the list of a sleeper is deleted, and nothing is copied for them any more. When they come back, the list is **rebuilt**: ask all 300 authors once, merge, store. From then on they get copies again.

When does that pay? A list gets 40 entries a day. Rebuilding it costs 300 lookups. So after 300 / 40 = 7.5 days of absence, a rebuild is less work than all the copies in between (**calc**, if a copy and a lookup cost the same). Praça waits 30 days, because the person who comes back after a week would otherwise wait for the rebuild, and because lists are also memory. Twitter used 30 days too [[2]](#r2).

One thing to watch: if a whole server with lists fails, its sleepers and its active users look the same. Millions of rebuilds then hit the authors' lists at once. That's one reason for the three copies of each list.

Sources: [[2]](#r2)

<a id="mx-11"></a>
## `MX-11` Reference or Full Copy
<!-- Mixing Them |  | Deletes, edits and blocks when 20 million lists hold the post -->
A card can hold the news, or only say where it hangs. In a feed the second way has won almost everywhere: a list holds IDs, and the posts themselves are stored once.

| | Only the ID | The whole post |
|---|---|---|
| Entries for one photo of Ana, three copies of each list | 9.6 KB | 1.2 MB |
| The same for Lua, if she were copied | 960 MB | 120 GB |
| Lua corrects a typo | 1 write | 20 million writes |
| Lua deletes the photo | 1 write, and it's gone for everybody | gone when the last list is clean |
| Rui opens his feed | 1 lookup, and then 20 posts in one or a few questions | 1 lookup |

The price is the last row. Filling in the posts is called **hydration**, and popular posts come from a [cache](../../caching-strategies/cache-aside/README.md), a fast store in memory for what's asked for often.

Deletes, edits and blocks are then questions for the moment of reading:

- **Deleted**: the ID is still in the list, but the post isn't there any more, once it's gone from the cache too. Skip it. Read some more IDs than fit on a page, or the page has gaps.
- **Edited**: nothing to do. The next look shows the new text.
- **Blocked, unfollowed, or made private**: check at reading whether this reader may still see this author. The copy in the list was right when it was made. It's *not a permission*.
- **Cleaning up** the lists can follow later, slowly, or never: after 800 newer entries the ID falls out by itself, on average after 20 days.

<a id="mx-12"></a>
## `MX-12` Beyond Feeds
<!-- Mixing Them |  | The same choice in group chats, permissions, database views and old machines -->
The question is the same wherever one change has many readers.

| Where | The copy | Usual way, and why |
|---|---|---|
| **Group chat** | the message in each member's mailbox | push in small groups, because the message has to reach a phone that isn't looking. Large groups keep one list and push only a signal ([Design a Chat App](../../medium-system-problems/design-a-chat-app/README.md)) |
| **Notifications** | the note on the phone | push. There's no "look" that could pull |
| **Permissions** | a finished list "who may see this document" | depends. Copies make the check fast, but a right that was taken away has to disappear at once |
| **Materialized view** in a database | the stored answer to a question (a query) that's asked often | in the database PostgreSQL the answer is computed again when somebody gives the command `REFRESH`, and until then it may be old [[3]](#r3) |
| **Mastodon**, a network of many separate servers | the post on another server | push, but once per *server*. Their common standard, ActivityPub, allows a "shared inbox": one address for all people of a server [[4]](#r4). Mastodon uses it wherever a server has one, so for 5,000 followers there the post is sent once and not 5,000 times [[15]](#r15) |

The shared inbox is Lua's poster in another form: copy to the few places that many readers pass anyway. The server that receives the post then has the same choice again. Mastodon copies it into the feeds of its own followers, but only for people who were active in the last 7 days, unless the operator sets another number [[16]](#r16).

**Watch the size of the group.** Push into a group is safe as long as the group is small, and then somebody raises the limit. With 20 messages a day from each member, a group of 50 needs 49,000 copies a day. A group of 5,000 needs 500 million (**calc**, exercise 3). 100 times as many members are 10,000 times as many copies, because there are more writers *and* more readers. So the limit belongs into the design with its reason, and next to it the way that larger groups take.

That way starts from the fact that waking a phone and copying a message are two jobs. A large group stores each message once, in the group's list, and pushes only a small signal: "look now". One signal has to stand for *many* messages, or 500 million signals take the place of 500 million copies. A phone that hasn't looked since the last signal needs no second one. Each member's app remembers how far it has read. The finished design of the [Chat App](../../medium-system-problems/design-a-chat-app/README.md) copies a small pointer for each member up to 1,024 members, and keeps one list for a group of 100,000.

```mermaid
flowchart TB
    A["One change,<br/>many readers"] --> B{"Must it reach people<br/>who aren't looking?"}
    B -- yes --> S["Push, at least<br/>a signal"]
    S --> D
    B -- no --> C{"Is a look rarer<br/>than a change?"}
    C -- yes --> R["Pull"]
    C -- no --> D{"Can one change<br/>or one group<br/>block the queue?"}
    D -- no --> P["Push a copy<br/>to each reader"]
    D -- yes --> H["Hybrid: store the few<br/>huge ones once and pull,<br/>copy the rest"]
```
*Figure 10: Three questions, in this order. If each reader needs an order of their own, computed at the moment of looking, that's another reason for pull.*

Sources: [[3]](#r3)[[4]](#r4)[[15]](#r15)[[16]](#r16)

All of this is arithmetic with rates. What does the week of the 5,000 invitations look like in seconds, what's inside an entry, and what does a lookup really cost?

# Level 3: Under the hood
Nilda's week again, in seconds. Then the bytes of an entry, two measurements, the cases in which copies arrive in the wrong order, and three companies that chose differently.

For the measurements and models of this level:

| Parameter | Value | Origin |
|---|---|---|
| Copy workers in the model | 10. Each sends 100 copies at once and has the answer after 10 ms, so 100,000 copies/s together | set |
| Computer of all measurements | Apple M1 Max, macOS, Apple clang 21, PostgreSQL 17 | |
| PostgreSQL settings | `shared_buffers` 1 GB, `max_wal_size` 8 GB, all else default. All data in memory | |

<a id="sm-13"></a>
## `SM-13` Lua, Ana & Rui in Slow Motion
<!-- The Backlog | Second by second | The Monday of the 5,000 invitations, with 20 million copies -->
Lua posts a photo of her stage. One second later Ana posts Theo. Rui follows both. One day in the town is 40 seconds here: Lua's cards keep Nilda busy for 5 days, and Lua's copies keep the workers busy for 200 seconds.

![Slow motion in nine steps. With one line Rui sees nothing after 40 seconds, Lua's photo after 100 and Ana's after 200. With a poster, Ana's copies are made after a hundredth of a second, and at second 40 Rui sees both](./figures/slow.svg)
*Figure 11: The first five steps push everything through one line. The last four are the same minute with Lua's photo on a poster. Times from `backlog.py`, Rui's place in Lua's list is set to the middle.*

| Second | All copied, one line | In the town |
|---:|---|---|
| 0 | Lua posts, 20,000,000 copies go into the queue | Monday, 9:00 |
| 1 | Ana posts. 19.9 million copies are still in front of her 200 | Monday, 9:05 |
| 40 | Rui looks and sees neither photo | Tuesday |
| 100 | the workers are in the middle of Lua's list, Rui gets his copy | Wednesday noon |
| 200.0 | Lua's last copy | Friday evening |
| 200.2 | Ana's copies, 199 seconds after her post | Saturday |

| Second | Lua on a poster |
|---:|---|
| 0.01 | Lua's photo is on 54 servers |
| 1 | Ana posts, the queue is nearly empty |
| 1.01 | Ana's 200 copies are made |
| 40 | Rui looks: his list has Ana's photo, the poster has Lua's |

With pure fan-out on read there's nothing to wait for either. Both photos are written once, and at second 40 Rui's look asks 300 lists and finds both. The work that nobody did for Ana and Lua is done 5,787 times a second for everybody who looks.

<a id="sm-14"></a>
## `SM-14` Queue Behind a Celebrity
<!-- The Backlog |  | How long everybody waits, and what a second lane changes -->
Ana is one of many. In the 200 seconds after Lua's post, about 23,000 other posts are written, and all of them stand behind her.

![Waiting time of an ordinary post against the second in which it's written. With one line it starts at 200 seconds and falls to zero at 260 seconds on an average day, and at 626 seconds at the peak. With two lanes it stays near zero](./figures/behind.svg)
*Figure 12: One photo delays all posts of the next four minutes, at the peak of the next ten. Computed by `backlog.py`.*

By hand: the workers make 100,000 copies/s, and ordinary posts bring 23,148 new ones each second. So the pile shrinks by 76,852 a second, and 20,000,000 / 76,852 = 260 s. At the peak only 31,944 a second are left, and it takes 626 s (**calc**). [Little's Law](../../../reliability-performance/performance-laws/littles-law/README.md) and [queues](../../../distributed-systems/messaging-models/message-queues/README.md) tell the general story.

```text
$ python3 backlog.py
ordinary posts go first, a large one gets what they leave
until the last follower has it   nothing else to do   average day   at the peak
        10,000 followers                0.100 s        0.130 s       0.313 s
       100,000 followers                1.000 s        1.301 s       3.130 s
     1,000,000 followers               10.000 s       13.012 s      31.304 s
    20,000,000 followers              200.000 s      260.241 s     626.087 s

Lua posts at 0 s, Ana one second later, on an average day
one line   Ana's last copy  200.240 s   Lua's last copy  200.0000 s   posts that wait over 1 s: 29,970
two lanes  Ana's last copy    1.020 s   Lua's last copy  260.2400 s   posts that wait over 1 s: 0
poster     Ana's last copy    1.012 s   Lua's last copy    0.0100 s   posts that wait over 1 s: 0

the line of posts is gone after 260 s on an average day, 626 s at the peak
```

The three modes at the bottom are three designs:

| Design | Ana's 200 followers | Lua's 20 million followers | What's left |
|---|---|---|---|
| One line | wait 199 s | the last one waits 200 s | |
| Two lanes: ordinary posts go first | 0.02 s | the last one waits 260 s | the same number of copies. At the peak hers take over ten minutes |
| Poster | 0.01 s | 0.01 s, on their next look | a merge with every look |

Two lanes are cheap, and they save Ana. They don't save Lua's fans. Some have the photo at once, others four minutes later, and they talk to each other in the meantime. Only the poster fixes that too.

The upper table of the output and the next figure are for the second design. In one line a large post doesn't wait for the ordinary ones, they wait for it: Lua's last copy is made after 200 s even at the peak, and everybody else pays.

![Seconds until the last copy against the number of followers, both axes in steps of ten. At the peak the line crosses the goal of five seconds between 100,000 and one million followers. Lua's 20 million need 626 seconds](./figures/time.svg)
*Figure 13: Ten times as many followers need ten times as long, here with ordinary posts going first. The line for popular accounts belongs left of the point where this curve crosses the goal. Computed by `backlog.py`.*

At 100,000 followers this curve says 3.1 s, and the table of the hybrid said 2.2 s. The difference is the hybrid itself: with the 441 largest accounts on posters, fewer ordinary copies are in the way.

**What to watch in production**: the *age* of the oldest copy that isn't made yet, for small and large accounts apart. The length of the queue says little: 200,000 waiting copies are 2 seconds here. And the average delay hides Lua completely.

<a id="bl-15"></a>
## `BL-15` Entry, Byte by Byte
<!-- Bytes and Prices | What's in a list | Sixteen bytes, the time inside an ID, and two traps in Redis -->
One entry in Rui's list is 16 bytes long: which post, and whose. The author is in there so that a block or an unfollow can be checked without fetching the post.

![An entry of 16 bytes: post number and author. The post number taken apart: 42 bits for the milliseconds since 2020, of which the first is always zero, 10 for the machine, 12 for a count](./figures/entry.svg)
*Figure 14: Sorting by post number is sorting by time, because the time stands in front. Values printed by `entry.py`.*

```text
$ python3 entry.py
Lua's photo 922775401267269635 = 0c ce 5b 56 a0 01 10 03
Ana's photo 922775405461524480 = 0c ce 5b 57 9a 00 50 00
Ana's, taken apart: 2026-12-21 09:00:01+00:00 | machine 5 | post 0 of that millisecond
entry in Rui's list: 0c ce 5b 57 9a 00 50 00 00 00 00 00 00 00 12 67 = 16 bytes
Ana: 200 entries x 16 bytes x 3 copies of each list = 9.6 KB, as whole posts 1.2 MB
Lua: 20,000,000 entries x 16 bytes x 3 copies of each list = 960 MB, as whole posts 120 GB
one second is 4,194,304,000 in such a number
b'*4\r\n$4\r\nZADD\r\n$8\r\nlist:rui\r\n$12\r\n220006801000\r\n$16\r\n\x0c\xce[W\x9a\x00P\x00\x00\x00\x00\x00\x00\x00\x12g\r\n'
as floating point numbers, two posts of one machine and millisecond are the same: True (922775405461524480 -> 922775405461524480)
Bluesky's 3n5bsz26p2h22 was made at 2026-12-22 19:47:19.726093+00:00
```

- **The ID holds the time.** The layout is Twitter's Snowflake: 41 bits of milliseconds, 10 for the machine, 12 for a count, and a zero in front [[5]](#r5). So the list needs no time field, and lists from many servers can be merged by ID alone. [Unique ID Generation](../../../distributed-systems/coordination-services/unique-id-generation/README.md) owns the details.
- **Lua's entries would be 320 MB** for one photo, 960 MB with the three copies of each list, and 120 GB if the post were copied whole.
- **The command for Redis** is the line that begins with `*4`: four parts, each with its length. Redis keeps such a *sorted set* in the order of a score.
- **First trap: the score is a floating point number.** It has 53 exact bits, and the ID needs 60. Two posts that one machine makes in the same millisecond can get the same score, as the program shows. So the milliseconds are the score, and the whole entry of 16 bytes is the member. If scores are equal, Redis sorts by the bytes of the member [[6]](#r6). The ID stands first in them, so the order is right.
- **Second trap: 16 bytes aren't 16 bytes.** Redis packs a sorted set tightly only up to 128 entries by default (`zset-max-listpack-entries`) [[7]](#r7). A list of 800 is kept as linked nodes and a hash table, several times as large. Measure it with `MEMORY USAGE` before you order servers.

The last line of the output is a real one. The status account of Bluesky wrote on 22 December 2026. This is part of the answer of the public interface, shortened where `...` stands [[8]](#r8). It was asked for the account bsky.app, which reposted the message 101 seconds later. That's the time in `cursor`:

```json
{"feed": [{"post": {
    "uri": "at://did:plc:4dtbz2ivhp5app3sbntcccxc/app.bsky.feed.post/3n5bsz26p2h22",
    "author": {"handle": "status.bsky.app", ...},
    "record": {"$type": "app.bsky.feed.post", "createdAt": "2026-12-22T19:47:19Z",
               "text": "We are upgrading servers to install holiday cheer. ...", ...},
    "replyCount": 26, "repostCount": 95, "likeCount": 785, ...}, ...}],
 "cursor": "2026-12-22T19:49:00.744Z"}
```

The `uri` is all that a list has to hold. Its last part is an ID with the time in it, in microseconds [[9]](#r9), and it says 19:47:19.726. Everything else is hydration: the name, the text, and numbers that change every minute. Nobody would want to correct those in a million copies.

Sources: [[5]](#r5)[[6]](#r6)[[7]](#r7)[[8]](#r8)[[9]](#r9)

<a id="bl-16"></a>
## `BL-16` Price of a Copy
<!-- Bytes and Prices |  | One copy, one prepared list and 300 pulled lists, measured in PostgreSQL -->
Level 2 pretended that a copy and a lookup cost the same. Is that true? PostgreSQL can answer for one ordinary database. The test has 2 million list entries for 20,000 readers and 900,000 posts of 45,000 authors. The expectation: a prepared list needs about 4 pages, and 300 pulled lists about 3 pages each.

```text
$ python3 pg.py
one entry: 44 bytes in the table + 45 in the index = 89
prepared list:        7 us,     4 pages
301 lists pulled:    838 us,   927 pages = 2.8 us per list
200 copies, committed: 509 us = 2.5 us per copy
```

- **A look at a prepared list** touches 4 pages of 8 KB. A pulled feed touches 927, and takes over a hundred times as long.
- **One copy costs about as much as one lookup**: 2.5 µs against 2.8 µs. So here the simple rule holds: the rarer one wins. Each time is the fastest of several rounds, and four runs of the program gave 2.8 to 3.0 µs for a lookup and 2.4 to 2.8 µs for a copy. This is with all data in memory. If the authors' lists were on a disk, 300 lookups would be hundreds of reads from it.
- **An entry takes 89 bytes, not 16.** The row has a header of 24 bytes, and the index holds both columns again.
- **1.7 million lookups a second sound worse than they are.** At this price they keep about 5 processor cores busy on average and 14 at the peak, against less than a tenth of a core for the copies (**calc**: rate × time). That's a rough lower limit, without network, copies on other servers and growth. One look costs about a millisecond of work in all, but nobody waits for that long: spread over 20 servers, each does about 15 × 2.8 = 42 µs of it, side by side. The reader waits for the network and for the slowest of the 20.

<a id="bl-17"></a>
## `BL-17` Pull from Memory
<!-- Bytes and Prices |  | 300 lists merged in microseconds, and what that means for the choice -->
There's a faster way to pull. All posts of Praça from the last 30 days, as entries of 16 bytes, are 300 million × 16 = 4.8 GB (**calc**). That fits into the memory of one server. So keep the authors' lists in the memory of the program that merges them, and one look needs no trip to a store at all.

`merge.c` does that for 5 million authors with their newest 16 IDs each. Reading one place in memory at random takes about 100 ns here, and the processor waits for several at the same time. So 300 lists should take well under 30 µs.

```text
$ python3 merge.py
one prepared list of 20:  0.051 us
lists merged   us per open   opens/s on one core
           1          0.18               5509035
          10          1.79                557468
          30          3.82                261906
         100          3.29                303660
         300          4.35                229951
        1000          8.37                119497
        3000         19.02                 52576
```

![Microseconds per look against the number of lists merged. 300 lists take about 4 microseconds, 3,000 about 19](./figures/merge.svg)
*Figure 15: Merging Rui's 300 lists takes microseconds if they lie in memory. Measured with `merge.c` on one core of an Apple M1 Max.*

Between 30 and 300 lists the time hardly grows. The first lists fill the page of 20, and that means sorting. After that, most lists are finished with one comparison: their newest post is older than the oldest on the page. That 30 lists take a little longer than 100 came out in every run. The number of steps doesn't explain it, so the cause is open.

One core could answer all of Praça's 17,000 looks at the peak, if this were everything. It isn't. Fetching the posts, checking blocks and above all **ranking** cost far more. But it explains two things:

- **Why posters are nearly free.** In this test ten lists take about 1.6 µs more than one. So four more lists from the server's own memory add less than a microsecond.
- **Why some of the largest feeds pull.** Facebook described its feed in 2015 like this: usually 20 "leaf" servers together hold the recent actions of all users in memory, and an aggregator asks them, ranks and filters [[10]](#r10). If the order of a feed is computed for each look, a list that was sorted hours ago helps less.

So "pull is slow" is a statement about lookups that travel over a network or read a disk. The choice depends on where the authors' lists lie.

A machine from 1867 shows the other end. Before it, prices from the New York Stock Exchange went to the brokers by mail or messenger. The stock ticker then printed each trade in the brokers' offices [[11]](#r11). The one in the photo is Edison's, who improved the machine in 1869.

![An old brass machine with gears on a round base, with a large wheel of paper tape on top](./figures/ticker.jpg)
*Figure 16: Fan-out on write in brass. Each office has its own copy on paper tape, whether somebody reads it or not. Look at the wheel: the list grows until the paper ends. Photo: H. Zimmer, [CC BY 3.0](https://creativecommons.org/licenses/by/3.0), [source](https://commons.wikimedia.org/wiki/File:Edison_Stock_Telegraph_Ticker.jpg). Scaled down.*

Sources: [[10]](#r10)[[11]](#r11)

<a id="bl-18"></a>
## `BL-18` Late Copies & Moving Lines
<!-- Bytes and Prices |  | Four ways in which a post gets lost or shown twice, and the rule for each -->
Copies are made by many workers, and they don't finish in the order in which the posts were written. Lists sort by ID, so the *order* in a list is right in the end. The trouble is what happened in between.

**1. The late copy.** Rui looks and sees Lua's post 3. Then Ana's older post 2 arrives, late, and is sorted in below it. Rui's app asks for "everything newer than 3" and gets nothing.

![Two states of Rui's list. At second 40 it has Lua's post 3 on top. At second 240 Ana's post 2 has been sorted in below it, under the mark "seen already"](./figures/late.svg)
*Figure 17: Ana's photo is in the list, and Rui never sees it unless he scrolls down.*

The rule: a mark for "seen up to here" follows the *arrival*, not the ID of the post. Give each list a counter, and store its value with the entry. Only one of the list's three copies hands out the numbers, or the mark from one server is wrong on the next. Posts on a poster never arrive in Rui's list, so the hybrid needs a second mark: the newest ID seen on each poster. That one is safe, because a poster has one author, whose posts are put up in order. Or load the first page whole each time, and let the app mark what it hasn't shown yet.

**2. The account that crosses the line.** Lua loses followers and falls below the line. From now on she's pushed, and her poster is taken down. Her posts from before were never copied, so they disappear from every feed. The rule: the way belongs to the *post*, not to the account. Write down with each post whether it was copied. Keep the poster until its last post is older than a list reaches back. And use two lines, for example up at 100,000 and down at 80,000, so that nobody jumps to and fro.

**3. The same post twice.** For a while a post can be in a list and on a poster. Or a worker dies after half of its 100 copies, and the next one makes all 100 again. The rule: an ID is in a list at most once, and merging removes doubles. A sorted set or a primary key does the first part by itself.

**4. The reply before the post.** Ana answers Lua, and Rui sees the answer first, because Lua's post is still being copied. Twitter's engineers met this all the time [[2]](#r2). The rule: a reply carries the ID of its parent, and hydration fetches the parent if it's missing.

New followers are the harmless case. Rui follows Ana while her post is being copied, and she may or may not reach his list. So on "follow", her newest posts are merged into his list once.

Sources: [[2]](#r2)

<a id="rc-19"></a>
## `RC-19` Twitter, 2012 & 2013
<!-- Real Cases | What companies wrote | A singer with 31 million followers, and the poster for the few -->
**What people saw.** Under a tweet of a star there were answers, but the tweet itself was missing. It could take up to 5 minutes until a tweet of Lady Gaga had reached all of her 31 million followers [[2]](#r2).

**What happened inside.** These numbers are from a written summary of a talk by Raffi Krikorian, then vice president of engineering. The summary appeared in July 2013, and it isn't his own text.

- Each tweet was copied into the lists of its followers, in memory, in Redis, three times. An entry was the tweet's ID, the author's ID and 4 bytes of marks. A list had at most 800 entries.
- Only people who had logged in within 30 days had a list. For others it was rebuilt from disk when they came back.
- 300,000 looks a second stood against 6,000 writes. About 300,000 copies a second were delivered, and 30 billion a day. The two don't quite fit: 30 billion a day are 347,000 a second (**calc**).
- One million followers were reached in 3.5 s in the middle case.

**The cause**, as this page reads the numbers: at the pace of 3.5 s per million, 31 million followers take 31 × 3.5 = 109 s (**calc**, if the time grows evenly). The goal was 5 seconds, so at this pace a star misses it even in the middle case. The 5 minutes stand in the summary as what the slowest 1 % could take. 300,000 a second isn't a limit in this sum: it's what was delivered on average, and how much the system *could* deliver isn't said.

**What was changed.** The summary describes the change as under way: very popular accounts aren't copied any more, and their tweets are merged in when somebody looks. It says that this saves "10s of percents" of the computing.

**What came later.** In 2023 Twitter wrote that it had "recently stopped using Fanout Service", the 12-year-old service that filled a cache of tweets for each user [[14]](#r14). The article gives no reason.

**In the town**: Twitter had one very fast Nilda, and moved the singers to the column.

Sources: [[2]](#r2)

<a id="rc-20"></a>
## `RC-20` LinkedIn, 2016
<!-- Real Cases |  | Why the feed of a network for jobs isn't copied at all -->
**What people saw.** The report tells of no outage. LinkedIn's feed ran on a search system called Sensei, which cost more and more to operate and didn't keep up with the growth: from 200 million to more than 400 million members in three years. The engineers looked for a new base, and compared both ways [[12]](#r12).

**What they found.** With copies, their data was 62 times as large as without. And their feed is ordered by relevance, not by time. A copied list has to be stored in the order of *one* formula. Trying another formula on some of the members would mean writing their lists again.

**What they built.** FollowFeed keeps one list per author and kind of content, spread over 720 partitions, with RocksDB as its store. A broker asks the servers that hold the authors, they score the posts there, and the broker merges. Compared with Sensei, the time of the slowest 1 % of queries fell to a fifth, with half of the servers and 20 times as much data in the index.

**What to take from it.** The comparison with Sensei doesn't prove that pull is faster than push: Sensei collected at reading time too. What decided was space and the freedom to rank. How much of the 62 comes from the number of followers, and how much from the size of a record, isn't in the text.

**In the town**: everybody wants their letters sorted by another taste, and the taste changes every week. Then it's better to leave the news on the doors and to have fast walkers.

Sources: [[12]](#r12)

<a id="rc-21"></a>
## `RC-21` Bluesky, 2025
<!-- Real Cases |  | The reader who follows hundreds of thousands, and copies dropped on purpose -->
**What people saw.** For large accounts it could take 5 to 10 minutes until a post had reached everybody [[13]](#r13).

**What happened inside.** Bluesky pushes. One of its engineers, Jaz, did the sum for an account with 2 million followers. A copy takes 600 µs on average, so one after the other that's 20 minutes. With 1,000 at a time it's 1.2 seconds. In the worst case it's much longer. The copies go out in pages of 10,000, and the next page starts when the last copy of this one is done. 1 copy in 100 could take 15 ms or more, so a page has about 100 slow ones. The copies run in 1,000 lanes side by side, and with bad luck all 100 slow ones fall into the same lane, one after another: 100 × 15 ms = 1.5 s. 2 million followers are 200 pages, and 200 × 1.5 s = 5 minutes.

**The cause was at the other end.** Some users followed *hundreds of thousands* of accounts. Their lists were written to and trimmed all the time. Tens of thousands of other people's lists live on the same part of the database, a **shard**, and all of those became slow too. The database has hundreds of shards and a page has 10,000 copies, so nearly every page meets the slow ones.

**What was changed.** Above a limit, copies are dropped at random. With a limit of 2,000, somebody who follows 4,000 accounts gets half of the copies, and with 8,000 a quarter.

![Writes into one user's list, counted in accounts, against the number of accounts that the user follows. Up to 2,000 the line rises, then it stays flat. Without dropping it would go on rising](./figures/lossy.svg)
*Figure 18: The height is how much is written into one user's list. From 2,000 followed accounts on it stays the same, however many are added. Source: the formula in the article, min(2,000 / follows, 1) [[13]](#r13).*

Afterwards the time that 99 of 100 posts stay below was over 96 % shorter, and jobs that had taken 5 to 10 minutes took under 10 seconds. The post calls its limit of 2,000 an example. Which value runs in production isn't said there.

**What to take from it.** Everybody watches the author with millions of followers. A reader who follows too many is the same problem from the other side. And nobody reads a feed in which hundreds of posts arrive every second, so losing some of them costs nothing that a person would notice. Most apps set an upper limit for follows instead.

**In the town**: one man asks 100,000 families for cards. Nilda spends her mornings at his door, and his whole street gets its mail late.

Sources: [[13]](#r13)

# Build your own
A feed for 20,000 people in four steps, with nothing but Python 3.9 and its standard library. Lua has 20,000 followers here and not 20 million. Time is counted in **ticks**: one round of the loop, in which the workers make 100 copies. So Lua's post takes 200 ticks, as it takes 200 seconds at Praça. Save each program under the name in its first line, all in one folder, because each step uses the one before it.

<a id="by-22"></a>
## `BY-22` Feed in Four Steps
<!-- Build Your Own | Python, 100 lines | Count both ways, meet the backlog, add the poster, delete a post -->
**Step 1: both ways, and a counter.** `door` is what somebody has written, `box` is what was copied for somebody.

```python
# Step 1: one post, two ways to its readers. Count the work of both. Run: python3 step1.py
import random
random.seed(15)
PEOPLE, FOLLOWS = 20_000, 30
follows = {p: random.sample(range(PEOPLE), FOLLOWS) for p in range(PEOPLE)}   # whom p follows
followers = {p: [] for p in range(PEOPLE)}                                    # the same, the other way round
for p in range(PEOPLE):
    for author in follows[p]: followers[author].append(p)
door = {p: [] for p in range(PEOPLE)}      # what p has written, newest last
box = {p: [] for p in range(PEOPLE)}       # what was copied for p to read, newest last
work = {"copies": 0, "lookups": 0}

def post(author, number):                  # fan-out on write: the author's side does the work
    door[author].append(number)
    for p in followers[author]: box[p].append(number); work["copies"] += 1

def read_box(p): return sorted(box[p], reverse=True)[:20]

def read_doors(p):                         # fan-out on read: the reader's side does the work
    found = []
    for author in follows[p]: found += door[author][-20:]; work["lookups"] += 1
    return sorted(found, reverse=True)[:20]

if __name__ == "__main__":                 # one day: 4,000 posts, and everybody looks 10 times
    for number in range(4_000): post(random.randrange(PEOPLE), number)
    for p in range(500): assert read_box(p) == read_doors(p)
    print("both ways show the same feed, newest first:", read_box(7)[:5])
    looked, looks = 500, PEOPLE * 10
    print(f"on write: {work['copies']:>9,} copies for 4,000 posts")
    print(f"on read:  {work['lookups'] // looked * looks:>9,} lookups for {looks:,} looks")
```

```text
$ python3 step1.py
both ways show the same feed, newest first: [1790, 1527, 822, 811]
on write:   119,980 copies for 4,000 posts
on read:  6,000,000 lookups for 200,000 looks
```

The same feed twice, with 50 times as much work on the second way. By hand: on that day each person posts 0.2 times and looks 10 times, and 10 / 0.2 = 50. Praça has 75, because people there follow 300 accounts but posts reach only 200 followers: 50 × 300 / 200.

**Step 2: fame and time.** Now a few people are very popular, and copies wait in a queue. `fame` holds running sums (`accumulate`), and `random.choices` uses them to pick a famous person more often than others. `deque` is a list that's quick at both ends.

```python
# Step 2: a few people are famous, and copies take time. 100 copies per tick. Run: python3 step2.py
from step1 import *
from collections import deque
from itertools import accumulate
LUA = 0
fame = list(accumulate((rank + 1) ** -0.87 for rank in range(PEOPLE)))        # person 1 is less famous than person 0 ...
for p in range(PEOPLE):
    follows[p] = list({LUA, *random.choices(range(PEOPLE), cum_weights=fame, k=FOLLOWS)})
    followers[p] = []
for p in range(PEOPLE):
    for author in follows[p]: followers[author].append(p)
ANA, RUI = next((a, r) for a in range(PEOPLE) if len(followers[a]) == 12 for r in followers[a] if 9_950 < r < 10_050)
queue = deque()                            # copies that nobody has made yet: (whose box, which post)

def post(author, number):
    door[author].append(number)
    queue.extend((p, number) for p in followers[author])

def tick():
    for _ in range(min(100, len(queue))):
        p, number = queue.popleft(); box[p].append(number)

def run(post, read):
    names = {1: "Lua's photo", 2: "Ana's photo"}
    post(LUA, 1); post(ANA, 2)             # Lua a moment earlier
    print(f"Lua has {len(followers[LUA]):,} followers, Ana {len(followers[ANA])}. Copies to make: {len(queue):,}")
    for now in range(1, 251):
        tick()
        if now in (40, 120, 240): print(f"tick {now:3}: Rui looks and sees", [names[n] for n in read(RUI)] or "nothing new")

if __name__ == "__main__": run(post, read_box)
```

```text
$ python3 step2.py
Lua has 20,000 followers, Ana 12. Copies to make: 20,012
tick  40: Rui looks and sees nothing new
tick 120: Rui looks and sees ["Lua's photo"]
tick 240: Rui looks and sees ["Ana's photo", "Lua's photo"]
```

That's the slow motion: at 40 nothing, at 120 Lua, at 240 both.

**Step 3: the poster.** Two functions change. `post` doesn't copy the famous, and `read` merges their doors into the box.

```python
# Step 3: a poster for the famous. Above the line nobody copies, the reader looks. Run: python3 step3.py
from step2 import *
LINE = 1_000

def post(author, number):
    door[author].append(number)
    if len(followers[author]) < LINE: queue.extend((p, number) for p in followers[author])

def read(p):                               # the box, and the doors of the famous whom p follows
    found = set(box[p])                    # a set: whatever is in both places counts once
    for author in follows[p]:
        if len(followers[author]) >= LINE: found.update(door[author][-20:])
    return sorted(found, reverse=True)[:20]

def table():                               # everybody posts twice a day and looks ten times
    print("\n     line  famous  copies a day  extra looks a day  slowest post")
    for line in (PEOPLE + 1, 10_000, 3_000, 1_000, 300):
        big = [len(f) for f in followers.values() if len(f) >= line]
        small = [len(f) for f in followers.values() if len(f) < line]
        print(f"{line:9,}{len(big):8}{2 * sum(small):14,}{10 * sum(big):19,}{max(small) / 100:8.0f} ticks")

if __name__ == "__main__": run(post, read); table()
```

```text
$ python3 step3.py
Lua has 20,000 followers, Ana 12. Copies to make: 12
tick  40: Rui looks and sees ["Ana's photo", "Lua's photo"]
tick 120: Rui looks and sees ["Ana's photo", "Lua's photo"]
tick 240: Rui looks and sees ["Ana's photo", "Lua's photo"]

     line  famous  copies a day  extra looks a day  slowest post
   20,001       0     1,146,850                  0     200 ticks
   10,000       2     1,084,866            309,920      87 ticks
    3,000      12       985,194            808,280      30 ticks
    1,000      45       876,890          1,349,800      10 ticks
      300     191       729,938          2,084,560       3 ticks
```

Rui sees both photos at tick 40, and there were 12 copies to make in place of 20,012. The table is the honest part. If everybody posts twice and looks ten times a day, each line *adds* work: at 10,000 the program saves 61,984 copies and pays with 309,920 lookups, five times as many. What it buys is the last column. The lookups must be cheap ones, in the server's own memory, or the trade is a bad one.

**Step 4: only numbers in the box.** The text lives in one place, and rights are checked at the end.

```python
# Step 4: the box holds only numbers. Text, deletes and blocks are looked up at the end. Run: python3 step4.py
from step3 import *
text = {}                                  # the one place where a post really lives
blocked = set()                            # (author, reader)

def publish(author, number, words): text[number] = (author, words); post(author, number)

def feed(p, size=3):
    page = []
    for number in read(p):                 # up to 20 numbers for a page of 3: some may be gone
        if number not in text: continue
        author, words = text[number]
        if author in follows[p] and (author, p) not in blocked: page.append(words)
        if len(page) == size: break
    return page

if __name__ == "__main__":
    publish(LUA, 1, "concert on Saturday")
    publish(ANA, 2, "Theo is here! Party on Friday")
    tick()
    print("Rui sees      ", feed(RUI))
    text[2] = (ANA, "Theo is here! Party on Thursday"); print("corrected     ", feed(RUI), " writes: 1")
    del text[1];                                        print("Lua deletes   ", feed(RUI), " writes: 1")
    blocked.add((ANA, RUI));                            print("Ana blocks Rui", feed(RUI), " writes: 1")
    print("still in Rui's box:", box[RUI])
```

```text
$ python3 step4.py
Rui sees       ['Theo is here! Party on Friday', 'concert on Saturday']
corrected      ['Theo is here! Party on Thursday', 'concert on Saturday']  writes: 1
Lua deletes    ['Theo is here! Party on Thursday']  writes: 1
Ana blocks Rui []  writes: 1
still in Rui's box: [2]
```

Three changes, one write each. The 2 is still in Rui's box, and it doesn't matter.

<a id="by-23"></a>
## `BY-23` Break It
<!-- Build Your Own |  | Whole posts in the boxes, a mark that's too simple, and a line that moves -->
```python
# Break it. Run: python3 break.py copies   or   late   or   line
import sys
from step3 import *
import step2, step3

def copies():                              # the box holds whole posts, and Lua's sits in every box
    for p in followers[LUA]: box[p].append("concert on Saturday")
    print(f"Lua deletes her post: {len(followers[LUA]):,} boxes to clean, 100 per tick")
    for now, p in enumerate(followers[LUA]):
        if now % 100 == 0 and now // 100 in (0, 50, 150): print(f"tick {now // 100:3}: Rui's box:", box[RUI])
        box[p].remove("concert on Saturday")

def late():                                # Rui's app asks "what's newer than the last number I've seen?"
    step2.post(LUA, 1); step2.post(ANA, 2); step2.post(LUA, 3)
    queue.remove((RUI, 3)); queue.appendleft((RUI, 3))                        # another worker was quicker with number 3
    seen = 0
    for now in range(1, 451):
        tick()
        if now in (40, 240, 440):
            new = [n for n in read_box(RUI) if n > seen]; seen = max(new + [seen])
            print(f"tick {now:3}: newer than before: {new}   in his box: {read_box(RUI)}")

def line():                                # Lua loses followers and falls below the line
    post(LUA, 1); print("Lua above the line, Rui sees", read(RUI))
    step3.LINE = PEOPLE + 1                # from now on she's copied like everybody else
    print("Lua below the line, Rui sees", read(RUI))
    post(LUA, 2)
    while queue: tick()
    print("after her next post, Rui sees", read(RUI))

{"copies": copies, "late": late, "line": line}[sys.argv[1]]()
```

**Whole posts in the boxes.** Lua deletes a post, and each box has to be cleaned.

```text
$ python3 break.py copies
Lua deletes her post: 20,000 boxes to clean, 100 per tick
tick   0: Rui's box: ['concert on Saturday']
tick  50: Rui's box: ['concert on Saturday']
tick 150: Rui's box: []
```

Fifty ticks after the delete, Rui still reads it. If it was a photo that nobody should see, that's the worst bug on this page. With numbers in the boxes it's one write.

**A mark that's too simple.** One copy of Lua's post 3 overtakes the queue, because another worker was quicker.

```text
$ python3 break.py late
tick  40: newer than before: [3]   in his box: [3]
tick 240: newer than before: []   in his box: [3, 2, 1]
tick 440: newer than before: []   in his box: [3, 2, 1]
```

Ana's post 2 is in the box at tick 240, and the app never shows it as new.

**A line that moves.** Lua's account goes from "poster" to "copied".

```text
$ python3 break.py line
Lua above the line, Rui sees [1]
Lua below the line, Rui sees []
after her next post, Rui sees [2]
```

Post 1 was never copied, and after the change nobody looks at her door any more. It's gone from the feeds of 20,000 people, though it was never deleted.

<a id="by-24"></a>
## `BY-24` Exercises
<!-- Build Your Own |  | From one sum to a list that forgets nothing -->
**1.** An account at Praça gets 3 million followers. How long does its last follower wait if it's copied and ordinary posts go first, on an average day and at the peak? Is there a line that you'd draw without computing it?

**2.** An author posts 0.2, 2 or 144 times a day. A reader looks 0.1, 1, 10 or 20 times. Take one pair of each kind. How much work is it to push all twelve, to pull all twelve, and to choose for each pair?

**3.** A chat app raises its limit from 50 to 500 to 5,000 members per group. Each member writes 20 messages a day. How many copies does one full group need?

**4.** Repair the mark of "Break It": Rui's app should show Ana's late post as new.

<details><summary>Answers</summary>

The four answers are one program, `answers.py`, in the folder of the steps. It's shown here in four pieces. The last piece ends with the line that starts the right one.

**1.** Divide by what the ordinary posts leave free: 3,000,000 / 76,852 and 3,000,000 / 31,944.

```python
# Answers to the exercises. Run: python3 answers.py 1   (or 2, 3, 4)
import sys

def one():                                 # an account with 3 million followers at Praça
    for title, load in (("average", 10e6 * 200 / 86_400), ("peak", 10e6 * 200 / 86_400 * 2.94)):
        print(f"{title}: {3e6 / (100_000 - load):.0f} s until the last follower has the post")
```

```text
$ python3 answers.py 1
average: 39 s until the last follower has the post
peak: 94 s until the last follower has the post
```

Both are far above 5 s, so this account gets a poster. Without posters, any account with more than 160,000 followers misses the goal at the peak.

**2.** The rule per pair is `min(posts, looks)`.

```python
def two():                                 # decide per pair: a robot posts 144 times a day, a reader looks 0 to 20 times
    pairs = [(author_posts, looks) for author_posts in (0.2, 2, 144) for looks in (0.1, 1, 10, 20)]
    push, pull, best = sum(p for p, _ in pairs), sum(r for _, r in pairs), sum(min(pair) for pair in pairs)
    print(f"always copy {push:.1f}, always look {pull:.1f}, the rarer one per pair {best:.1f}")
    print("pairs that should be pulled:", [pair for pair in pairs if pair[0] > pair[1]])
```

```text
$ python3 answers.py 2
always copy 584.8, always look 93.3, the rarer one per pair 36.9
pairs that should be pulled: [(0.2, 0.1), (2, 0.1), (2, 1), (144, 0.1), (144, 1), (144, 10), (144, 20)]
```

Choosing per pair costs well under half of the better simple way. The robot is pulled by all four readers, because 144 is more than 20. And whoever looks once in ten days pulls everything.

**3.** Members × 20 messages × (members − 1) readers.

```python
def three():                               # a group in which each member writes 20 messages a day
    for members in (50, 500, 5_000):
        print(f"{members:5,} members: {members * 20:7,} messages, {members * 20 * (members - 1):11,} copies a day")
```

```text
$ python3 answers.py 3
   50 members:   1,000 messages,      49,000 copies a day
  500 members:  10,000 messages,   4,990,000 copies a day
5,000 members: 100,000 messages, 499,900,000 copies a day
```

At 5,000 members one single group makes 5,800 copies a second, a quarter of all that Praça does for its feeds. Large groups need the poster: one list per group, a small signal that stands for many messages, and an app that remembers how far it has read.

**4.** The box is already in the order of arrival. So the app remembers how many entries it has seen, and not the largest ID.

```python
def four():                                # as in break.py, but the app remembers how many arrivals it has seen
    import step2
    from step2 import ANA, LUA, RUI, box, queue, tick
    step2.post(LUA, 1); step2.post(ANA, 2); step2.post(LUA, 3)
    queue.remove((RUI, 3)); queue.appendleft((RUI, 3))
    seen = 0
    for now in range(1, 451):
        tick()
        if now in (40, 240, 440):
            new = box[RUI][seen:]; seen = len(box[RUI])                       # the box is in the order of arrival
            print(f"tick {now:3}: arrived since the last look: {sorted(new, reverse=True)}")

[one, two, three, four][int(sys.argv[1]) - 1]()
```

```text
$ python3 answers.py 4
tick  40: arrived since the last look: [3]
tick 240: arrived since the last look: [2, 1]
tick 440: arrived since the last look: []
```

At tick 240 Ana's 2 and Lua's 1 are both reported as new, though 3 was seen long before. A list that's cut to 800 entries needs the number of the arrival stored with each entry, because its length stops growing. And posts on a poster aren't in the box: for those the app keeps the newest ID per poster.

</details>

The other programs of this page: `line.py` (the table of lines), `backlog.py` (the queue behind Lua), `entry.py` (the bytes), `pg.py` and `merge.py` with `merge.c` (the two measurements).

# Reference
What's often said wrongly, the sums and words of this page, and its sources.

<a id="rf-25"></a>
## `RF-25` What People Get Wrong
<!-- Reference |  | Nine sentences that sound right -->
| What people say | What's true |
|---|---|
| "Popular accounts are pulled because copying them is more work." | Per follower it's the same comparison as for everybody: posts against looks. Even Lua's copies are fewer than the lookups that would replace them. She's pulled because her copies block the queue, and because one list in memory serves everybody |
| "Push is faster." | For the reader, yes. For the last follower of a large account it's minutes slower |
| "Pull is slow." | 300 lists over a network or from a disk are. In the memory of one program they take microseconds |
| "The lists are the data." | They're a copy that can be rebuilt. The post, and who follows whom, are the data |
| "The post is in his list, so he may see it." | The copy was allowed when it was made. Blocks and private accounts are checked at each look |
| "Deleting means cleaning all lists." | With IDs in the lists, deleting is one write. The lists can stay as they are |
| "The queue is short, so all is well." | Look at the age of the oldest copy, for large accounts apart |
| "We need the hybrid from the first day." | Below about 100,000 followers per account Praça needs none. Start with push, or with pull if the lists fit into memory, and store with each post which way it went |
| "Only authors can be too popular." | A reader who follows 100,000 accounts overloads their own list and those of the neighbors |

<a id="rf-26"></a>
## `RF-26` Formulas & Glossary
<!-- Reference |  | The sums of this page, and its words -->
| Question | Formula | At Praça |
|---|---|---|
| Copies per second | posts/s × followers per post | 116 × 200 = 23,200 |
| Lookups per second | opens/s × accounts followed | 5,787 × 300 = 1.7 million |
| Push or pull, per pair | push if posts × cost of a copy < looks × cost of a lookup | 0.13 against 10 |
| Time to the last follower, if ordinary posts go first | followers / (capacity − other copies) | 20 M / 76,852 = 260 s |
| Highest line | goal × (capacity − other copies at the peak) | 5 × 31,900 = 160,000 |
| Rebuild or copy on | accounts followed / new entries a day | 300 / 40 = 7.5 days |
| Memory for lists | people × entries × 16 bytes × copies | 50 M × 800 × 16 × 3 = 1.92 TB |

| Word | Meaning |
|---|---|
| **Aggregator, broker** | the server that asks others and merges their answers |
| **Backlog** | work in a queue that should have been done already |
| **Cursor** | the mark up to which a reader has read |
| **Fan-out** | one event that causes work in many places. Also the number of these places |
| **Hot shard** | the part of a database that gets much more work than the others |
| **Hydration** | filling IDs with text, names and pictures |
| **Materialize** | compute a result ahead of time and store it |
| **Partition, shard** | one of the parts into which a large table is split, each on its own server |
| **Tombstone** | a mark that says "deleted" |

<a id="rf-27"></a>
## `RF-27` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Silberstein, Terrace, Cooper, Ramakrishnan, "Feeding Frenzy: Selectively Materializing Users' Event Feeds", SIGMOD 2010 [link](https://jeffterrace.com/docs/feeding-frenzy-sigmod10-web.pdf) | `read` |
| <a id="r2"></a>2 | High Scalability, "The Architecture Twitter Uses to Deal with 150M Active Users ...", 8 July 2013, a summary of a talk by Raffi Krikorian [link](https://highscalability.com/the-architecture-twitter-uses-to-deal-with-150m-active-users/) | `read` |
| <a id="r3"></a>3 | PostgreSQL 17, "Materialized Views" [link](https://www.postgresql.org/docs/17/rules-materializedviews.html) | `read` |
| <a id="r4"></a>4 | W3C, "ActivityPub", section 7.1.3 Shared Inbox Delivery [link](https://www.w3.org/TR/activitypub/) | `read` |
| <a id="r5"></a>5 | Twitter, Snowflake, README at the tag snowflake-2010 [link](https://raw.githubusercontent.com/twitter-archive/snowflake/refs/tags/snowflake-2010/README.mkd) | `read` |
| <a id="r6"></a>6 | Redis, "Sorted sets" [link](https://redis.io/docs/latest/develop/data-types/sorted-sets/) | `read` |
| <a id="r7"></a>7 | Redis 8.12.2, `redis.conf` [link](https://raw.githubusercontent.com/redis/redis/8.12.2/redis.conf) | `read` |
| <a id="r8"></a>8 | Bluesky, answer of `app.bsky.feed.getAuthorFeed` for the account bsky.app, with a repost of status.bsky.app, 23 December 2026 [link](https://public.api.bsky.app/xrpc/app.bsky.feed.getAuthorFeed?actor=bsky.app&limit=1&filter=posts_no_replies) | `read` |
| <a id="r9"></a>9 | AT Protocol, "Timestamp Identifiers (TIDs)" [link](https://atproto.com/specs/tid) | `read` |
| <a id="r10"></a>10 | Meta, "Serving Facebook Multifeed: Efficiency, performance gains through redesign", 10 March 2015 [link](https://engineering.fb.com/2015/03/10/production-engineering/serving-facebook-multifeed-efficiency-performance-gains-through-redesign/) | `read` |
| <a id="r11"></a>11 | Britannica, "Ticker" [link](https://www.britannica.com/technology/ticker) | `read` |
| <a id="r12"></a>12 | LinkedIn, "FollowFeed: LinkedIn's Feed Made Faster and Smarter", March 2016 [link](https://engineering.linkedin.com/blog/2016/03/followfeed--linkedin-s-feed-made-faster-and-smarter) | `read` |
| <a id="r13"></a>13 | Jaz, "When Imperfect Systems are Good, Actually: Bluesky's Lossy Timelines", 19 February 2025 [link](https://jazco.dev/2025/02/19/imperfection/) | `read` |
| <a id="r14"></a>14 | Twitter Engineering, "Twitter's Recommendation Algorithm", 2023 [link](https://blog.x.com/engineering/en_us/topics/open-source/2023/twitter-recommendation-algorithm) | `read` |
| <a id="r15"></a>15 | Mastodon 5.0.4, `account.rb`, function `inboxes` [link](https://raw.githubusercontent.com/mastodon/mastodon/v5.0.4/app/models/account.rb) | `read` |
| <a id="r16"></a>16 | Mastodon 5.0.4, `user/activity.rb`, `ACTIVE_DURATION` [link](https://raw.githubusercontent.com/mastodon/mastodon/v5.0.4/app/models/concerns/user/activity.rb) | `read` |
