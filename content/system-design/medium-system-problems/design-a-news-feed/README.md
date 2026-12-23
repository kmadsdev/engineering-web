<!-- AD-07.93 | deep | L -->
# Design a News Feed (X, Instagram)
`AD-07.93` [System Design](../../README.md) › System Design Practice Problems › Medium System Problems · about 82 minutes

A news feed is a page that's different for every person who opens it: the newest and best posts from the people they follow. Every social app has one, and it has to appear before you get impatient. After this page you can explain how it's prepared, build a small one, and say what breaks when a whole country posts at the same moment.

**Needs**: [Fan-Out on Write vs on Read](../../core-trade-offs/fan-out-on-write-vs-on-read/README.md), [Distributed Caches (Redis, Memcached)](../../cache-operations/distributed-caches/README.md). **Leads to**: [Feed Ranking](../../../internet-platforms/social-platforms/feed-ranking/README.md), [Social Graph Stores (TAO)](../../../internet-platforms/social-platforms/social-graph-stores/README.md), [Design a Recommendation Feed](../../hard-system-problems/design-a-recommendation-feed/README.md).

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
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">A Paper for Every Reader</a></td><td>How 2,000 people can each get their own front page while the coffee runs</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Three Minutes Before the Bell</a></td><td>What Davi puts into a tray, and why the singer has a wall</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">The Evening of the Match</a></td><td>Why Rui gets a quick paper that's wrong</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">Two Piles & Two More Looks</a></td><td>What helps when there are more notes than hands</td></tr>
    <tr><td nowrap><code>ID-05</code></td><td><a href="#id-05">From Newsroom to App</a></td><td>Which part of an app is the tray, the wall and the corridor</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 24 minutes</td></tr>
    <!-- Requirements -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Requirements</h3>
    <h8>Before the design</h8></td>
    <td nowrap><code>RQ-06</code></td><td><a href="#rq-06">Requirements</a></td><td>Which five promises shape the whole system, and which one is missing on purpose</td></tr>
    <!-- Load Estimates -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Load Estimates</h3>
    <h8>The day in numbers</h8></td>
    <td nowrap><code>LE-07</code></td><td><a href="#le-07">Load Estimates</a></td><td>How many posts, notes and opens a second, and why the feed runs dry</td></tr>
    <!-- Data Model & API -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Data Model & API</h3>
    <h8>What is stored</h8></td>
    <td nowrap><code>DM-08</code></td><td><a href="#dm-08">Post, Follow & Timeline Tables</a></td><td>Which data must survive, and which can be made again</td></tr>
    <tr><td nowrap><code>DM-09</code></td><td><a href="#dm-09">Feed API & Cursor</a></td><td>What the phone sends, what it gets, and how it asks for more</td></tr>
    <!-- Request Flow -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Request Flow</h3>
    <h8>From tap to tray</h8></td>
    <td nowrap><code>RE-10</code></td><td><a href="#re-10">Post Write Path</a></td><td>What has to happen before Ana's phone says "posted"</td></tr>
    <tr><td nowrap><code>RE-11</code></td><td><a href="#re-11">Feed Read Path</a></td><td>Where the 47 ms between tap and feed go</td></tr>
    <!-- Timeline Construction -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Timeline Construction</h3>
    <h8>Lists in detail</h8></td>
    <td nowrap><code>TC-12</code></td><td><a href="#tc-12">Celebrity Merge</a></td><td>How three walls get into a prepared list without a slow trip</td></tr>
    <tr><td nowrap><code>TC-13</code></td><td><a href="#tc-13">Inactive User Timelines</a></td><td>What it saves not to write for people who don't come</td></tr>
    <tr><td nowrap><code>TC-14</code></td><td><a href="#tc-14">Follow, Unfollow & Block</a></td><td>Which old notes are added or removed, and when the last check comes</td></tr>
    <tr><td nowrap><code>TC-15</code></td><td><a href="#tc-15">Author Read-Your-Writes</a></td><td>Why the author's own post never waits in the queue</td></tr>
    <!-- Cost & Choice -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Cost & Choice</h3>
    <h8>What it costs, what may fail</h8></td>
    <td nowrap><code>CO-16</code></td><td><a href="#co-16">Feed Cost per User</a></td><td>Which part of the feed costs most, and what it is per person</td></tr>
    <tr><td nowrap><code>CO-17</code></td><td><a href="#co-17">What May Fail Quietly</a></td><td>What Rui still sees when one box of the diagram is gone</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 33 minutes</td></tr>
    <!-- Slow Motion -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Slow Motion</h3>
    <h8>Four seconds of an evening</h8></td>
    <td nowrap><code>SM-18</code></td><td><a href="#sm-18">Two Posts and One Feed in Slow Motion</a></td><td>Why Rui sees both posts, though one made 200 notes and the other only one</td></tr>
    <!-- Bytes & Structures -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Bytes & Structures</h3>
    <h8>What's left behind</h8></td>
    <td nowrap><code>EN-19</code></td><td><a href="#en-19">Crash Points</a></td><td>What remains after a crash at each step, and who repairs it</td></tr>
    <tr><td nowrap><code>EN-20</code></td><td><a href="#en-20">One Note in 16 Bytes</a></td><td>What a note holds, and why the same note takes six times the space elsewhere</td></tr>
    <tr><td nowrap><code>EN-21</code></td><td><a href="#en-21">A Real Answer from Bluesky</a></td><td>What a feed answer of a public network holds, and what its cursor is</td></tr>
    <!-- Limits -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Limits</h3>
    <h8>How much is enough</h8></td>
    <td nowrap><code>TL-22</code></td><td><a href="#tl-22">Timeline Length</a></td><td>What 800 notes are good for, and how to get by with a quarter of the memory</td></tr>
    <!-- Ranking -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Ranking</h3>
    <h8>Sorting by a guess</h8></td>
    <td nowrap><code>RK-23</code></td><td><a href="#rk-23">Ranking Stage</a></td><td>How a score is made, why there are two models, and what happens when one is late</td></tr>
    <tr><td nowrap><code>RK-24</code></td><td><a href="#rk-24">Seen-Post Filter</a></td><td>How to remember 4,000 posts per person in 9 KB, and what it costs</td></tr>
    <!-- Limits -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Limits</h3></td>
    <td nowrap><code>LC-25</code></td><td><a href="#lc-25">Like Counters</a></td><td>Why 400,000 likes can't all add 1 to the same row</td></tr>
    <!-- Failures -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Failures</h3>
    <h8>When the corridor fills</h8></td>
    <td nowrap><code>FA-26</code></td><td><a href="#fa-26">Fan-Out Backlog</a></td><td>How long a goal of five minutes is felt, and which cure works at once</td></tr>
    <tr><td nowrap><code>FA-27</code></td><td><a href="#fa-27">Timeline Cache Loss</a></td><td>What happens if all 50 million trays are gone at once</td></tr>
    <tr><td nowrap><code>MR-28</code></td><td><a href="#mr-28">Multi-Region Feed</a></td><td>What crosses the ocean when followers live on three continents</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>What really happened</h8></td>
    <td nowrap><code>RC-29</code></td><td><a href="#rc-29">Twitter, World Cup 2010 to 143,199 Tweets a Second</a></td><td>How a site that went down during matches later took a record without a blip</td></tr>
    <tr><td nowrap><code>RC-30</code></td><td><a href="#rc-30">Bluesky's Lossy Timelines, 2025</a></td><td>Why a network throws notes away on purpose, and its slowest rounds got 96 % faster</td></tr>
    <tr><td nowrap><code>RC-31</code></td><td><a href="#rc-31">Bluesky Outage, April 2026</a></td><td>How a forgotten limit in the step "fill in" took a network down for half of its users</td></tr>
    <tr><td nowrap><code>RC-32</code></td><td><a href="#rc-32">For You: 220 Seconds of CPU</a></td><td>What Twitter and Facebook have published about the work behind one open</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 12 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>From one question to a ranked feed</h8></td>
    <td nowrap><code>BY-33</code></td><td><a href="#by-33">News Feed in Five Steps</a></td><td>A feed with trays, walls, a cursor and a score that you can type along</td></tr>
    <tr><td nowrap><code>BY-34</code></td><td><a href="#by-34">Break It</a></td><td>Lose all trays, and see which fault makes no noise</td></tr>
    <tr><td nowrap><code>BY-35</code></td><td><a href="#by-35">Exercises</a></td><td>Four extensions with answers that run, and one calculation</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 3 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>To look up</h8></td>
    <td nowrap><code>RF-36</code></td><td><a href="#rf-36">What People Get Wrong</a></td><td>Nine sentences that sound right, and what's true</td></tr>
    <tr><td nowrap><code>RF-37</code></td><td><a href="#rf-37">Formulas</a></td><td>Seven formulas with Praça's values</td></tr>
    <tr><td nowrap><code>RF-38</code></td><td><a href="#rf-38">Glossary</a></td><td>The words of this page with a picture from the newsroom</td></tr>
    <tr><td nowrap><code>RF-39</code></td><td><a href="#rf-39">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A small town and its newspaper. No computer needed.

<a id="id-01"></a>
## `ID-01` A Paper for Every Reader
<!-- The Idea | A scene | How 2,000 people can each get their own front page while the coffee runs -->
The town has 2,000 readers and a strange newspaper. There's no edition and no printing time. Whoever wants to read rings a bell, and gets a paper that was made for them alone: with the news of the people *they* know. It has to be there in the time it takes to pour a cup of coffee.

![A hand holds a letter in front of a rack of open pigeonholes. Labels on the boards say Chicago and Air Mail](./figures/sorting-by-hand.jpg)
*Figure 1: One compartment per destination, and a hand that knows what belongs where. The newspaper in this story has one compartment for each *reader* and calls it a tray. Photo: USMC Archives from Quantico, USA, [CC BY 2.0](https://creativecommons.org/licenses/by/2.0), [source](https://commons.wikimedia.org/wiki/File:%22Sorting_Mail_in_Front_Royal%22_%289524920862%29.jpg). Scaled down.*

Rui is one of the readers. When he rings, Iris, the editor, could do this: look up whom Rui knows, go to the archive, search for the latest story of each of these 50 people, and compare them all. That takes ten minutes. The coffee is cold, and the next reader has rung long ago.

So the work is done *before* he rings. The newsroom has three places for that:

![The newsroom. On the left the archive with the stories 511, 512 and 513. In the middle a tray for Eva, for Rui and for Tom with numbers in them. On the right the walls of Lua and of the mayor. Davi puts notes into trays, Iris stands at the counter, and Rui rings the bell](./figures/newsroom.svg)
*Figure 2: The stories lie in the archive, each of them once. The trays and walls only hold their numbers.*

- **The archive** keeps every story, with its pictures, under a number.
- **A tray for each reader.** When somebody they know has news, a note with the story's number goes into their tray.
- **Walls for the famous.** You'll see in a moment what they're good for.

<a id="id-02"></a>
## `ID-02` Three Minutes Before the Bell
<!-- The Idea |  | What Davi puts into a tray, and why the singer has a wall -->
Follow one morning. Ana has photographed the sunrise. Lua, a singer, announces a concert. Then Rui rings.

![Four pictures. At 7:50 Ana hands in a story that gets the number 512. At 7:51 Davi puts 512 into 50 trays, also into Rui's. At 7:52 Lua pins 513 to her own wall. At 7:54 Rui rings, and Iris makes his paper from his tray and Lua's wall](./figures/morning.svg)
*Figure 3: The note for Rui is in his tray three minutes before he rings. That's why his paper can be quick.*

**Ana** has 50 friends in town, so Davi writes 50 notes, each with nothing but "512, from Ana". He needs less than five seconds for a note. If he copied the whole story with its photo 50 times, he'd need the whole day.

**Lua** is known to 1,500 of the 2,000 readers. 1,500 notes would keep Davi and his three colleagues busy for more than 20 minutes, for one sentence about a concert. So famous people get a wall. Lua pins *one* sheet there, and Iris looks at the wall whenever she makes a paper for somebody who knows Lua.

**Rui** rings at 7:54. Now Iris does four things:

1. **Collect.** She takes his tray, 60 notes, and the last 6 sheets from the two walls of the famous people he knows. That's 66 numbers.
2. **Take out.** He has read 41 of them already. Two are from Caio, whom he doesn't want to read any more. 23 are left.
3. **Choose.** She puts the ones on top that he'll like most, and keeps ten.
4. **Fetch.** Only now does she go to the archive, for ten stories instead of 66.

A tray has room for 60 notes. When a new one comes, the oldest falls out. The story isn't lost, it's still in the archive.

<a id="id-03"></a>
## `ID-03` The Evening of the Match
<!-- The Idea |  | Why Rui gets a quick paper that's wrong -->
On an ordinary evening 40 stories an hour come in. With 50 notes each, that's 2,000 notes. Davi and his colleagues can place 4,000 an hour, so they even have time to talk.

Then the town's team plays, and everybody writes about it.

![Four pictures. In an ordinary hour 40 stories make 2,000 notes, and the corridor is empty. At nine o'clock, after a goal, 200 stories make 10,000 notes. At ten 4,000 are placed and 6,000 lie in the corridor. At 10:01 Rui's paper says 1 to 0, while the news of the 2 to 1 still lies in the corridor](./figures/match.svg)
*Figure 4: The bell works, the paper is quick, and it's 36 minutes behind. A late note doesn't look like a fault. It looks like nothing.*

Between nine and ten, 200 stories arrive: 10,000 notes. The four place 4,000 of them, in the order in which they came. That gets them to the stories of 9:24. The other 6,000 notes lie in the corridor.

At 10:01 Rui rings. Iris needs a few seconds, as always. She can't know what's missing in his tray, so she doesn't say anything about it. Rui reads "1 to 0", and in the street people are shouting because it's 2 to 1.

The same evening, two smaller things go wrong:

- **Rui's own letter.** At five past ten he writes "Bicycle for sale" and rings right afterwards, to see how it looks. It isn't there: his note is at the end of the corridor. He'd have forgiven every other missing story. Now he thinks that the newspaper has lost his letter, and hands it in again.
- **A tray falls down.** All of Tom's notes are on the floor. Nothing is really lost, because the archive has all the stories. But for Tom somebody now has to do the slow work: ask for each of his friends what they wrote last. Ten minutes.

<a id="id-04"></a>
## `ID-04` Two Piles & Two More Looks
<!-- The Idea |  | What helps when there are more notes than hands -->
There won't be more hands tonight. So Davi changes the *order* of his work, and Iris looks into two more places.

![On the left Davi makes two piles in the corridor: 1,500 notes an hour for the 300 readers who are awake and up, and 8,500 for the 1,700 who sleep. On the right Iris also looks into the folder with Rui's own letters and at the list of people he has blocked](./figures/piles.svg)
*Figure 5: Nobody works faster. The notes that somebody is waiting for come first.*

- **Those who are awake come first.** At this hour only 300 of the 2,000 readers are awake. Their share of the 10,000 notes is 1,500, and the four can place 4,000. So everybody who rings now has a complete tray. The others get theirs during the night. The match is over and only 2,000 new notes an hour come in, so the four, who can place 4,000, work off 2,000 old ones every hour. By one o'clock the corridor is empty.
- **Everybody's own letters.** Iris always looks into the folder with Rui's own letters, too. Then he sees his bicycle at once, even if his friends see it later.
- **The last look comes at the end.** Rui has blocked Caio only this morning. Nobody searches the tray for Caio's old notes. Iris checks the list while she makes the paper, and leaves them out.
- **Trays are rebuilt when somebody rings.** If many fall down at once, nobody tries to refill all of them immediately. The readers who ring get theirs first.

<a id="id-05"></a>
## `ID-05` From Newsroom to App
<!-- The Idea |  | Which part of an app is the tray, the wall and the corridor -->
Open a social app, and you've rung the bell. Somewhere a program takes a list that was prepared for you, adds the newest posts of a few famous accounts, leaves out what you've seen and whom you've blocked, puts the best on top, and then fetches texts and pictures. All of that happens in about the time of a blink, for many thousands of people in every second.

| Word | In the newsroom | In plain words |
|---|---|---|
| **Feed** | Rui's paper | the page with posts that's made for one person |
| **Post** | a story in the archive | what somebody has written or photographed, stored once |
| **Follow** | Rui knows Ana | "show me what she posts" |
| **Timeline** | the tray | a prepared list of post numbers for one person |
| **Wall** | Lua's sheets, pinned up where Iris passes | a famous person's own list of post numbers, read when a fan opens the app |
| **Fan-out** | Davi's round with 50 notes | putting one number into the lists of all followers |
| **Backlog** | the notes in the corridor | work that has arrived and isn't done |
| **Ranking** | Iris puts the best on top | guessing what this person will like, and sorting by it |
| **Filling in** | the walk to the archive | fetching text and pictures for the few numbers that are left |

**Where the picture stops being true.** Iris reads a story and has an opinion about it. A program only has numbers, such as "Rui has liked half of Ana's photos", and calculates a guess. Davi sees who's awake; the program only knows who has opened the app in the last few minutes. And Iris makes one paper at a time, with minutes between two rings. The program makes thousands at once, so its machines have to be counted, and that's a large part of this page.

**Where you've met it.** The feeds of Instagram, X, Facebook and Bluesky. The home page of a video site. The list "new from your podcasts" on your phone. If you've ever posted something and a friend beside you didn't see it until a minute later, your friend's note may still have been in the corridor.

**In one breath**: a feed is quick because it's prepared before you ask. Each post is stored once, and only its number goes into the lists of the followers, except for famous people, whose few posts are looked up at the last moment. When you open the app, the program takes your list, removes what you shouldn't see, puts the best on top, and only then fetches the posts themselves.

How large are those lists, what happens in the milliseconds after the bell, and how much does it cost to guess what Rui likes?

# Level 2: How it works
The town grows. The newspaper is now an app called **Praça**, with 50 million readers a day instead of 2,000. Ana, Lua and Rui are still there, but Ana has 200 followers now, Rui follows 300 people, and Lua has 20 million fans.

These words are used from here on:

- A **server** is a computer, or a program on it, that answers others over a network. A **request** is one question to it. A **machine** is a server that Praça rents, here with 4 **cores**, and each core does one thing at a time.
- **ms** is a thousandth of a second, **µs** a millionth. The **median** is the middle value: half of the cases are faster. **p99** is the value that 99 of 100 cases stay below.
- **CPU time** is how long one core is busy with something. A request can take 17 ms on the clock and only 5 ms of CPU, because it waits in between, or 25 ms of CPU, if four cores work on it together.
- A **database** keeps data on disks, in tables with rows. A **commit** is the moment from which a change is safely stored. An **index** is a second, sorted list that finds rows quickly, like the register at the end of a book. Databases have copies on other machines, and such a copy is always a little behind.
- **Memory** is fast and forgets everything when the power goes. A **cache** keeps copies in memory, for speed. Whatever is in a cache can be made again from the database.
- An **ID** is the number of a thing: of a post, or of an account. IDs of posts grow with time, so a larger one is newer.
- A **queue** is a list of jobs. A **worker** is a program that takes jobs from it.
- **B** is a byte, the space for one letter, and it has 8 bits. **Mbit/s** is a million bits per second. 1 KB is 1,000 B, 1 GB a billion, 1 TB a thousand GB. **M** is a million, **/s** means per second.
- A **model** is a program that has learned from many earlier examples to guess a number, here how probable it is that Rui will like a post. A *small* one guesses quickly and roughly, a *large* one slowly and well.
- **Peak** is the busiest hour of the day, here the evening.

![Ana's phone sends a post to the write server, which stores it together with a job. Workers take the job from the same store, and write into the trays and walls. Rui's phone asks the feed server, which reads trays, walls and seen posts, asks for suggestions, reads signals, ranks, and fetches the stories from the posts](./figures/parts.svg)
*Figure 6: Green is the write path, blue the read path. They meet only at the yellow stores, so a crowd on one side doesn't have to stop the other.*

The numbers in the picture:

1. **Post.** Ana's phone sends her text. The photo is already uploaded.
2. **Store.** The write server stores the post and a job, "tell her followers", in one step and in one place, and answers. The list of jobs that wait there is the queue. Ana is done.
3. **Take the job.** A worker asks for the next job in the queue, and reads the list of Ana's followers.
4. **Fan out.** It writes the post's ID into 200 trays. For Lua, it writes one entry on her wall.
5. **Open.** Rui's phone asks for his feed.
6. **Collect.** The feed server reads his tray, the walls of the famous accounts he follows, and what he has seen already. It also asks a separate service for *suggestions*, posts from accounts that he doesn't follow.
7. **Rank.** It takes out what Rui shouldn't see. For the rest it fetches *signals*, the facts that a model reads, such as how often a post was liked. Then it calculates the scores itself.
8. **Fill in.** It fetches the 20 best posts and sends them.

## Reference app
Praça is invented. It's the same app as in [Back-of-the-Envelope Math](../../capacity-estimation/back-of-the-envelope-math/README.md) and [Latency Numbers](../../capacity-estimation/latency-numbers/README.md), and this page adds the ranking.

| Parameter | Value | Origin |
|---|---|---|
| People | 300 M accounts, 50 M of them come on a given day | set |
| Feed opens | 500 M a day = 5,787/s on average, 17,000/s at the peak | set, calc |
| Posts | 10 M a day = 116/s, 340/s at the peak, 2 KB each with everything that belongs to them | set, calc |
| Followers of an average post | 200 with a tray, and 100 more who haven't come for a while and have none | set |
| Rui | follows 300 accounts, 3 of them famous | set |
| Famous | more than 100,000 followers: a wall instead of notes. On a given day 441 such accounts post. Lua has 20 M | set, the 441 from [Fan-Out](../../core-trade-offs/fan-out-on-write-vs-on-read/README.md) |
| Tray | at most 800 notes of 16 B, for 50 M people, in 2 copies | set, 800 was Twitter's number in 2013 |
| Fan-out | 6 worker machines manage 100,000 notes/s | set |
| Answer | 20 posts of 2 KB = 40 KB | set |
| Way to the phone and back | 23 ms, 40 KB take 6.4 ms at 50 Mbit/s | set, calc |
| Ranking | small model 2 µs of a core per post, large model 100 µs | set |
| Machine for work | 4 cores, $0.192 an hour. At most 60 % busy after one of three zones (buildings) is lost | set |
| Sending answers | $0.09 per GB for the first 10,240 GB of a month, $0.085 for the next 40,960, $0.07 for the next 102,400, then $0.05 | set |
| Sending pictures | 480 KB per open, $0.02 per GB from a network of picture servers | set |
| Disks | 43,800 GB for the posts of one year, $0.08 per GB and month | set, from [Back-of-the-Envelope Math](../../capacity-estimation/back-of-the-envelope-math/README.md) |
| Machine for memory | 32 GB, 24 of them filled, $0.252 an hour | set |
| Time limits in an open | ranking 80 ms, suggestions 10 ms | set |
| Month | 730 hours | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude.

<a id="rq-06"></a>
## `RQ-06` Requirements
<!-- Requirements | Before the design | Which five promises shape the whole system, and which one is missing on purpose -->
What does Rui notice, and what doesn't he? That decides where Praça spends money. Each promise forces something:

| Promise | Number (set) | What it forces |
|---|---|---|
| The feed opens quickly | 200 ms from tap to answer for 99 of 100 | lists that are prepared, all slow parts with a time limit |
| New posts arrive | within 5 s, for 99 of 100 notes on an ordinary day | a queue, enough workers, and a measured waiting time |
| My own post is there at once | always | the author's own list is read on every open |
| Blocked and deleted posts don't appear | from the next open on | a check at the last moment, not only in the lists |
| Posts are never lost | no loss after the answer "stored" | a commit before the answer. Everything else can be rebuilt |

- **What's missing: "the feed is complete".** If a note is lost or late, Rui misses one of 40 new posts, and he'll never know. That's why trays may live in memory, and why a server may give up on a slow part. A bank can't build like this.
- **Two feeds.** "Following" shows everything from followed accounts, newest first. "For you" is ranked and also contains suggestions. Both use the same trays.
- **Reads win.** There are 50 opens for each post. So work moves to the side of the writers, as long as it isn't multiplied by 20 million.

<a id="le-07"></a>
## `LE-07` Load Estimates
<!-- Load Estimates | The day in numbers | How many posts, notes and opens a second, and why the feed runs dry -->
Davi counted stories and notes per hour. For Praça it's the same multiplication:

```text
$ python3 feed_model.py loads
posts                  116/s on average       340/s in the evening
feed opens           5,787/s               17,000/s
notes into trays    23,148/s               68,056/s
new notes for one person a day: 40, places in 10 feeds of 20 posts: 200
a full tray: 12.8 KB, it reaches back 20 days
all trays: 640 GB
one post for 20 M trays, with 31,944 notes/s to spare: 626 s
```

By hand (calc): 10,000,000 posts / 86,400 seconds = 116/s. The evening is 2.94 times as busy: 340/s. Times 200 trays: 68,056 notes/s, of 100,000 that are possible.

- **Pushing is cheaper than pulling.** Without trays, 17,000 opens/s would each have to look at 300 lists: 5.1 million lookups/s. With trays it's 68,056 notes and 17,000 tray reads. [Fan-Out on Write vs on Read](../../core-trade-offs/fan-out-on-write-vs-on-read/README.md) owns this comparison.
- **For Lua the total isn't the problem, the moment is.** Her 20 million fans open the app ten times a day each, so looking her up is more work than writing 20 million notes. But one post of hers would bring all these notes *at once*. In the evening the workers have 31,944 notes/s to spare, so it would take 626 s, more than ten minutes, and everybody else's notes would wait in between.
- **Rui's feed runs dry.** 40 new notes a day arrive in an average tray. But ten opens with 20 posts each are 200 places. So after a few opens an average person has seen everything. This is why apps fill up with **suggested posts** from accounts you don't follow, or tell you that you've reached the end: Instagram introduced "You're All Caught Up" in 2018, for people who have seen all posts of the last two days [[8]](#r8).

<a id="dm-08"></a>
## `DM-08` Post, Follow & Timeline Tables
<!-- Data Model & API | What is stored | Which data must survive, and which can be made again -->
The archive, the list of who knows whom, and the trays are three kinds of data. Only two of them are the truth.

```mermaid
erDiagram
    ACCOUNT ||--o{ POST : writes
    ACCOUNT ||--o{ FOLLOW : "follows (who)"
    ACCOUNT ||--o{ FOLLOW : "is followed (whom)"
    ACCOUNT ||--o| TRAY : "has, if active"
    POST {
        bigint id PK "time inside"
        int author FK
        text body
        json media
    }
    FOLLOW {
        int who PK
        int whom PK
        timestamp since
    }
    TRAY {
        int who PK
        bytes notes "800 x 16 B"
    }
```
*Figure 7: Accounts, posts and follows are in a database. The tray is in memory and could be thrown away.*

`PK` marks the key, the value by which a row is found. `FK` points to a row of another table, here from a post to its author. `bigint` is a whole number of 8 bytes. The post's number holds the time at which it was made, and [One Note in 16 Bytes](#en-20) shows how.

| Store | Key and order | Question it answers | If it's lost |
|---|---|---|---|
| `post` | `id`, plus an index on `(author, id)` | the text of 512, Ana's last 20 posts | a disaster, so 3 copies |
| `follow` | `(who, whom)` and once more as `(whom, who)` | whom does Rui follow, who follows Ana | a disaster, so 3 copies |
| tray | `who`, newest first | what's new for Rui | rebuilt from the two tables above |
| wall | `author`, newest first | Lua's last posts | the index `(author, id)` has the same |

- **`follow` is stored twice**, because it's asked from both sides, and a list is only quick for the side by which it's sorted: fan-out asks "who follows Ana", rebuilding asks "whom does Rui follow". On several database servers each order lies on another machine. That's the subject of [Social Graph Stores](../../../internet-platforms/social-platforms/social-graph-stores/README.md).
- **Decision: numbers in the tray, not posts.** A copy of the post would save the last step. But 2 KB instead of 16 B makes 640 GB into 80 TB (calc: 50 M × 800 × 2 KB), and each corrected typo would have to be changed in 200 places.

<a id="dm-09"></a>
## `DM-09` Feed API & Cursor
<!-- Data Model & API |  | What the phone sends, what it gets, and how it asks for more -->
The phone asks for 20 posts, and later for the next 20. How does it say "from here on", when new posts arrive on top all the time?

First the question, then the answer. `GET` means "give me", behind it stands what is wanted, and `Authorization` carries a secret text that proves it's Rui. The answer is JSON, a way to write data as names and values:

```http
GET /v1/feed/following?limit=1 HTTP/1.1
Host: api.praca.example
Authorization: Bearer <Rui's token>
```
```json
{
  "items": [
    {
      "id": "9113016730222597",
      "reason": "follow",
      "author": { "id": "31787888", "handle": "ana" },
      "created_at": "2026-12-22T20:00:00.019Z",
      "text": "Sunrise over the harbor",
      "media": [{ "kind": "image", "width": 1080, "height": 1350 }],
      "counts": { "likes": 0, "comments": 0 },
      "viewer": { "liked": false, "saved": false }
    }
  ],
  "cursor": "ACBgPY0JgAU"
}
```

- **`cursor`** is a bookmark: "I've seen everything down to here". The phone sends it back as `?cursor=ACBgPY0JgAU` and doesn't look inside. Here it's the ID of the last post.
- **`reason`** says why Rui sees this: he follows Ana, a friend shared it, or it's a suggestion.
- **`viewer`** is Rui's own relation to the post. So the answer is different for each person, even for the same post, and no shared cache can keep it.
- **`id` is a string**, although it's a number. [One Note in 16 Bytes](#en-20) shows why.

![Three rows of post numbers. Page 1 shows 513 and 512. Then 514 arrives on top. "Skip two" shows 512 again, "older than 512" shows 511 and 509](./figures/paging.svg)
*Figure 8: A position shifts when something new arrives on top. A cursor doesn't.*

- **Why not page numbers.** "Skip 20" counts from the top, and the top moves. While Rui reads, Ana posts, and everything slides down by one place: he sees 512 twice. [Pagination](../../../apis-backend/contract-design/pagination/README.md) has the details.
- **A ranked feed has no "older than".** Its order isn't the time. So Praça keeps the 200 ranked IDs of an open for 10 minutes, and the cursor is the name of that list plus a position in it. That's 200 × 8 B = 1.6 KB, for 17,000 × 600 = 10.2 M opens 16 GB (calc). When Rui scrolls past the 200, a new ranking starts, without the posts he has seen.

<a id="re-10"></a>
## `RE-10` Post Write Path
<!-- Request Flow | From tap to tray | What has to happen before Ana's phone says "posted" -->
Ana hands in her story and goes home. Davi's round begins when she's gone. In the app too, she waits only for the archive:

```mermaid
sequenceDiagram
    autonumber
    participant A as Ana's phone
    participant W as Write server
    participant D as Posts
    participant K as Worker
    A->>W: post, with the<br/>photo's address
    W->>D: post + job,<br/>one commit
    D-->>W: stored
    W-->>A: ID, after 30.5 ms
    K->>D: next job, and<br/>Ana's followers
    K->>K: 200 notes into<br/>the trays
    K->>D: cross out the job
```
*Figure 9: Between steps 4 and 5 the job waits in the queue. On an ordinary evening that's 300 ms (set), in the evening of a match it's minutes.*

- **The photo goes first, and on its own way.** Phones upload it while Ana is still typing, to a store for large files. The post holds only its address.
- **The job is stored in the same commit as the post.** If the server crashes right after it, the job is still there. If the job were sent afterwards, a crash in between would leave a post that no follower ever hears of. Storing a message next to the data that it's about, and sending it from there, is called an *outbox*.
- **Notes for the same machine travel together.** 200 trays lie on 27 machines, so the worker sends 27 messages with 7 or 8 notes each, and not 200 messages.
- **Large accounts are cut into pieces.** 90,000 followers are 9 jobs of 10,000, so that several workers share them and a crash repeats only one piece.

<a id="re-11"></a>
## `RE-11` Feed Read Path
<!-- Request Flow |  | Where the 47 ms between tap and feed go -->
Rui rings the bell. Iris had four things to do, and the feed server has the same four. In between lie *trips*. In a trip the data is on its way to another machine or back, and the feed server only waits. The *front door* is the machine that receives every request and passes it on:

```text
$ python3 feed_model.py read
  at ms   lasts  CPU ms  step
  11.50   11.50    0.00  phone to the front door (trip)
  12.10    0.60    0.00  front door to a feed server (trip)
  14.02    1.92    0.00  wait for a free core (queue)
  18.02    4.00    0.00  collect: tray, own lists, seen, suggestions (trip)
  18.22    0.20    0.20  filter 1,200 numbers (work)
  19.34    1.12    1.12  small model, 560 posts x 2 us (work)
  19.59    0.25    0.00  signals for 200 posts (trip)
  24.59    5.00   20.00  large model, 200 posts x 0.1 ms (work)
  25.17    0.58    0.00  fill in 20 posts (trip)
  28.67    3.50    3.50  last look and building the answer (work)
  35.07    6.40    0.00  40 KB through 50 Mbit/s (transfer)
  46.57   11.50    0.00  front door to the phone (trip)
in the servers 17.17 ms, CPU 24.82 ms, machines 264, before ranking 54
```

![Four bars that get shorter: 1,200 numbers from tray, walls and suggestions, 560 after the filter, 200 after the small model, 20 after the large one](./figures/funnel.svg)
*Figure 10: The number of posts falls while the effort per post grows. Only the last 20 are fetched with their text. Computed by feed_model.py from set values.*

- **Collect, 4 ms.** The three walls lie in the feed server's own memory. Everything else is asked for *at the same time*: the tray, whom Rui follows, whom he has blocked, his own last posts (none lately), what he has seen, and the suggestions. So this step takes as long as the slowest of them, which is the search for suggestions.
- **Filter, 0.2 ms.** Of 1,200 numbers 640 go: 610 that he has seen, 12 from accounts that he has blocked or muted (muted means: he still follows them, but doesn't want to see their posts), 18 that are too old. This needs no further trip, because each note also holds the author, and the lists are here already.
- **Rank, 6.4 ms.** A small model looks at 560 posts and keeps 200, a large one scores these. It needs 20 ms of work, and four cores share it: 200 × 0.1 / 4 = 5 ms.
- **Fill in, 0.6 ms.** 20 posts in one question, most of them from a cache.
- **The clock and the bill are different things.** Before ranking, this open took 38 ms and 5 ms of CPU, and 54 machines were enough at the peak. Now it takes 46.57 ms, and Rui can't feel the difference. But it needs 24.82 ms of CPU, and that's 264 machines, five times as many.

By hand (calc): in each second, 17,000 opens need 17,000 × 0.02482 s = 422 seconds of CPU, so 422 cores are busy all the time. They should be busy for only 60 % of the time, which takes 422 / 0.6 = 703 cores. One of three buildings may fail, and the other two must be enough. If two buildings must hold 703 cores, each holds half of that, and so does the third: 1.5 times 703 = 1,055 cores, 264 machines of 4.

<a id="tc-12"></a>
## `TC-12` Celebrity Merge
<!-- Timeline Construction | Lists in detail | How three walls get into a prepared list without a slow trip -->
Lua's sheet hangs on her wall, and Iris walks past it. Merging sorted lists is easy: take the newest of the four top notes, again and again. The walls are sorted. The tray is only *nearly* sorted: with many workers, and with jobs that are done again after a crash, an older post can land on top of a newer one. So the feed server first sorts the 800 notes by ID.

What's hard is the crowd in front of the wall. 40 % of Praça's people follow Lua (20 of 50 M), so at the peak 17,000 × 0.4 = 6,800 opens/s want the same list (calc). One cache server holds that list, and it would have to answer all of them, while its neighbors have little to do. An entry that so many ask for is called a [hot key](../../cache-operations/hot-keys/README.md).

- **Decision: each feed server keeps all famous walls in its own memory.** Together they're tiny: 441 famous accounts × 20 notes × 16 B = 141 KB (calc), loaded once at the start.
- **After that it asks only for what's new.** A worker that writes on a wall also adds the entry to one short list for all walls. Each feed server reads that list once a second, from the place where it stopped. That's 264 small questions a second instead of 6,800 for Lua alone, and her fans see a post up to a second later.
- **The trap: renewing every wall every second.** 264 servers × 441 walls would be 116,424 reads/s (calc). With no copies at all it would be 17,000 × 3 = 51,000, so this cache would cause more than twice the work that it was meant to save.
- **Where the line lies.** The promise of 5 s decides it. In the evening 31,944 notes/s are to spare, so a post for 100,000 trays is done after 3.1 s, and about 160,000 would just fit (calc). [Fan-Out on Write vs on Read](../../core-trade-offs/fan-out-on-write-vs-on-read/README.md#mx-09) works this out. With a lower line more accounts get a wall. That shortens the queue, but everybody then follows more accounts with walls, and each wall is one more list to merge. Exercise 2 counts the work for different lines.
- **An account that crosses the line** has old notes in trays and new ones on a wall. For a while the same post can be in both, so the merge also throws out doubles.

<a id="tc-13"></a>
## `TC-13` Inactive User Timelines
<!-- Timeline Construction |  | What it saves not to write for people who don't come -->
At one house in town the bell hasn't rung since March. Why should Davi fill its tray?

Praça has 300 M accounts, and 50 M come on a given day. Of the 300 followers of an average post, only 200 have a tray. The rest is left out:

| | Trays for all | Trays for active people | Origin |
|---|---:|---:|---|
| Notes at the peak | 340 × 300 = 102,000/s | 68,056/s | calc |
| Of 100,000/s possible | 102 % | 68 % | calc |
| Memory, one copy | 300 M × 12.8 KB = 3.84 TB | 640 GB | calc |

With trays for everybody, more notes would come in than the workers can place, and the queue would grow all evening.

- **Waking up.** When somebody comes back after months, the feed server finds no tray and builds one: 297 lists, the last 20 posts of each, sorted, the first 800 kept. It costs the database 10 ms (set) instead of a tray read of 0.25 ms, and it happens once.
- **Who's active** is a choice about memory. Twitter counted everybody who had logged in within 30 days, and could change that with the space in its cache [[2]](#r2). This page counts 50 M trays, as if the same people came every day. With a rule of 30 days there are more, and each further 10 M trays are 128 GB per copy (calc).

<a id="tc-14"></a>
## `TC-14` Follow, Unfollow & Block
<!-- Timeline Construction |  | Which old notes are added or removed, and when the last check comes -->
Rui follows Marta, and he expects her posts right away. He blocks Caio, and wants to see nothing more of him, also right away. The two are solved in opposite ways:

| Event | In the tray | At the next open |
|---|---|---|
| Rui follows Marta | her last 20 posts are merged into his tray | they're there |
| Rui unfollows Bia | nothing | the filter drops notes whose author he doesn't follow |
| Rui blocks Caio | nothing | the filter drops them, also when a friend shares them |
| Ana deletes 512 | nothing | filling in doesn't find 512, and it's left out |
| Ana makes her account private | nothing | the last look asks whether Rui may see it |

- **Decision: check when reading, don't clean up when writing.** Deleting one post from 200 trays is as much work as posting it. And cleaning alone wouldn't be safe: a note that's still in the queue would arrive after the cleaning.
- **Two checks, for two reasons.** The filter before ranking is quick and works with what the note holds. The last look after filling in uses the post itself: deleted, private, not allowed in this country. If it finds something, the page has 19 posts instead of 20, or the server ranks a few more than 20 and fills the gap with them.
- **For a block, a failed check hides the post.** If the list of blocked people can't be read, showing nothing from unsure sources is better than showing Caio. For most other parts it's the opposite: leave the part out and show the feed.

<a id="tc-15"></a>
## `TC-15` Author Read-Your-Writes
<!-- Timeline Construction |  | Why the author's own post never waits in the queue -->
Everybody else's note may be late. Rui's own bicycle may not: he knows that he has posted it, so he's the only one who can see that it's missing. And he'd post it again.

So each open also reads the author's own last posts from the index `(author, id)`, like one more wall. It costs one more lookup, at the same time as the others. The promise "whoever writes something sees it at once" is called [read-your-writes](../../../distributed-systems/consistency-models/read-your-writes/README.md), and there's a trap in it: if that lookup goes to a copy of the database that's 20 ms behind (set), the post can still be missing. The phone helps out: it shows its own new post by itself until the server's answer contains it.

<a id="co-16"></a>
## `CO-16` Feed Cost per User
<!-- Cost & Choice | What it costs, what may fail | Which part of the feed costs most, and what it is per person -->
What's expensive at a newspaper that makes 500 million papers a day? Neither the trays nor Davi:

```text
$ python3 feed_model.py cost
$  146,000  pictures, 480 KB per open at $0.02 per GB
$   34,308  transfer of the answers
$   29,434  machines that ranking adds
$    9,934  trays, two copies
$    7,569  machines for the rest of an open
$    6,990  seen filters, two copies
$    4,415  cache for the posts of 14 days
$    3,504  posts of one year on disks
$      841  fan-out workers, 6 machines
$  242,994  a month = 5.8 cents per person and year
without pictures $96,994
machines: 54 + 210 for ranking, 54 for trays
```

![Nine bars. Pictures 146,000 dollars a month, transfer of answers 34,308, ranking machines 29,434, trays 9,934, the rest of an open 7,569, seen filters 6,990, and three more below 5,000](./figures/cost.svg)
*Figure 11: What people look at costs most, then what's sent, then the guessing. The part that this page talks about most, the trays, costs a tenth of what's left without the pictures. Computed by feed_model.py from set prices.*

By hand (calc): 640 GB of trays / 24 GB = 26.7, so 27 machines, 54 with the second copy. 54 × $0.252 × 730 hours = $9,934. The cache's own format needs 2 bytes more per note, 720 GB, and that still fits into the same machines, with less reserve ([One Note in 16 Bytes](#en-20)).

- **What the list leaves out**: the machines of the databases for posts and follows, and the services for suggestions and signals. This page doesn't size them, so the real bill is higher.

- **Pictures** are twelve times as many bytes as the answers, but only four times the money. They have a lower price per GB, because large picture networks sell in bulk. If the answers also cost $0.02 per GB, they'd be $12,167, and ranking would move up to second place.
- **Ranking costs three times as much as the trays.** Most of that is the large model, although it scores only 200 posts. Without ranking 54 machines were enough, and it adds 210. It's the line that grows when the product gets better, see [Ranking Stage](#rk-23).
- **The transfer can shrink.** $34,308 is for answers that aren't packed. Packed with gzip, a program that writes repeated parts only once, 35 % are left. That's $14,537 and not 35 % of the money, because the first GB of a month are the most expensive ones, as [Back-of-the-Envelope Math](../../capacity-estimation/back-of-the-envelope-math/README.md#pa-18) shows.

<a id="co-17"></a>
## `CO-17` What May Fail Quietly
<!-- Cost & Choice |  | What Rui still sees when one box of the diagram is gone -->
Iris never says "no paper today". If one of her helpers is missing, she leaves something out. Each box of Figure 6 needs such a sentence, and a time limit after which it applies:

| Box that's gone | What Rui sees | What the server does |
|---|---|---|
| Signals, or a model that's too slow | the newest posts first | after 80 ms it stops ranking and sorts by time |
| Suggestions | only followed accounts | leaves them out after 10 ms |
| Seen filter | some posts twice | goes on without it |
| Walls | nothing new from Lua | uses its last copy in memory |
| One cache server with trays | nothing special | reads the second copy |
| Both copies of a tray | a feed that takes 10 ms longer | rebuilds it from the tables |
| Workers | a feed that slowly gets old | nothing, so somebody has to be alarmed |
| Posts database | posts that are in the cache, no new ones | refuses to accept new posts, with a clear message |

- **The most dangerous row is the workers.** Every request succeeds, all response times are fine, and the feed is an hour old. So the alarm has to hang on the *age of the oldest job*, not on errors.
- **The limits must fit into the promise.** An open takes 46.57 ms, and 5.25 of them are the large model with its signals. Without them 41.32 ms are left. If ranking uses up its whole limit of 80 ms, that makes 121 ms, below the promised 200 (calc).

What happens inside those milliseconds, what does a note look like, and how long does the corridor stay full after a goal?

# Level 3: Under the hood
The same three people as in Level 1, now with milliseconds. The post IDs 511 to 514 stand for long real ones: 512 is `9113016730222597`.

Everything that's measured here ran on a laptop, an Apple M1 Max with Python 3 and its built-in SQLite. These runs show a mechanism. Praça's own times are **set**.

<a id="sm-18"></a>
## `SM-18` Two Posts and One Feed in Slow Motion
<!-- Slow Motion | Four seconds of an evening | Why Rui sees both posts, though one made 200 notes and the other only one -->
At 7:50 Ana handed in her story, at 7:52 Lua pinned her sheet, and at 7:54 Rui rang. A minute there is a second here:

![Twelve steps. Ana's post is stored and its number lies in 200 trays after 321 ms. Two seconds later Lua's post goes onto her own wall only. At four seconds Rui opens his feed, the feed server collects tray and walls, ranks, fetches 20 posts, and 47 ms after the tap he sees both](./figures/slow.svg)
*Figure 12: Watch which places are never touched: Lua's post changes no tray, and Rui's open writes no note. Times printed by slow.py.*

| Time | Who | What happens | In town |
|---|---|---|---|
| 20:00:00.000 | Ana | taps Post | 7:50 |
| .019 | write server | the post and its job are stored in one commit | the story lies in the archive |
| .030 | Ana | sees "posted" | she goes home |
| .319 | worker | the job's turn has come, it reads her followers | Davi picks up the slip |
| .321 | trays | 512 lies in 200 trays, also in Rui's | 7:51 |
| 20:00:02.000 | Lua | taps Post | 7:52 |
| .019 | write server | the post and its job are stored | |
| .320 | wall | a worker has written 513, one entry instead of 20 M | one sheet |
| 20:00:04.000 | Rui | opens his feed | 7:54, "Ding!" |
| .018 | feed server | has tray, walls, suggestions, his lists and what he has seen | Iris at trays and walls |
| .025 | ranking | 1,200 numbers became 20 | she chooses |
| .029 | feed server | has fetched 20 posts, checked them, built the answer | from the archive |
| .047 | Rui | sees Ana's photo, and Lua's concert | the paper |

- **For Ana's followers it took 321 ms.** Nearly all of it is the wait in the queue: 319 to 19, so 300 ms.
- **Lua's entry took 320 ms**, for a hundred thousand times as many people. The feed servers renew their copies of the walls once a second, so by 20:00:03.320 at the latest all of them have it.
- **What if Rui had opened at 0.2 s?** Then he wouldn't have seen 512, and nothing in the answer would have said so. At his next open it's there.
- **What if the queue is long?** Every number in the lower half stays the same. Only 512 is missing. That's why the time of an open says nothing about the health of a feed.

<a id="en-19"></a>
## `EN-19` Crash Points
<!-- Bytes & Structures | What's left behind | What remains after a crash at each step, and who repairs it -->
Davi trips after 120 of 200 notes. Nobody knows how far he got. What now? For each step of the write path there's an answer:

| Crash after | What's left | What repairs it |
|---|---|---|
| the tap, before the commit | nothing | the phone sends again, with the same key for this post, so that it isn't stored twice |
| the commit, before the answer | the post and its job | the phone sends again and gets the ID of the stored post |
| 120 of 200 notes | 120 trays have 512, the job isn't crossed out | another worker does the *whole* job again after 30 s (set) |
| all 200 notes, before crossing out | everything, and a job that looks undone | the same: 200 notes a second time |

Rows 3 and 4 write notes twice. So **a note must be harmless when it comes again**. The worker either looks whether 512 is among the newest notes of the tray, or it writes blindly, and the feed server throws out doubles when it merges. Praça does the second: the merge has to do it anyway, for accounts that cross the line of the walls. The repeated note also lies in the wrong place, above newer ones. That's one reason why the feed server sorts the tray by ID before it merges.

A key that makes a repeated request harmless is called an [idempotency key](../../../apis-backend/correctness-patterns/idempotency/README.md), and a queue that may deliver twice is the normal case, see [Message Queues](../../../distributed-systems/messaging-models/message-queues/README.md).

<a id="en-20"></a>
## `EN-20` One Note in 16 Bytes
<!-- Bytes & Structures |  | What a note holds, and why the same note takes six times the space elsewhere -->
A note says "512, from Ana, a photo". In memory:

```text
$ python3 entry.py
post ID    9113016730222597 = 2026-12-22T20:00:00.019+00:00
            made by write server 5 - its post number 0 in this millisecond
16 bytes   0020603d 8d098005 01e50b70 00000001
cursor     ACBgPY0JgAU = the 8 bytes of the last post shown
exact in JavaScript up to 9007199254740992 - this ID is larger: True - as a double it becomes 9113016730222596
```

![Two rows of 8 bytes. The first is the post ID, the second is split into 4 bytes for the author and 4 for the kind](./figures/note.svg)
*Figure 13: The number alone would be 8 bytes. The other 8 save a trip: the filter can drop an author or a kind of post without asking anybody.*

- **The ID contains the time.** After a leading zero, 48 bits are milliseconds since 1 March 2018 (set). So sorting by ID is sorting by time, and no separate time is needed. By hand: 9,113,016,730,222,597 / 32,768 = 278,107,200,019 ms, that's 8.8 years.
- **It's unique without asking anybody.** Of the other 15 bits, 5 count the posts of one millisecond, and 10 are the number of the write server. Two servers in the same millisecond make different IDs, because their own numbers differ. That's enough for 1,024 servers with 32 posts per millisecond each. The remainder of the division above is 5: write server 5, its post number 0.
- **It's too large for JavaScript.** Its ordinary numbers are exact up to 2^53, about 9.007 × 10^15. This ID is larger, and as such a number it becomes ...596, another post. X warns of the same: always use the string [[13]](#r13).
- **Twitter's note was a bit larger**: the ID of the tweet, the ID of its author, and 4 bytes of marks for "is a retweet" or "is a reply" [[2]](#r2). With 8 bytes for each ID that's 20 (calc).

**How it's stored matters more than what it holds.** The obvious home for a sorted list with 800 entries is a *sorted set* in Redis. Up to 128 entries it's packed closely, above that Redis builds two structures with pointers [[14]](#r14). From the source code of Redis 8.2.2 [[10]](#r10)[[11]](#r11), per entry:

| Part | Bytes | Where from |
|---|---:|---|
| node of the [skip list](../../../data-structures-algorithms/probabilistic-structures/skip-lists/README.md): text pointer, score, way back | 24 | `zskiplistNode` |
| its levels: 1.33 on average × 16 | 21.3 | calc, a further level with probability 1/4 |
| the ID as text, 16 signs + 4 of header | 20 | calc |
| entry in the hash table: key, value, next | 24 | `dictEntry` |
| place in the table | 8 | one pointer |
| **Sum, before the memory manager rounds up** | **97.3** | calc |

97.3 × 800 × 50 M = 3.9 TB instead of 640 GB, six times as much. So the notes should lie packed, and there are two ways:

- **One block of 12.8 KB** that a worker reads, changes and writes back whole. For 16 new bytes the full tray travels twice. At the peak that's 68,056 × 12.8 KB = 871 MB/s in each direction (calc), before the second copy.
- **A Redis list**, which packs its entries into pieces of up to 8 KB by default [[14]](#r14). The worker sends only the 16 bytes, and the cache server puts them in front and cuts off the oldest. Praça does this. Each entry needs 2 bytes more, one for its kind and length and one for the way back [[17]](#r17). So the trays are 50 M × 800 × 18 B = 720 GB and not 640, and each of the 27 machines holds 26.7 GB instead of 23.7 (calc). That still fits into 32 GB, but it eats into the reserve.

<a id="en-21"></a>
## `EN-21` A Real Answer from Bluesky
<!-- Bytes & Structures |  | What a feed answer of a public network holds, and what its cursor is -->
Bluesky's servers answer without a login if you ask for the posts of one account. This is a real answer from 23 December 2026, asked with `limit=1` for the account `bsky.app` [[9]](#r9). It has 3,680 bytes. These are the parts that a feed needs, everything left out is marked with "...":

```text
GET /xrpc/app.bsky.feed.getAuthorFeed?actor=bsky.app&limit=1&filter=posts_no_replies HTTP/1.1
Host: public.api.bsky.app

HTTP/1.1 200 OK
Content-Type: application/json; charset=utf-8
Content-Length: 3680
Cache-Control: public, max-age=30

{"feed":[{
  "post":{"uri":"at://did:plc:4dtbz2ivhp5app3sbntcccxc/app.bsky.feed.post/3n5bsz26p2h22", ...
    "author":{ ... "handle":"status.bsky.app","displayName":"Bluesky Status", ...},
    "record":{"$type":"app.bsky.feed.post","createdAt":"2026-12-22T19:47:19Z", ...
      "text":"We are upgrading servers to install holiday cheer. There may be slight
              delays in posting or post visibility during this time.\n\nstatus.bsky.app"},
    "bookmarkCount":23,"replyCount":26,"repostCount":95,"likeCount":785,"quoteCount":24,
    "indexedAt":"2026-12-22T19:47:19.853Z", ...},
  "reason":{"by":{ ... "handle":"bsky.app","displayName":"Bluesky", ...},
    "uri":"at://did:plc:z72i7hdynmk6r22z27h6tvur/app.bsky.feed.repost/3n5bt42kpwb2j",
    "indexedAt":"2026-12-22T19:49:00.943Z","$type":"app.bsky.feed.defs#reasonRepost"}, ...
 }],
 "cursor":"2026-12-22T19:49:00.744Z"}
```

By chance the post itself is about our subject: "delays in post visibility" are notes in the corridor.

- **`reason`** is there because the account didn't write this post, it shared it. The feed is sorted by the time of the *sharing*, 19:49:00, not of the post, 19:47:19.
- **The text and its author are filled in.** The note behind it is only the address, the `uri`. The five counts are filled in as well, and they're the first thing that's out of date.
- **`cursor` is a time.** It's near the `indexedAt` of the sharing, but not equal to it. If two posts have exactly the same millisecond and the page ends between them, a cursor that's only a time can't say which of the two was shown. An ID that contains the time can.
- **`max-age=30`**: this list is the same for everybody, so a cache may keep it for 30 seconds. A home feed can't be shared like that.

The last part of each address is a number too. Its 13 letters are 64 bits: one zero, 53 bits of microseconds since 1970, and 10 random ones [[12]](#r12). A few lines of Python read the time out of it:

```text
$ python3 entry.py bluesky
post   3n5bsz26p2h22 = 2026-12-22T19:47:19.726093Z
repost 3n5bt42kpwb2j = 2026-12-22T19:49:00.783495Z
cursor in the answer   2026-12-22T19:49:00.744Z
```

<a id="tl-22"></a>
## `TL-22` Timeline Length
<!-- Limits | How much is enough | What 800 notes are good for, and how to get by with a quarter of the memory -->
Rui's tray in town had room for 60 notes. Praça's has 800, because Twitter's had 800 [[2]](#r2). Is that right for Praça?

An average person gets 40 new notes a day, so 800 reach back 20 days. But the average hides the people who follow thousands. As a model, take a skewed distribution with the same mean (lognormal, sigma 1.5): half of the people get fewer than 13 notes a day, and a few get hundreds.

```text
$ python3 trays.py length
half of the people get fewer than 13 new notes a day
notes   memory   reaches back 3 days for
   50     40 GB    56.6 %
  100     80 GB    73.5 %
  200    160 GB    86.2 %
  400    320 GB    94.0 %
  800    640 GB    97.8 %
1,600  1,280 GB    99.3 %
3,200  2,560 GB    99.8 %
800 at most and 7 days at most: 193 notes on average = 154 GB
```

![Two rising curves over the number of notes in a tray. For three days back, 200 notes are enough for 86 percent of the people, 800 for 98 percent](./figures/length.svg)
*Figure 14: Doubling the tray helps less each time and costs the same as everything before. The lines are a model with set values, computed by trays.py, not a measurement of real people.*

One point by hand (calc): 800 notes for 3 days are 267 a day. ln(267 / 13) / 1.5 = 2.0, and in a normal distribution 97.8 % lie below 2.0 times sigma.

- **A second limit saves more than a shorter tray.** "At most 800, and nothing older than 7 days" needs 193 notes on average, 154 GB instead of 640. Hardly anybody notices, since a week-old post rarely wins the ranking. A quiet person needs an exception: always keep the last 50.
- **It saves less with trays of a fixed size.** If each tray reserves 12.8 KB from the start, an empty place costs as much as a full one.
- **Check Twitter's 800 the same way.** The notes of its talk of 2013 give 30 billion deliveries a day and 150 M active users [[2]](#r2). That's 200 a day for each (calc), so 800 were 4 days. One copy of all trays would be 150 M × 800 × 20 B = 2.4 TB, close to the "couple of terabytes" of the notes. But they also say that everything is kept three times, and that makes 7.2 TB. The two don't fit together. Perhaps many trays weren't full, but the notes don't say so.

<a id="rk-23"></a>
## `RK-23` Ranking Stage
<!-- Ranking | Sorting by a guess | How a score is made, why there are two models, and what happens when one is late -->
Iris knows that Rui likes Bia's news and laughs at old jokes only once. A model turns that into numbers: the probability that Rui will like a post, and that he'll comment on it. Then a formula makes one score of them, here (set):

score = (P(like) + 4 × P(comment)) × 0.5^(hours / 12)

```text
$ python3 feed_model.py score
0.589  Bia's news, 3 hours old: (0.30 + 4 x 0.10) x 0.5^(3/12)
0.550  Ana's photo, 4 seconds old: (0.35 + 4 x 0.05) x 0.5^(0/12)
0.240  Lua's photo, 2 seconds old: (0.20 + 4 x 0.01) x 0.5^(0/12)
0.062  Bia's joke, 2 days old: (0.60 + 4 x 0.10) x 0.5^(48/12)
```

- **The 4 is a decision, not a fact.** Somebody at Praça decided that a comment is worth four likes. Change it, and everybody's feed changes. The models only guess how probable each action is.
- **Old posts lose half of their score every 12 hours.** Bia's joke has the best guess of all, 1.0, and after 48 hours a sixteenth of it is left.
- **Ana's photo is new, so there's little to know about it.** Its guess comes from how Rui treated her earlier posts, not from the likes of this one.

**Two models, because the good one is expensive.** The large model costs 100 µs per post. For all 560 it would be 56 ms of CPU instead of 20. The small one, 2 µs, only has to get one thing right: the 20 best should be among the 200 that it lets through. Facebook described the same steps in 2021: more than 1,000 posts per person, a lightweight model that keeps about 500, then a stronger one that scores each of them [[6]](#r6).

**A limit of 80 ms.** When the signals come late or the models are slow, the feed server stops ranking and shows the newest first. Rui gets a plainer paper, at once. Two things belong to it:

- **Count these answers.** If 1 % becomes 30 %, the feed works and the product is broken.
- **Really stop the work.** If the ranking goes on calculating for answers that nobody waits for any more, it never catches up. The limit travels with the request, so that late work is thrown away unseen.

At the end come rules that no score knows: not three posts in a row by the same author, not only suggestions, a place for ads. How the models learn is the subject of [Feed Ranking](../../../internet-platforms/social-platforms/feed-ranking/README.md).

<a id="rk-24"></a>
## `RK-24` Seen-Post Filter
<!-- Ranking |  | How to remember 4,000 posts per person in 9 KB, and what it costs -->
Iris took out 41 stories that Rui had read. For that, somebody has to remember what everybody has read. Rui is shown 200 places a day. How long does the memory have to be?

Only as long as a post can come back. A tray reaches back 20 days, so 20 × 200 = 4,000 posts. Written down as plain IDs that's 32 KB per person, two and a half times his tray. A [Bloom filter](../../../data-structures-algorithms/probabilistic-structures/bloom-filters/README.md) needs much less. It's a row of bits: for each seen post seven places in it are set to 1. If all seven places of a new post are 1 already, it "was probably seen". One such filter for 4,000 posts that errs once in 100 times has −ln(0.01) / ln(2)² × 4,000 / 8 = 4,793 B (calc).

But a filter **can't forget**: nobody can take a single post out of the bits. It would fill up, and err more every week. So a person gets several small filters, one for each ten days, and the oldest is thrown away. How many?

```text
$ python3 feed_model.py seen
per person  all people  new posts hidden  what is kept
  32,000 B    1,600 GB            0.00 %  4,000 plain IDs
   4,793 B      240 GB            1.00 %  1 filter for 4,000
   4,793 B      240 GB            1.99 %  2 filters for 2,000 each
   8,904 B      445 GB            1.00 %  3 filters for 2,000 each, more exact
```

- **Two aren't enough.** On the day after the change they remember only ten days, while the tray reaches back 20. Posts that Rui has seen come back. And each of the two may err, so together they hide 2 % of the new posts: 1 − 0.99².
- **Decision: three filters**, the current one and two full ones. They never remember less than 20 days. For 1 % in all, each may err once in 300 times. By hand (calc): −ln(1/300) / ln(2)² = 11.87 bits per post, × 2,000 / 8 = 2,968 B, and three of them are 8,904 B. That's nearly as much as his tray, and still less than a third of the plain IDs. (For the smaller error each post gets eight places instead of seven.)
- **It errs on one side only.** A post that was shown is always recognized. But 1 in 100 new posts is taken for a seen one, and Rui never gets it. For a feed that's fine. For a mailbox it wouldn't be.
- **What does "seen" mean?** Not "sent". The phone reports which posts were on the screen for at least a second (set), a few at a time. If the server marked all 20 as seen when it sends them, the ones that Rui never scrolled to would be gone.

<a id="lc-25"></a>
## `LC-25` Like Counters
<!-- Limits |  | Why 400,000 likes can't all add 1 to the same row -->
Lua's photo gets 400,000 likes in its first hour, a tenth of them in the busiest minute (set): 40,000 / 60 = 667 likes/s. Each like is two facts. "Rui likes 513" must be kept exactly, so that he can take it back. "513 has 214,807 likes" is only for looking at.

- **The rows of the likes are no problem.** Each one is a new row `(post, who)`, and they don't disturb each other.
- **The number is one.** If every like changes the same row, each waits for the commit of the one before. With 5 ms per commit (set) that's 200/s at most, and 667 arrive.
- **The cure: collect, then add.** A program counts in memory and adds the sum once a second: `likes = likes + 667`, one commit. The number is up to a second late, and nobody can tell.
- **A crash loses up to one second of counting.** So once a day the number is counted again from the rows, which are the truth.

In the feed the exact number doesn't matter either. It says "214 K", and the phone adds Rui's own like by itself.

<a id="fa-26"></a>
## `FA-26` Fan-Out Backlog
<!-- Failures | When the corridor fills | How long a goal of five minutes is felt, and which cure works at once -->
Davi was 36 minutes behind. How far behind is Praça in the evening of a match? The workers manage 100,000 notes/s, so 500 posts/s. During the match 450 come in, and for five minutes after each goal 1,200 (set):

```text
$ python3 evening.py
21:00    341 posts/s   68,200 notes/s  a note waits   0.0 min
21:23    450 posts/s   90,000 notes/s  a note waits   0.0 min
21:28  1,200 posts/s  240,000 notes/s  a note waits   7.0 min
22:10    450 posts/s   90,000 notes/s  a note waits   2.8 min
22:15  1,200 posts/s  240,000 notes/s  a note waits   9.8 min
22:45    450 posts/s   90,000 notes/s  a note waits   6.8 min
23:03    341 posts/s   68,200 notes/s  a note waits   1.0 min
23:06  the corridor is empty
```

![A line that rises to 7 minutes within five minutes after the first goal, falls slowly to 2.8, rises to 9.8 after the second goal, and reaches zero at six minutes past eleven](./figures/evening.svg)
*Figure 15: Up in five minutes, down in an hour. The second goal comes before the first one is worked off. Computed by evening.py.*

By hand (calc): a goal brings 1,200 × 200 = 240,000 notes/s, 140,000 more than fit. After 300 s, 42 M notes are waiting, and at 100,000/s that's 420 s, 7 minutes.

**Why it falls so slowly.** During the match only 100,000 − 90,000 = 10,000 notes/s are to spare. For 42 M notes that would take 70 minutes. A system that's 90 % busy catches up ten times as slowly as it could if nothing else came in. And a crowd that doesn't go away is worse than a goal:

```text
$ python3 evening.py steady
posts/s   waiting after 90 minutes
   300        0 min
   400        0 min
   500        0 min
   550        9 min
   600       18 min
   800       54 min
 1,000       90 min
 1,200      126 min
```

At 500 posts/s it just fits, and above that the queue grows as long as the crowd stays. It never settles.

![A long sorting room around 1900. In the middle hang rows of open mail bags in a frame. On the left men stand at racks with compartments and put letters into them](./figures/sorting-room.jpg)
*Figure 16: Fan-out before computers: the General Post Office in Wellington around 1900. The open bags in the middle and the racks on the left are the lists: one place for each destination. What a man still holds in his hand is the queue. Here everybody in the room can see how much is left. A queue of jobs is invisible, so it needs a number. Photo: Archives New Zealand from New Zealand, [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0), [source](https://commons.wikimedia.org/wiki/File:General_Post_Office_mail_sorting_room,_Wellington_c.1900s.jpg). Scaled down.*

What helps, sorted by the longest wait that's left:

```text
$ python3 evening.py cures
  9.8 min  nothing
  0.0 min  open apps first, 30 of 200: for them
  1.0 min  twice the workers
  3.4 min  30 % fewer notes: a lower line for walls
```

- **Open apps first** is Davi's pile for those who are awake. If 30 of the 200 followers have had the app open in the last ten minutes (set), their notes are 1,200 × 30 = 36,000/s, and that always fits. The work stays the same, and for everybody else it even takes a bit longer. But they aren't looking.
- **Twice the workers** is 6 more machines, at most $841 a month. The 54 machines with the trays can take it: at 200,000 notes/s, each written into two copies, a machine gets 7,400 notes/s (calc). Each is two commands, one that pushes and one that cuts off the oldest, so 14,800/s. Redis's documentation shows a test run with 188,324 pushes a second, for one key with tiny values and without naming the machine [[16]](#r16). So there's room, and how much must be measured on the real machine. But the workers help only if they're running *before* the goal. For the larger crowd of a final it's not enough, and then the order counts.
- **A lower line for walls** takes the largest accounts out of the queue, and so 30 % of the notes (set). It can be a switch for such evenings.
- **Not on the list: dropping notes.** It's possible, since trays aren't the truth. But then it must be the notes of people who aren't there, and their trays must be marked as incomplete, so that the next open rebuilds them.

<a id="fa-27"></a>
## `FA-27` Timeline Cache Loss
<!-- Failures |  | What happens if all 50 million trays are gone at once -->
One tray on the floor is ten minutes of work for Iris, and for Praça 10 ms. The question is how many fall at once. The database can rebuild 10,000 trays a second (set). That's a strong one: 10,000 × 297 lists = 3.0 M lookups/s (calc), more than half of what a feed without any trays would need. With a weaker one, everything below takes longer.

- **One of the 27 machines, with its copy**: 17,000 / 27 = 630 opens/s find no tray, at first. All are rebuilt on the spot. Rui waits 10 ms longer.
- **All of them**, for example after a wrong command or a bad update: 17,000 opens/s need a tray, and 10,000 get one.

```text
$ python3 trays.py rebuild
minute   opens refused   trays missing
   0      41.2 %         100.0 %
  10      29.2 %          88.0 %
  20      17.2 %          76.0 %
  30       5.2 %          64.0 %
  40       0.0 %          52.4 %
  60       0.0 %          34.8 %
nobody is refused after 34 minutes, 99 % of the trays are back after 234
one of 27 servers without a copy: 630 openings/s without a tray, all served
```

![Two falling curves. The share of missing trays falls from 100 percent to 59 after 34 minutes and to 10 after two hours. The share of refused openings falls from 41 percent to zero after 34 minutes](./figures/refill.svg)
*Figure 17: The crowd is served long before the trays are back. As soon as 41 % are rebuilt, the opens that still find no tray are few enough for the database. In this model all people open equally often. Computed by trays.py.*

By hand (calc): refusing ends when only 10,000 of 17,000 opens a second still miss their tray, a share of 58.8 %. Until then 41.2 % of 50 M = 20.6 M trays are rebuilt, and at 10,000/s that takes 2,059 s, 34 minutes.

- **Rebuild on open, never "all now".** 50 M trays at 10,000/s are 83 minutes, and most of them for people who aren't there. If the program rebuilds from top to bottom, those who ring wait behind those who sleep.
- **A limit protects the database.** Without one, 17,000 rebuilds a second hit a database that can do 10,000. Then all get slower, phones ask again, and in the end nobody gets a tray. The 41 % that are refused see the walls and suggestions instead, with a note that more is coming.
- **New notes keep arriving during a rebuild.** If the worker writes 514 into the tray while the old posts are being collected, and the finished list then replaces the tray, 514 is gone. The rebuild has to merge, not replace.
- **A tray must be able to say "I'm not complete".** After the loss a worker puts one new note into an empty tray. Now it exists, with one note, and looks healthy. So each tray carries a mark that only a rebuild sets.

[Cache Stampede](../../cache-operations/cache-stampede/README.md) has the general rules for a crowd in front of an empty cache.

<a id="mr-28"></a>
## `MR-28` Multi-Region Feed
<!-- Failures |  | What crosses the ocean when followers live on three continents -->
Praça opens newsrooms on two more continents. Rui's tray lies where Rui lives. Ana's followers live everywhere. Does Davi send 200 letters across the ocean?

No: **one per region**. The post itself is copied to all regions, as it has to be readable there anyway (without its pictures, which the picture network brings to each region), and each region does its own round for the followers who live there. Across the ocean go 116 posts/s × 2 KB × 2 other regions = 464 KB/s on average (calc), as little as one video.

- **Order isn't guaranteed.** Bia answers Ana's photo from another continent. Bia's answer can reach a tray before the photo does. Twitter told in 2013 that replies often arrived before the famous tweet they belonged to [[2]](#r2). The feed server leaves out an answer whose original it can't find, or fetches the original.
- **If a region fails**, its people are sent to another one, where their trays don't exist. That's the loss of all trays of a region at once: 17,000 / 3 = 5,667 opens/s, below the 10,000 that can be rebuilt (calc, for three equal regions).
- **At 100 times the size** Rui's tray isn't the problem, it's as long as before. Ranking breaks first, since it grows with every open *and* with every improvement of the model.

<a id="rc-29"></a>
## `RC-29` Twitter, World Cup 2010 to 143,199 Tweets a Second
<!-- Real Cases | What really happened | How a site that went down during matches later took a record without a blip -->
**What people saw.** During the World Cup in the summer of 2010, Twitter was unavailable again and again for short periods. Its engineers wrote later that the flood of tweets came with "every shot on goal, penalty kick and yellow or red card" [[1]](#r1). They worked through the nights.

**What happened inside.** One large program did everything, from the pages to the raw database, and about 200 engineers worked on it. Each of its processes served one request at a time, and one machine managed 200 to 300 requests a second. The tweets were stored by time: one database took all new ones until it was full, then the next. So every rush of tweets had to pass through a single server, and most of the reading fell on a few [[1]](#r1).

| When | What |
|---|---|
| Summer 2010 | short outages during the matches |
| after it | the decision to take the program apart: services of their own, on another platform (the JVM), tweets spread over many databases |
| 2013 | 10,000 to 20,000 requests a second per machine. 5 to 12 times fewer machines for the site [[1]](#r1) |
| July 2013 | public notes of a talk: trays of 800 in Redis, 30 billion deliveries a day, to deliver a tweet to 1 M followers takes 3.5 s in the median. At p99 it can take up to 5 minutes, and the notes give the same 5 minutes for a singer with 31 M followers [[2]](#r2) |
| 3 August 2013, 11:21:50 in Japan | "Castle in the Sky" on television: 143,199 tweets in one second, 25 times the average, and no blip [[1]](#r1) |

**The cause**, in the words of the report, was a storage that "had reached the limit of throughput", and hot spots of reading and writing in the databases. Spreading the tweets over many databases removed the single server, and it had a price. Counting up by one no longer worked for tweet IDs, so Twitter built **Snowflake**, which makes IDs without a database that counts.

**What it teaches.** 500 M tweets a day are 5,787/s on average (calc), and the record was 25 times that. A feed isn't built for the average day. The same notes of 2013 list a next step, still in progress at that time: no more fan-out for the most famous accounts, whose tweets are merged when reading. It was to save "10s of percents" of the computing [[2]](#r2). The company's own talk is the source, but we have only a listener's notes of it.

*In town*: the newspaper gave the corridor, the archive and the counter hands of their own, and began to plan a wall for Lua.

<a id="rc-30"></a>
## `RC-30` Bluesky's Lossy Timelines, 2025
<!-- Real Cases |  | Why a network throws notes away on purpose, and its slowest rounds got 96 % faster -->
**What people saw.** The report tells it from the inside only: for large accounts, the slowest rounds took 5 to 10 minutes until the post lay in all trays [[3]](#r3).

**What happened inside.** Bluesky's trays are rows in a database that's spread over hundreds of parts, each with tens of thousands of trays. A few people follow *hundreds of thousands* of accounts. Hundreds of notes a second went into their trays, more than anybody could read. That kept one part of the database busy, and all other trays on it had to wait.

Slow trays can hold up a whole round, because of the way the work was cut up. Each page of 10,000 followers waits for its slowest worker before the next page begins:

| Step for an account with 2,000,000 followers | Time | Origin |
|---|---:|---|
| one note | 0.6 ms on average, up to 15 ms at p99 | [[3]](#r3) |
| all notes one after the other | 2,000,000 × 0.6 ms = 20 minutes | [[3]](#r3), calc |
| 1,000 at the same time | 1.2 s | [[3]](#r3), calc |
| a page of 10,000 followers has about 100 slow notes. Worst case: one worker gets them all | 100 × 15 ms = 1.5 s | [[3]](#r3) |
| worst case for the whole round: that happens on all 200 pages | 5 minutes | [[3]](#r3) |

**The cause**: the system had no limit of its own for the work that one person could cause by following people. Rules and moderation were meant to stop that, and they take time [[3]](#r3).

**What was changed.** Above a "reasonable limit" of followed accounts, notes are dropped at random, and more of them the further somebody is above it. With a limit of 2,000, which is the example in the report, and 8,000 followed accounts, 2,000 / 8,000 = 25 % of the notes are written, and 75 % are dropped. Asking for the number of follows before each note would have been a million extra questions a second, so each worker keeps the list of these accounts in memory and renews it every 30 seconds. Afterwards the hot parts of the database were gone, and the p99 of a whole round fell by over 96 %, from 5 to 10 minutes to under 10 seconds [[3]](#r3).

*In town*: somebody claims to know every single person. Davi puts only every fourth note into that tray, and all others get theirs in time.

<a id="rc-31"></a>
## `RC-31` Bluesky Outage, April 2026
<!-- Real Cases |  | How a forgotten limit in the step "fill in" took a network down for half of its users -->
**What people saw.** On Monday, 6 April 2026, Bluesky was down again and again for about half of its users, for about 8 hours. Short dips had begun on the weekend. Only one of its data centers was affected, the one in which a new service ran [[4]](#r4).

**What happened inside.** It was the last step of a feed: numbers come in, posts go out. A request normally asks for 1 to 50 posts. The new internal service asked rarely, less than three times a second, but sometimes for 15,000 to 20,000 posts at once.

![A new service sends one request with 20,000 IDs to the data plane, which opens up to 20,000 connections at once to memcached](./figures/ports.svg)
*Figure 18: The number of requests looked harmless. What counted was the number of posts in one request.*

The program started a small task of its own for each post, and each opened a connection to the cache, *memcached*. Up to 1,000 connections were kept for later, the others were closed again. A closed connection keeps its *port*, its number on the machine, for a while. There are at most about 65,000 of them, and by default Linux gives out only 28,232, from 32,768 to 60,999 [[15]](#r15). When none was left, this stood in the log [[4]](#r4):

```json
{
  "time": "2026-04-03T22:16:07.944910324Z",
  "level": "ERROR",
  "msg": "failed to set post cache item",
  "uri": "at://did:plc:mhvcx2z27zq2jtb3i7f5beb7/app.bsky.feed.post/3mim4uloar22m",
  "error": "dial tcp 127.32.0.1:0->127.0.0.1:11211: bind: address already in use"
}
```

| When | What [[4]](#r4) |
|---|---|
| the week before | the new service goes live |
| Saturday, 4 April | the first alarm. Lines like the one above are found in the log (its time is Friday evening in UTC). It names the cache for posts, but the caches for users and counters report errors as well, since all share the same ports. So nobody can see which call is the cause |
| Monday, 6 April | every failed lookup writes a line into the log, and the program attempts millions a second. It needs about ten times as many system threads, 1,500 instead of 150. That makes the cleaning of its memory slow, requests stall, and with tightly set memory limits it runs out of memory and restarts. The old ports are still taken. It starts again from the beginning |
| Monday | stopgap: each connection uses a random address of its own machine, so there are enough ports. It was removed after the real repair |
| Wednesday | the real cause is found and fixed |

**The cause** was one missing line. The *data plane* is the service that fetches posts from cache and database. Each of its functions limits how many lookups one request may run at the same time. This one didn't, as the only one in the whole system. The report shows the place with a comment [[4]](#r4):

```go
var group errgroup.Group
// group.SetLimit(50) <-- this was the critical missing line!
for ndx, uri := range uris {
```

**What it teaches.** Limit the *size* of a request as well as the number. A limit on the way in ("at most 100 IDs") would have been a second wall. And count how much each customer of a service asks for: the report says that this number was missing, and that it added to the confusion.

*In town*: one helper comes to the archive with a list of 20,000 stories. The archive sends out a person for each of them, all at once, and nobody gets through the door any more.

<a id="rc-32"></a>
## `RC-32` For You: 220 Seconds of CPU
<!-- Real Cases |  | What Twitter and Facebook have published about the work behind one open -->
**What people saw.** In 2023 Twitter published a large part of the program behind its "For you" feed, with an article that gives numbers [[5]](#r5). Facebook had described its own in 2021 [[6]](#r6). They let us check Praça:

| | Praça (set) | Twitter 2023 [[5]](#r5) | Facebook 2021 [[6]](#r6) |
|---|---|---|---|
| Collected per open | 1,200 | about 1,500 out of hundreds of millions | more than 1,000 per person and day |
| From accounts that you don't follow | 340 | half of what's shown, on average | not in this article |
| Large model scores | 200 | about 1,500, with 48 M parameters | about 500 |
| Opens a day | 500 M | about 5 billion runs | not in this article |
| Time | 17 ms in the servers | under 1.5 s on average | "the second or so" of loading |
| CPU per open | 24.82 ms | 220 s for the whole run | not in this article |

**What happens inside** is the same way as here: collect, score, filter, mix. Twitter put the check for blocked and muted accounts *after* the scoring, together with rules such as "not too many posts in a row by one author".

**Does the last row fit?** 220 s of CPU in 1.5 s means that about 147 cores work for one open at the same time. The article says it too: nearly 150 times the time that you wait. Multiplied by 5 billion runs a day, it makes 1.1 × 10^12 s of CPU a day, or 12.7 million cores that are busy around the clock (calc). That's a very large number for one feature. The article doesn't say how the 220 s were measured. So take it as "choosing can cost far more than reading a list", and not as a value for your own plan.

**Reading instead of writing.** Facebook's system for this step, Multifeed, has no trays at all. As described in 2015, it asks when the feed is opened: about 20 machines, the *leaves*, together keep the latest actions of all people in memory. An *aggregator* asks all 20, then ranks. When the two kinds of machines were separated, so that each could be bought with the right mix of memory and cores, the article reports 40 % better efficiency for memory and CPU together, and 10 % less waiting at the aggregator [[7]](#r7). It's the opposite decision to Twitter's trays of 2013: nothing to fan out, and more to do for each open.

**Twitter moved away from its trays, too.** The article of 2023 says that it had "recently stopped using Fanout Service", the 12-year-old service that supplied the tweets of followed accounts from a cache for each user [[5]](#r5). The article gives no reason. Our reading: if each open costs 220 s of CPU anyway, it matters little what a prepared list saves. So trays are a good answer for a feed that's sorted by time or ranked cheaply, as in Praça, and not a law.

*In town*: Iris no longer sorts alone. For each paper 147 colleagues sit down and discuss 1,500 stories, for a second and a half.

# Build your own
A feed for a town, in five steps with Python 3.9 or later. It needs nothing else, because SQLite comes with it. The lines in capital letters are SQL, the language of databases: `SELECT id FROM post WHERE author = 'Ana'` means "give me the numbers of all posts by Ana". Put all files into one folder, and name them exactly `step1.py` to `step5.py`: each step imports the ones before it.

<a id="by-33"></a>
## `BY-33` News Feed in Five Steps
<!-- Build Your Own | From one question to a ranked feed | A feed with trays, walls, a cursor and a score that you can type along -->
**Step 1: ask everybody.** This is Iris without trays. One question to the database finds the newest posts of all people whom Rui follows. For a small town it's all you need.

```python
# Step 1: ask everybody. No trays yet. Run: python3 step1.py
import sqlite3
db = sqlite3.connect(":memory:")
db.executescript("""
CREATE TABLE post(id INTEGER PRIMARY KEY, author TEXT, text TEXT, hour REAL DEFAULT 0);
CREATE INDEX by_author ON post(author, id);
CREATE TABLE follow(who TEXT, whom TEXT, PRIMARY KEY(who, whom));
CREATE INDEX by_whom ON follow(whom, who);""")

def follow(who, *whom):
    db.executemany("INSERT OR IGNORE INTO follow VALUES(?, ?)", [(who, w) for w in whom])

def write(author, text, hour=0):
    return db.execute("INSERT INTO post(author, text, hour) VALUES(?, ?, ?)", (author, text, hour)).lastrowid

def ask_everybody(who, n=3):
    return db.execute("""SELECT p.id, p.author, p.text FROM follow f JOIN post p ON p.author = f.whom
                         WHERE f.who = ? ORDER BY p.id DESC LIMIT ?""", (who, n)).fetchall()

def show(rows):
    for r in rows: print("  ", *r[:3])

follow("Rui", "Ana", "Bia", "Caio", "Lua")
follow("Eva", "Ana", "Lua")
db.execute("INSERT INTO post VALUES(508, 'Bia', 'The library has new chairs', -30)")      # so that Ana gets 512
OLD = [("Bia", "Fresh bread at ten", -9), ("Caio", "Who buys my car?", -7), ("Bia", "The bridge is closed", -3)]
NEW = [("Ana", "Sunrise over the harbor", 0), ("Lua", "Concert tonight, on the square", 0)]

if __name__ == "__main__":
    for p in OLD + NEW: write(*p)
    print("Rui's feed"); show(ask_everybody("Rui"))
```

```text
$ python3 step1.py
Rui's feed
   513 Lua Concert tonight, on the square
   512 Ana Sunrise over the harbor
   511 Bia The bridge is closed
```

**Step 2: trays.** Whoever posts puts the number into the trays of all followers. Opening a feed is now one look into a tray and one question to the archive. Look at the last line of `fill_in`: the database returns posts in any order it likes, so they have to be put back into the order of the tray.

```python
# Step 2: a tray per person. Whoever posts puts the number into the trays. Run: python3 step2.py
from collections import defaultdict, deque
from step1 import NEW, OLD, db, show, write

trays = defaultdict(lambda: deque(maxlen=800))       # newest note first, note 801 falls out
notes = 0

def followers(author):
    return [w for (w,) in db.execute("SELECT who FROM follow WHERE whom = ?", (author,))]

def post(author, text, hour=0):
    global notes
    pid = write(author, text, hour)                  # the story, once
    for who in followers(author):                    # its number, once per follower
        trays[who].appendleft((pid, author)); notes += 1
    return pid

def fill_in(ids):                                    # fetch the stories last, all in one question
    marks = ",".join("?" * len(ids))
    found = {r[0]: r for r in db.execute(f"SELECT id, author, text FROM post WHERE id IN ({marks})", ids)}
    return [found[i] for i in ids if i in found]     # IN has no order, and a deleted post is simply missing

if __name__ == "__main__":
    for p in OLD + NEW: post(*p)
    print("Rui's tray", [pid for pid, _ in trays["Rui"]])
    show(fill_in([pid for pid, _ in trays["Rui"]][:3]))
    print(len(OLD + NEW), "posts,", notes, "notes")
```

```text
$ python3 step2.py
Rui's tray [513, 512, 511, 510, 509]
   513 Lua Concert tonight, on the square
   512 Ana Sunrise over the harbor
   511 Bia The bridge is closed
5 posts, 7 notes
```

Five posts made 7 notes: Rui follows all four authors, five notes. Eva follows Ana and Lua, two.

**Step 3: walls, and a last look.** Lua gets 5,000 fans. Her post goes onto her wall, and `merge` puts tray and walls together. It needs sorted lists, so the tray is sorted first. Rui has blocked Caio, but Caio's 510 is still in the tray. It's dropped while reading.

```python
# Step 3: walls for famous people, and a last look before anything is shown. Run: python3 step3.py
from heapq import merge
from step1 import NEW, OLD, db, follow, show, write
from step2 import fill_in, followers, trays

LINE = 1_000                                         # more followers than this: a wall
walls, blocked, work = {}, {"Rui": {"Caio"}}, {"notes": 0}

def famous(author):
    return db.execute("SELECT count(*) FROM follow WHERE whom = ?", (author,)).fetchone()[0] > LINE

def post(author, text, hour=0):
    pid = write(author, text, hour)
    if famous(author):
        walls.setdefault(author, []).insert(0, (pid, author)); work["notes"] += 1
    else:
        for who in followers(author):
            trays[who].appendleft((pid, author)); work["notes"] += 1
    return pid

def candidates(who):
    mine = {w for (w,) in db.execute("SELECT whom FROM follow WHERE who = ?", (who,))}
    tray = sorted(trays[who], reverse=True)          # with many workers, an old note can land on top of a new one
    notes = merge(tray, *(walls[a] for a in walls if a in mine), reverse=True)
    notes = dict.fromkeys(notes)                     # an author who crosses the line lies in both, for a while
    return [(pid, a) for pid, a in notes if a not in blocked.get(who, ())]

def feed(who, n=3):
    return fill_in([pid for pid, _ in candidates(who)[:n]])

if __name__ == "__main__":
    for i in range(5_000): follow(f"fan{i}", "Lua")
    for p in OLD + NEW: post(*p)
    print("Rui's tray", [pid for pid, _ in trays["Rui"]], " Lua's wall", [pid for pid, _ in walls["Lua"]])
    show(feed("Rui"))
    print("notes written:", work["notes"], " without the wall:", work["notes"] - 1 + 5_002)
```

```text
$ python3 step3.py
Rui's tray [512, 511, 510, 509]  Lua's wall [513]
   513 Lua Concert tonight, on the square
   512 Ana Sunrise over the harbor
   511 Bia The bridge is closed
notes written: 6  without the wall: 5007
```

Without the wall, Lua's one post would have cost 5,002 notes: her 5,000 fans, Rui and Eva.

**Step 4: scrolling.** Rui reads page 1. Ana posts again. Now he asks for page 2, once by position and once by cursor:

```python
# Step 4: scrolling while others post. Position or cursor? Run: python3 step4.py
from step1 import NEW, OLD
from step2 import fill_in
from step3 import candidates, post, walls

def page_by_position(who, start, n=2):
    return fill_in([pid for pid, _ in candidates(who)[start:start + n]])

def page_by_cursor(who, before=None, n=2):           # before = the last number that was shown
    ids = [pid for pid, _ in candidates(who) if before is None or pid < before][:n]
    return fill_in(ids), ids[-1] if ids else None

if __name__ == "__main__":
    for p in OLD + NEW: post(*p)
    first, cursor = page_by_cursor("Rui")
    print("page 1            ", [r[0] for r in first], " cursor", cursor)
    post("Ana", "Now the sun is up")                 # arrives while Rui reads page 1
    print("page 2 by position", [r[0] for r in page_by_position("Rui", 2)])
    print("page 2 by cursor  ", [r[0] for r in page_by_cursor("Rui", cursor)[0]])
```

```text
$ python3 step4.py
page 1             [513, 512]  cursor 512
page 2 by position [512, 511]
page 2 by cursor   [511, 509]
```

By position he gets 512 for the second time. By cursor he gets what comes next. Caio's 510 is missing in both, as it should be.

**Step 5: the best first.** A score from two signals: how often Rui has liked this author, and the age of the post. What was shown isn't shown again. And if the model is down, the newest come first.

```python
# Step 5: the best first, and nothing twice. Run: python3 step5.py
from step1 import NEW, OLD, db
from step2 import fill_in
from step3 import candidates, post

likes = {("Rui", "Ana"): 0.50, ("Rui", "Bia"): 0.60, ("Rui", "Lua"): 0.20}     # how often he liked theirs
seen = {}

def score(who, author, hour, now=0):
    return likes.get((who, author), 0.05) * 0.5 ** ((now - hour) / 12)           # half as much after 12 hours

def ranked(who, n=2, model_works=True):
    old = seen.setdefault(who, set())
    fresh = [(pid, a) for pid, a in candidates(who) if pid not in old]
    if model_works:
        hours = dict(db.execute("SELECT id, hour FROM post"))
        fresh.sort(key=lambda note: score(who, note[1], hours[note[0]]), reverse=True)
    ids = [pid for pid, _ in fresh[:n]]              # without the model: the newest first, as they lie there
    old.update(ids)
    return fill_in(ids)

if __name__ == "__main__":
    for p in OLD + NEW: post(*p)
    print("1st opening", [f"{r[0]} {r[1]}" for r in ranked("Rui")])
    print("2nd opening", [f"{r[0]} {r[1]}" for r in ranked("Rui")])
    print("3rd opening", [f"{r[0]} {r[1]}" for r in ranked("Rui")], "- he has seen it all")
    seen.clear()
    print("model down ", [f"{r[0]} {r[1]}" for r in ranked("Rui", model_works=False)])
```

```text
$ python3 step5.py
1st opening ['511 Bia', '512 Ana']
2nd opening ['509 Bia', '513 Lua']
3rd opening [] - he has seen it all
model down  ['513 Lua', '512 Ana']
```

The bridge, three hours old, wins against Ana's fresh photo: 0.60 × 0.5^(3/12) = 0.505 against 0.50. And at the third opening the feed is empty. That's the dry feed of [Load Estimates](#le-07).

**How much do the trays save?** The same question on more data: 20,000 authors, 400,000 posts, measured on an Apple M1 Max, everything in memory. Expected: the tray stays the same, and asking grows with the number of followed people.

```text
$ python3 bench.py
followed   tray, ms   ask everybody, ms
    10      0.031          0.085
    30      0.042          0.214
   100      0.050          0.726
   300      0.050          2.231
 1,000      0.051          8.121
```

![Two lines over the number of followed people. Reading the tray stays near zero, asking everybody grows to more than 8 milliseconds at 1,000 people](./figures/bench.svg)
*Figure 19: One tray costs the same for everybody. Asking gets more expensive with every person that Rui follows. Measured by build/bench.py on an Apple M1 Max, medians of 200 openings.*

The difference would be larger in a real system, where the 300 lists lie on many machines and each question is a trip.

<a id="by-34"></a>
## `BY-34` Break It
<!-- Build Your Own |  | Lose all trays, and see which fault makes no noise -->
Now let the trays fall. A town with 2,000 people who follow 50 others each, and 20,000 posts. Then `trays.clear()`:

```python
# Break it: all trays are gone. Rebuild one, then a thousand. Run: python3 break1.py
import random
from step1 import NEW, OLD, db, follow, show
from step2 import trays
from step3 import famous, feed, post
rows = 0

def rebuild(who, keep=800, meanwhile=None, union=True):
    global rows
    lists = [db.execute("SELECT id, author FROM post WHERE author = ? ORDER BY id DESC LIMIT 20", (a,)).fetchall()
             for (a,) in db.execute("SELECT whom FROM follow WHERE who = ?", (who,)).fetchall() if not famous(a)]
    rows += sum(len(found) + 1 for found in lists)           # each followed person costs one search in the index
    if meanwhile: meanwhile()                                # somebody posts while we're collecting
    found = {note for one in lists for note in one}
    if union: found |= set(trays[who])                       # keep what arrived in the meantime
    trays[who].clear(); trays[who].extend(sorted(found, reverse=True)[:keep])

if __name__ == "__main__":
    r = random.Random(7); town = [f"p{i}" for i in range(2_000)]
    for i in range(5_000): follow(f"fan{i}", "Lua")
    for who in town: follow(who, *r.sample(town, 50))
    for i in range(20_000): post(r.choice(town), f"news {i}")
    for p in OLD + NEW: post(*p)
    trays.clear()
    print("all trays gone, Rui sees"); show(feed("Rui"))
    rebuild("Rui"); print("rebuilt, Rui sees"); show(feed("Rui"))
    rows = 0; rebuild("p1"); one = rows
    rows = 0
    for who in town[:1_000]: rebuild(who)
    print(f"rows read for one tray: {one:,}, for a thousand: {rows:,}. To read one finished tray: 1")
    for union in (False, True):
        new = []; trays["Rui"].clear()
        rebuild("Rui", meanwhile=lambda: new.append(post("Ana", "Just now")), union=union)
        print(f"posted during the rebuild, {'merged' if union else 'replaced'}: in Rui's tray?", (new[0], "Ana") in trays["Rui"])
```

```text
$ python3 break1.py
all trays gone, Rui sees
   20513 Lua Concert tonight, on the square
rebuilt, Rui sees
   20513 Lua Concert tonight, on the square
   20512 Ana Sunrise over the harbor
   20511 Bia The bridge is closed
rows read for one tray: 589, for a thousand: 549,670. To read one finished tray: 1
posted during the rebuild, replaced: in Rui's tray? False
posted during the rebuild, merged: in Rui's tray? True
```

- **There's no error.** Rui sees one post, from the wall. A test that only checks "the feed answers" would be happy.
- **One rebuild reads 589 rows, a finished tray is one.** A thousand rebuilds read more than half a million. That's the crowd in front of the database from [Timeline Cache Loss](#fa-27).
- **The last two lines show the quiet fault.** Ana posts at the worst moment: `rebuild` has already read the old posts, and hasn't written the tray yet. If the finished list *replaces* the tray, her note is gone, and no program notices. If it's *merged* with the tray, the note stays. That's what the line with `union` is for.

<a id="by-35"></a>
## `BY-35` Exercises
<!-- Build Your Own |  | Four extensions with answers that run, and one calculation -->
**1. Unfollow and delete (easy).** Rui unfollows Bia, and Ana deletes 512. Make both disappear from his feed without touching his tray. What if posts are missing at the end and the page gets too short?

<details>
<summary>Answer</summary>

The note holds the author, so an unfollowed author can be dropped by looking at the list of followed people. A deleted post is simply not found by `fill_in`, and the program then fetches more from the rest of the list.

```python
# Exercise 1: Rui unfollows Bia, and Ana deletes her photo. No tray is touched. Run: python3 answer1.py
from step1 import NEW, OLD, db
from step2 import fill_in, trays
from step3 import candidates, post

def feed(who, n=3):
    mine = {w for (w,) in db.execute("SELECT whom FROM follow WHERE who = ?", (who,))} | {who}
    ids, page = [pid for pid, a in candidates(who) if a in mine], []
    while ids and len(page) < n:                     # some are missing after the last look: fetch more
        take = ids[:n - len(page)]; ids = ids[len(take):]
        page += fill_in(take)
    return page

for p in OLD + NEW: post(*p)
print("before  ", [r[0] for r in feed("Rui")])
db.execute("DELETE FROM follow WHERE who = 'Rui' AND whom = 'Bia'")
db.execute("DELETE FROM post WHERE id = 512")
print("after   ", [r[0] for r in feed("Rui")])
print("his tray", [pid for pid, _ in trays["Rui"]])
for i in range(6): post("Ana", f"photo {i}")         # 514 to 519
db.execute("DELETE FROM post WHERE id IN (518, 517, 515)")
print("later   ", [r[0] for r in feed("Rui")])       # asks for 3, then for 2, then for 1
assert [r[0] for r in feed("Rui")] == [519, 516, 514]
```

```text
$ python3 answer1.py
before   [513, 512, 511]
after    [513]
his tray [513, 512, 511, 510, 509]
later    [519, 516, 514]
```

All five notes are still in his tray. Only one of them may be shown: 511 and 509 are Bia's, 510 is Caio's, 512 is deleted.

The last line tests the refill. Ana posts 514 to 519, and three of them are deleted. The program asks for 519, 518 and 517 and gets one post. It asks for the next two, 516 and 515, and gets one again. Then it asks for 514, and the page is full. `take` holds exactly the numbers that were asked for, so none is skipped.

</details>

**2. Where's the line? (medium).** 100,000 authors with very different numbers of followers post once a day, and each follower opens the app ten times. A note costs 1. What's the best line for walls, if one look at a wall also costs 1? And if it costs a hundredth, because the walls lie in the feed server's own memory?

<details>
<summary>Answer</summary>

```python
# Exercise 2: where should the line for walls lie? Count the work of a day. Run: python3 answer2.py
import random
r = random.Random(3)
sizes = [min(200_000, int(40 / r.random() ** 0.9)) for _ in range(100_000)]      # followers of each author, very uneven
OPENS = 10                                           # each author posts once a day, each follower opens 10 times

def work(line, read):                                # read: what one look at a wall costs, a note costs 1
    return sum(s for s in sizes if s <= line) + sum(s for s in sizes if s > line) * OPENS * read

print("     line    walls   far walls    near walls")
for line in (100, 1_000, 10_000, 100_000, 200_000):
    print(f"{line:9,} {sum(s > line for s in sizes):8,} {work(line, 1):11,.0f} {work(line, 0.01):13,.0f}")
```

```text
$ python3 answer2.py
     line    walls   far walls    near walls
      100   35,815 230,073,059     6,143,652
    1,000    2,804 156,901,520    13,460,806
   10,000      235  98,170,328    19,333,925
  100,000       19  50,963,519    24,054,606
  200,000        0  26,500,871    26,500,871
```

With walls on another server, walls never save work: each fan looks ten times a day, and a note is written once. The lowest sum is in the last row, where there are no walls at all. With walls in the server's own memory, a lower line is always cheaper, but then each server has to keep 35,815 walls fresh instead of 19.

So how much work walls save depends on where they lie. In the server's own memory, a line of 100 brings the sum from 26.5 M down to 6.1 M. What sets the line is work, memory and time together: one post for 200,000 trays would block the queue for two seconds at 100,000 notes/s, and one for 20 M trays for 200 s. A line at which few walls are left and no single post blocks the queue for long is a good one, and here that's between 10,000 and 100,000.

</details>

**3. My own post at once (medium).** Let a worker write the notes later. Ana posts and opens her feed before the worker comes. She has to see her photo.

<details>
<summary>Answer</summary>

```python
# Exercise 3: the worker is slow. Ana must see her own photo at once. Run: python3 answer3.py
from heapq import merge
from step1 import OLD, db, write
from step2 import fill_in, followers, trays
jobs = []

def post(author, text, hour=0):
    pid = write(author, text, hour); jobs.append((pid, author)); return pid        # story and job, no tray yet

def worker():
    while jobs:
        pid, author = jobs.pop(0)
        for who in followers(author): trays[who].appendleft((pid, author))

def feed(who, n=3):
    own = db.execute("SELECT id, author FROM post WHERE author = ? ORDER BY id DESC LIMIT 20", (who,)).fetchall()
    return [r[0] for r in fill_in([pid for pid, _ in merge(sorted(trays[who], reverse=True), own, reverse=True)][:n])]

for p in OLD: post(*p)
worker()
mine = post("Ana", "Sunrise over the harbor")
print("before the worker: Ana sees", feed("Ana"), " Rui sees", feed("Rui"))
worker()
print("after the worker:  Ana sees", feed("Ana"), " Rui sees", feed("Rui"))
assert feed("Ana") == [mine]
```

```text
$ python3 answer3.py
before the worker: Ana sees [512]  Rui sees [511, 510, 509]
after the worker:  Ana sees [512]  Rui sees [512, 511, 510]
```

Her own last 20 posts are read from the archive and merged with her tray, like one more wall. Rui sees the photo when the worker is done.

</details>

**4. Remember 4,000 posts in 5 KB (hard).** Replace the set `seen` by one Bloom filter with 1 % wrong answers. The [Seen-Post Filter](#rk-24) explains how it works: seven places in a row of bits for each post. (One filter is enough for the exercise. Praça's three also forget old posts.) Check that it never forgets a post, and count how many new posts it hides.

<details>
<summary>Answer</summary>

```python
# Exercise 4: remember 4,000 seen posts in less than 5 KB. Run: python3 answer4.py
import hashlib, math
N, WRONG = 4_000, 0.01
BITS = math.ceil(-N * math.log(WRONG) / math.log(2) ** 2)
HASHES = round(BITS / N * math.log(2))
field = bytearray(BITS // 8 + 1)

def places(pid):                                     # seven places for each number, always the same seven
    h = hashlib.blake2b(pid.to_bytes(8, "big"), digest_size=16).digest()
    a, b = int.from_bytes(h[:8], "big"), int.from_bytes(h[8:], "big") | 1
    return [(a + i * b) % BITS for i in range(HASHES)]

def add(pid):
    for p in places(pid): field[p >> 3] |= 1 << (p & 7)
def seen(pid): return all(field[p >> 3] >> (p & 7) & 1 for p in places(pid))

for pid in range(N): add(pid)
assert all(seen(pid) for pid in range(N))            # it never forgets one that was shown
wrong = sum(seen(pid) for pid in range(N, N + 100_000))
print(f"{len(field):,} bytes, {HASHES} places per number")
print(f"of 100,000 new posts {wrong:,} are hidden by mistake")
```

```text
$ python3 answer4.py
4,793 bytes, 7 places per number
of 100,000 new posts 1,066 are hidden by mistake
```

`blake2b` is a [hash function](../../../data-structures-algorithms/hash-based-structures/hash-functions/README.md): it turns any number into another one that looks random, and always into the same one. So each post gets its seven places, and nobody has to write down which. 1,066 of 100,000 are 1.07 %, close to the 1 % that was asked for.

</details>

**5. The final (a calculation).** The final brings 1,200 posts/s for 20 minutes instead of 5. How long does a new note wait at the end, and how long does it take until the queue is empty, if 450 posts/s keep coming?

<details>
<summary>Answer</summary>

1,200 posts/s × 200 = 240,000 notes/s arrive and 100,000 are placed, so 140,000 a second are too many. × 1,200 s = 168 M notes. At 100,000/s that's 1,680 s, 28 minutes. Afterwards 10,000/s are to spare, so 168 M / 10,000 = 16,800 s, 4.7 hours. That's the answer to the question. In practice the crowd goes home before that. At the 341 posts/s of an ordinary evening, 100,000 − 68,200 = 31,800/s are to spare, and it takes only 88 minutes. Either way the people with an open app must go first.

</details>

**The other programs of this page**: [feed_model.py](feed_model.py) prints loads, times, scores, filters and costs, [evening.py](evening.py) the evening of the match, [trays.py](trays.py) the length and the loss of trays, [entry.py](entry.py) the bytes of a note, and [slow.py](slow.py) the times of the slow motion.

# Reference
To look something up: the errors that are made most often, the formulas, the words and the sources.

<a id="rf-36"></a>
## `RF-36` What People Get Wrong
<!-- Reference | To look up | Nine sentences that sound right, and what's true -->
| What people say | What's true |
|---|---|
| "The feed is a database query" | For one person it could be. For 17,000 opens/s it's 5.3 M lookups a second, so the lists are made beforehand |
| "Use push for normal accounts and pull for famous ones, because pull is less work" | If each look is a question to another server, pull is *more* work: fans open the app more often than the singer posts. Walls pay because they avoid 20 M notes at one moment, and because the few walls fit into the memory of every feed server |
| "The timeline cache is the feed, so it must never be lost" | It can be rebuilt from posts and follows. What must be planned is the crowd during the rebuild |
| "The feed is fast, so it's healthy" | A feed that's an hour old is just as fast. Measure the age of the oldest job |
| "A deleted post must be deleted from all lists" | The last look before showing finds it. Cleaning alone would miss notes that are still in the queue |
| "Ranking makes the feed slow" | Here it adds 8.6 ms, and five times the machines |
| "Page 2 is `OFFSET 20`" | The top moves while you read. Use a cursor |
| "A post ID is a number, so JSON should send a number" | Above 2^53 JavaScript changes it silently. Send a string |
| "Longer trays are better" | From 800 to 1,600 notes the reach of 3 days grows from 97.8 to 99.3 % of the people, for another 640 GB (model) |

<a id="rf-37"></a>
## `RF-37` Formulas
<!-- Reference |  | Seven formulas with Praça's values -->
| Question | Formula | Praça (calc) |
|---|---|---|
| Notes per second | posts/s × followers with a tray | 340.28 × 200 = 68,056 |
| Memory of the trays | people × notes × bytes per note | 50 M × 800 × 16 B = 640 GB |
| Posts/s at which the queue starts to grow | notes/s possible / followers with a tray | 100,000 / 200 = 500 |
| Wait after a rush | (arriving − possible) × duration / possible | 140,000 × 300 / 100,000 = 420 s |
| Time to catch up | waiting notes / (possible − arriving) | 42 M / 10,000 = 4,200 s |
| Machines | opens/s × CPU per open / 0.6 × 1.5 / 4 cores, rounded up to a multiple of 3 | 17,000 × 0.02482 / 0.6 × 1.5 / 4 = 264 |
| Bloom filter | −n × ln(p) / ln(2)² bits | n = 2,000, p = 1/300: 2,968 B, and three of them |

<a id="rf-38"></a>
## `RF-38` Glossary
<!-- Reference |  | The words of this page with a picture from the newsroom -->
| Word | Meaning | In town |
|---|---|---|
| Backlog | jobs that wait in a queue | notes in the corridor |
| Bloom filter | a row of bits that answers "surely not seen" or "probably seen" | a stamp card instead of a reading diary |
| Candidate | a post that could be shown | one of the 66 numbers |
| Cursor | a bookmark that a client sends back | "I've read everything down to 512" |
| Fan-out | one post, many list entries | Davi's round |
| Filling in (hydration) | fetching the posts for a list of IDs | the walk to the archive |
| Hot key | one entry that very many ask for | the crowd in front of Lua's wall |
| Outbox | a job that's stored in the same commit as the data | the slip for Davi lies in the story's folder |
| Ranking | sorting by a guessed score | Iris puts the best on top |
| Snowflake ID | a number made of the time, the number of the server and a small counter, so it needs no central place | a stamp with a clock in it, and each counter has its own |
| Timeline | a prepared list of post IDs for one person | the tray |
| Wall | here: the author's own list, read by the followers | Lua's wall |

<a id="rf-39"></a>
## `RF-39` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Raffi Krikorian, "New Tweets per second record, and how!", Twitter Engineering, 16 August 2013 [link](https://blog.x.com/engineering/en_us/a/2013/new-tweets-per-second-record-and-how) | `read` |
| <a id="r2"></a>2 | "The Architecture Twitter Uses to Deal with 150M Active Users ...", High Scalability, 8 July 2013, notes of a talk by Raffi Krikorian [link](https://highscalability.com/the-architecture-twitter-uses-to-deal-with-150m-active-users/) | `read` |
| <a id="r3"></a>3 | Jaz, "When Imperfect Systems are Good, Actually: Bluesky's Lossy Timelines", 19 February 2025 [link](https://jazco.dev/2025/02/19/imperfection/) | `read` |
| <a id="r4"></a>4 | Jim Calabro, "April 2026 Outage Post-Mortem", 10 April 2026 [link](https://pckt.blog/b/jcalabro/april-2026-outage-post-mortem-219ebg2) | `read` |
| <a id="r5"></a>5 | "Twitter's Recommendation Algorithm", Twitter Engineering, 2023 [link](https://blog.x.com/engineering/en_us/topics/open-source/2023/twitter-recommendation-algorithm) | `read` |
| <a id="r6"></a>6 | "How does News Feed predict what you want to see?", Tech at Meta, January 2021 [link](https://tech.facebook.com/engineering/2021/1/news-feed-ranking) | `read` |
| <a id="r7"></a>7 | "Serving Facebook Multifeed: Efficiency, performance gains through redesign", Engineering at Meta, 10 March 2015 [link](https://engineering.fb.com/2015/03/10/production-engineering/serving-facebook-multifeed-efficiency-performance-gains-through-redesign/) | `read` |
| <a id="r8"></a>8 | "Introducing 'You're All Caught Up' in Feed", Instagram, 2 July 2018 [link](https://about.instagram.com/blog/announcements/introducing-youre-all-caught-up-in-feed) | `read` |
| <a id="r9"></a>9 | Bluesky's public API, answer of `app.bsky.feed.getAuthorFeed`, fetched on 23 December 2026 [link](https://public.api.bsky.app/xrpc/app.bsky.feed.getAuthorFeed?actor=bsky.app&limit=1&filter=posts_no_replies) | `read` |
| <a id="r10"></a>10 | Redis 8.2.2, `server.h`, `zskiplistNode` [link](https://raw.githubusercontent.com/redis/redis/8.2.2/src/server.h) | `read` |
| <a id="r11"></a>11 | Redis 8.2.2, `dict.c`, `dictEntry` [link](https://raw.githubusercontent.com/redis/redis/8.2.2/src/dict.c) | `read` |
| <a id="r12"></a>12 | "Timestamp Identifiers (TIDs)", AT Protocol, read in December 2026 [link](https://atproto.com/specs/tid) | `read` |
| <a id="r13"></a>13 | "X IDs", X developer documentation, read in December 2026 [link](https://docs.x.com/fundamentals/x-ids) | `read` |
| <a id="r14"></a>14 | Redis 8.2.2, `redis.conf`, `zset-max-listpack-entries` and `list-max-listpack-size` [link](https://raw.githubusercontent.com/redis/redis/8.2.2/redis.conf) | `read` |
| <a id="r15"></a>15 | "IP Sysctl", Linux kernel documentation, `ip_local_port_range` [link](https://docs.kernel.org/networking/ip-sysctl.html) | `read` |
| <a id="r16"></a>16 | "Redis benchmark", Redis documentation, read in December 2026 [link](https://redis.io/docs/latest/operate/oss_and_stack/management/optimization/benchmarks/) | `read` |
| <a id="r17"></a>17 | Redis 8.2.2, `listpack.c`, `LP_ENCODING_6BIT_STR` and `lpEncodeBacklen` [link](https://raw.githubusercontent.com/redis/redis/8.2.2/src/listpack.c) | `read` |
