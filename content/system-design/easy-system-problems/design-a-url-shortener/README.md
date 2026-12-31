<!-- AD-07.86 | deep | M -->
# Design a URL Shortener
`AD-07.86` [System Design](../../README.md) › System Design Practice Problems › Easy System Problems · about 65 minutes

A short link is a box number at the post office: easy to print and to say, and behind it stands a long address that only the post office knows. Giving out such numbers sounds like the easiest job there is, until two clerks do it at the same time, a rival starts counting them, and one day the post office wants to close. Bitly runs a post office of this kind with about 40 billion links. [[1]](#r1) After this page you can choose how long a short name must be, make names on many servers without asking anybody, say what the answers 301 and 302 do to your statistics, and build a small shortener yourself.

**Needs**: [Back-of-the-Envelope Math](../../capacity-estimation/back-of-the-envelope-math/README.md), [Cache-Aside](../../caching-strategies/cache-aside/README.md). **Leads to**: [Unique ID Generation (Snowflake, UUIDv7, ULID)](../../../distributed-systems/coordination-services/unique-id-generation/README.md), [3xx Redirection](../../../apis-backend/http-status-codes/3xx-redirection/README.md), [Design a Pastebin](../design-a-pastebin/README.md), [Hash Functions](../../../data-structures-algorithms/hash-based-structures/hash-functions/README.md), [Edge Functions (Cloudflare Workers, Lambda@Edge)](../../../cloud/compute/edge-functions/README.md).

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
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Box 812</a></td><td>Why a short number is worth a walk to the window</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Two Clerks, One Number</a></td><td>How two families get 812, and why a drawer of numbers prevents it</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Address Book</a></td><td>What two words of the clerk do to every later letter</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">From Post Office to Short Link</a></td><td>Which part of a computer system is the window, the book and the drawer</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 17 minutes</td></tr>
    <!-- Names -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Names</h3>
    <h8>From a number to a name</h8></td>
    <td nowrap><code>NA-05</code></td><td><a href="#na-05">Key Length</a></td><td>Why seven characters, when six would be enough on paper</td></tr>
    <tr><td nowrap><code>NA-06</code></td><td><a href="#na-06">Random Names & Unique Column</a></td><td>Why two equal dice throws come after hours, although 99 % of the names are free</td></tr>
    <tr><td nowrap><code>NA-07</code></td><td><a href="#na-07">Counter & Base62</a></td><td>How the number 812 becomes D6, and what a rival reads from it</td></tr>
    <tr><td nowrap><code>NA-08</code></td><td><a href="#na-08">Blocks per Server</a></td><td>Ten servers, one counter, and hardly a word between them</td></tr>
    <tr><td nowrap><code>NA-09</code></td><td><a href="#na-09">Custom Aliases</a></td><td>Two bakers, one word, and a trap that opens years later</td></tr>
    <!-- Redirects -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Redirects</h3>
    <h8>What the window says</h8></td>
    <td nowrap><code>RE-10</code></td><td><a href="#re-10">301, 302, 307 & 308</a></td><td>Who remembers the answer, for how long, and what that costs you</td></tr>
    <tr><td nowrap><code>RE-11</code></td><td><a href="#re-11">Link Cache</a></td><td>How much memory keeps how many clicks away from the table</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 25 minutes</td></tr>
    <!-- The Click -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>The Click</h3>
    <h8>Second by second</h8></td>
    <td nowrap><code>CL-12</code></td><td><a href="#cl-12">One Click in Slow Motion</a></td><td>Where 210 ms go between the thumb and the page</td></tr>
    <tr><td nowrap><code>CL-13</code></td><td><a href="#cl-13">Redirect in Bytes</a></td><td>46 bytes of question, 181 of answer, and what three real shorteners send</td></tr>
    <tr><td nowrap><code>CL-14</code></td><td><a href="#cl-14">Busy Link</a></td><td>Why reading one link 4 million times is easy, and counting it isn't</td></tr>
    <!-- The Book -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>The Book</h3>
    <h8>One line, weighed</h8></td>
    <td nowrap><code>ST-15</code></td><td><a href="#st-15">Link Row & Index</a></td><td>212 measured bytes, and what random names do to the index and the log</td></tr>
    <tr><td nowrap><code>ST-16</code></td><td><a href="#st-16">Shuffled Numbers</a></td><td>A cipher with 3.5 trillion values, and why a multiplication isn't one</td></tr>
    <tr><td nowrap><code>ST-17</code></td><td><a href="#st-17">Repeated Blocks</a></td><td>The one failure that gives two families the same number again</td></tr>
    <tr><td nowrap><code>ST-18</code></td><td><a href="#st-18">Dead & Private Links</a></td><td>A trap that has to stop within a minute, and why a short name is no secret</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>Closed, counted, guessed, seized</h8></td>
    <td nowrap><code>RC-19</code></td><td><a href="#rc-19">goo.gl, 2018 to 2025</a></td><td>What happens when Google wants to close its window</td></tr>
    <tr><td nowrap><code>RC-20</code></td><td><a href="#rc-20">Tank Numbers, 1940 to 1945</a></td><td>How a few serial numbers told more than spies did</td></tr>
    <tr><td nowrap><code>RC-21</code></td><td><a href="#rc-21">Six Characters, 2015 to 2016</a></td><td>Two researchers guess 100 million names, and 42 of 100 lead somewhere</td></tr>
    <tr><td nowrap><code>RC-22</code></td><td><a href="#rc-22">vb.ly, 2010</a></td><td>A shortener loses its host, and all its links with it</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 11 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>Type along</h8></td>
    <td nowrap><code>BY-23</code></td><td><a href="#by-23">Five Steps</a></td><td>From one numbered line to blocks, shuffle and aliases</td></tr>
    <tr><td nowrap><code>BY-24</code></td><td><a href="#by-24">Break It</a></td><td>Two addresses with one name, and a secret that lasts three links</td></tr>
    <tr><td nowrap><code>BY-25</code></td><td><a href="#by-25">Exercises</a></td><td>From a sum on paper to a restored backup</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Look it up</h8></td>
    <td nowrap><code>RF-26</code></td><td><a href="#rf-26">What People Get Wrong</a></td><td>Seven sentences that sound right</td></tr>
    <tr><td nowrap><code>RF-27</code></td><td><a href="#rf-27">Formulas & Glossary</a></td><td>Five formulas with Curto's numbers, and the words of this page</td></tr>
    <tr><td nowrap><code>RF-28</code></td><td><a href="#rf-28">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A village post office with a window and a book. No computer needed.

<a id="id-01"></a>
## `ID-01` Box 812
<!-- The Idea | A scene | Why a short number is worth a walk to the window -->
The Nowaks live at "Mill Lane 4, the yellow house behind the mill, third path after the bridge". That doesn't fit on a business card, and nobody can say it on the phone without a mistake. So they go to the post office and rent a box. From now on their address is "Box 812".

![Gray metal boxes in rows. Each door has a lock and a small plate with a number, and the numbers run on from door to door](./figures/post-office-boxes.jpg)
*Figure 1: Boxes in a post office in Hong Kong. A door tells you its number and nothing about its owner. The numbers also run on by one, which will matter soon. Photo: Taishuwmdiar, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:HK_%E7%81%A3%E4%BB%94%E9%83%B5%E6%94%BF%E5%B1%80_Wan_Chai_Post_Office_Office_mail_boxes_October_2017_IX1_03.jpg). Scaled down.*

In our village there isn't even a wall of boxes. A box is only a line in a book: on the left the number, on the right the real address. A messenger who has a letter for Box 812 comes to the window. Vera, the clerk, looks up 812, writes "Mill Lane 4" on the envelope and hands it back. The messenger walks on to Mill Lane himself.

![A messenger at the window of a post office with an envelope that says Box 812. Vera reads in her book that 812 is Mill Lane 4](./figures/window.svg)
*Figure 2: Vera never carries a letter. She answers one question, "where is 812?", and that takes her a few seconds.*

The number does more than save space. When the Nowaks move to Harbor 9, Vera changes one line in the book. All the business cards stay right.

There's a price for it. Every letter makes a detour over the window, and nobody can find the Nowaks when the window is closed.

<a id="id-02"></a>
## `ID-02` Two Clerks, One Number
<!-- The Idea |  | How two families get 812, and why a drawer of numbers prevents it -->
For years Vera gives out the numbers alone, and it's easy: look at the last number in the book, add one. Then the village grows, and Oskar opens a second window. The book lies between them.

![Four pictures. Vera sees 811 as the last number, and so does Oskar. Vera writes 812 Nowak into the book, then Oskar writes 812 Silva](./figures/two-clerks.svg)
*Figure 3: Both clerks followed the rule. Between looking and writing there was a short moment, and the other clerk was in it.*

Now two families have 812, and half of the Nowaks' letters go to the Silvas. The clerks could ask each other before each number. That works, and at every new box one of them waits for the other.

They find something better. Each clerk gets a drawer with a stack of numbers that belongs to nobody else.

![Vera's drawer holds the numbers 1,001 to 2,000, Oskar's drawer 2,001 to 3,000](./figures/drawers.svg)
*Figure 4: With their own numbers the clerks talk to each other once in a thousand boxes, and never while a customer waits.*

When Oskar falls ill with 300 numbers left in his drawer, those stay unused. That's no loss, because there are always more numbers.

Two things still go wrong:

- **Numbers in a row tell a story.** Gregor rents out boxes too, in the next village. On Monday he takes a box at Vera's window and gets 1,012. On Friday he takes another and gets 1,040. Now he knows that 27 customers came to her window in between, and nobody told him. So Vera shuffles the stack before she puts it into the drawer.
- **Some people want a word.** The baker Pohl would like Box BREAD, and so would the baker Adam. Here no drawer helps, because both want the same thing. There can only be one line BREAD in the book, and the baker whose line is written first has it. The other one is told "taken".

<a id="id-03"></a>
## `ID-03` Address Book
<!-- The Idea |  | What two words of the clerk do to every later letter -->
Tilda writes to the Nowaks every week. She carries her letters herself, so she's the one who asks at the window. The first time, Vera says: "Mill Lane 4, for good." Tilda hears "for good", takes out her own address book and writes it down.

![Four pictures. Vera says Mill Lane 4, for good. Tilda writes it into her address book. The Nowaks move to Harbor 9 and the book at the post office is changed. Tilda's letters still go to Mill Lane 4](./figures/address-book.svg)
*Figure 5: Tilda saves a walk every week. The post office can't call back what she wrote down, because it doesn't know her address book.*

For a while everybody is content: Tilda walks less, and Vera has less to do. Then the Nowaks move. Tilda's letters go to the old house. And when the Nowaks ask how many letters came for Box 812 this month, Vera can only count those that passed her window.

Now the same story with one word changed.

![Three pictures. Vera says Mill Lane 4, for now, and Tilda writes nothing down. The Nowaks move to Harbor 9. Next week Tilda asks again and hears Harbor 9](./figures/for-now.svg)
*Figure 6: Tilda walks to the window every week. In return each letter finds the right house and is counted.*

So two words decide how much work the window has, what it can count, and whether a mistake can be repaired. Both answers have their place, and a careful clerk chooses. There's also one in between: "Mill Lane 4, that's good for today."

And the day comes when the post office wants to close. The box numbers stand on ten thousand printed cards, in books and on gravestones. The window costs money every month, and yet nobody else can say where 812 is.

<a id="id-04"></a>
## `ID-04` From Post Office to Short Link
<!-- The Idea |  | Which part of a computer system is the window, the book and the drawer -->
A web address can be long, for example `https://example.com/tickets/cup-final/lisbon?from=poster&day=saturday`. Nobody types that from a poster. A **shortener** is a post office for web addresses. It gives out names such as `curto.example/k3Xp9aQ` and keeps a list of what stands behind them.

![A phone in the middle. It asks the shortener where k3Xp9aQ is, gets the answer example.com/final, and then asks example.com for the page](./figures/two-journeys.svg)
*Figure 7: One tap, two journeys. The shortener never sees the page, just as Vera never sees Mill Lane.*

Your phone is the messenger. It goes to the shortener and asks where `k3Xp9aQ` is. The answer is only an address. Then the phone sets off a second time, to the real page. All that takes about as long as a blink, so you only see the page.

| Word | At the post office | In plain words |
|---|---|---|
| **Short link** | "Box 812" on a card | a short web address that stands for a long one |
| **Name** | 812 | the few characters at the end of the short link |
| **Link table** | the book | the list of all names and their real addresses |
| **Redirect** | the address on the envelope | an answer that says "not here, go there" |
| **Block** | the stack of numbers in a drawer | numbers that belong to one computer alone |
| **Alias** | Box BREAD | a name that a person has chosen |
| **Permanent redirect** | "for good" | your phone may remember the address and stop asking |
| **Temporary redirect** | "for now" | your phone asks again each time |

**Where the picture stops being true.** Vera needs a few seconds per letter and works at one window. A shortener answers thousands of questions a second, on many computers at once, some of them in your own city. Vera knows the Nowaks. A shortener knows nothing about the pages behind its names, and some of them are traps. And Vera's numbers grow by one, while a computer can also throw dice to find a name. That's a third way, and Level 2 shows why it needs the book too.

**Where you've met it.** Links that begin with `bit.ly`, `youtu.be` or `tinyurl.com` work this way. Many square QR codes on posters and restaurant tables hold a short link as well, because a short address makes a simpler pattern.

**In one breath**: a shortener is a post office for web addresses. It gives each long address a short name, writes both into a book, and sends everybody who asks on to the real place. The hard parts are to never give the same name twice although many clerks work at once, to choose between "for good" and "for now", and to keep the window open for as long as the cards exist.

How short can a name be, who makes it, and what exactly does the window say?

# Level 2: How it works
The village grows. Its post office is called Curto now, gives out ten million names a day, and is asked for one of them a billion times a day.

These words come up all the time from here on:

- A **server** is a computer that answers others over a network. What it's asked is a **request**, what it says is the **response**.
- A **URL** is a web address: `https://` + the **host** (`curto.example`) + the **path** (`/k3Xp9aQ`). Curto's name for a link is the path.
- **HTTP** is the language of phones and web servers. `GET` asks for something, and `POST` hands something in. Each response begins with a number, the **status code**: 200 means "here it is", 404 "not found", and the codes from 300 to 399 "go somewhere else".
- A **header** is one line of a request or response with a name and a value. `Location: https://example.com/final` is one.
- A **row** is one line of a table. Its **primary key** is the column under which it's found. The database refuses a second row with the same primary key.
- A **commit** is the moment from which a change in the database is final.
- A **cache** is a fast memory for copies of what's asked most. The **hit ratio** is the share of questions that it answers.
- An **edge** is a small server in the reader's city or country. The **origin** is the place where the programs and the table are, here Frankfurt.

![A phone sends a click to the edge, from there to the redirect program, which looks in the cache or asks the link table. An editor sends a new link to the naming program, which writes to the link table and now and then takes a block of numbers from the counter](./figures/parts.svg)
*Figure 8: Two paths that meet only in the link table. A click never touches the counter, and most clicks don't touch the table either. Each answer goes back the way the question came.*

**A new link** goes along the lower path:

1. An editor sends the long address with `POST /links`.
2. The naming program takes the next number from its own block, here 18,260,734,648, and turns it into the name `k3Xp9aQ`.
3. It writes one row and commits. Only then does it answer 201 ("created") with the short link.

**A click** goes along the upper path:

1. The phone asks the nearest edge for `/k3Xp9aQ`. If the edge has a copy that's less than 60 seconds old, it answers.
2. If not, the redirect program in Frankfurt looks in its cache, and then in the link table.
3. The answer is 302 with the real address. The phone goes there. The click is counted afterwards, when nobody waits any more.

## Reference service
Curto is invented. The values below hold for the whole page.

| Parameter | Value | Origin |
|---|---|---|
| New links | 10 M a day = 116/s on average, 347/s at the peak of 3 times the average | set, calc |
| Clicks | 1,000 M a day = 11,574/s on average, 34,722/s at the peak | set, calc |
| Kept for | 10 years = 3,652.5 days, so 36.5 billion links | set, calc |
| Size | 500 bytes for each link with everything around it, so 18.3 TB | set, calc |
| Name | 7 characters out of 62: `0` to `9`, `A` to `Z`, `a` to `z` | set |
| Naming servers | 10, each with blocks of 10,000 numbers | set |
| Database | PostgreSQL 17, a widely used database program, divided over 16 servers | set |
| Cache at the origin | 250 M links × 300 bytes = 75 GB | set, calc |
| Links that still draw clicks | 500 M | set |
| How unequal their clicks are | not known before it's measured, so both s = 0.8 and s = 1.0 (explained in [Link Cache](#re-11)) | set |
| Copies at the edge | live for 60 s | set |
| The example | `k3Xp9aQ`, link number 18,260,734,648, made in Lisbon after 5 years. 4 M clicks in the hour of a football final | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude.

Is that a realistic size? Bitly wrote in 2023 that it handles about 360 million clicks and scans and 6 to 7 million new links on a typical day. [[1]](#r1) Curto has 3 times the clicks and 1.5 times the new links.

<a id="na-05"></a>
## `NA-05` Key Length
<!-- Names | From a number to a name | Why seven characters, when six would be enough on paper -->
Each character is one of 62. Two characters make 62 × 62 = 3,844 names, and each further character makes 62 times as many. For Curto's 36.5 billion links:

| Length | Names | Used after 10 years | A random name is still free after |
|---:|---:|---:|---|
| 6 | 56.8 billion | 64 % | 2.8 tries on average |
| 7 | 3,522 billion | 1.04 % | 1.01 tries |
| 8 | 218,340 billion | 0.02 % | 1.0002 tries |

By hand for 7: 36.525 / 3,521.6 = 0.0104, so about one name in 96 is taken. A random try fails with that chance, and 1 / (1 − 0.0104) = 1.01 tries are needed on average (**calc**, `names.py`).

- **Six would do on paper**, for a service that never grows. But with six characters almost two of three guesses find somebody's link. Whether that matters is the subject of [Six Characters](#rc-21).
- **Why 62 and not 64?** The two missing characters would have to be signs such as `-` and `_`. They're allowed in a URL, but a chat program may cut a link in front of a sign at its end, and nobody can say "underscore" on the radio.
- **Names for people** often leave out `0`, `O`, `1`, `l` and `I`, which look alike in print. 57 characters give 57⁷ = 1,955 billion names, still more than 50 times what Curto needs (**calc**).
- **Capital letters count**: `k3Xp9aQ` and `K3XP9AQ` are two links. The path of a URL keeps capitals, the host doesn't.

<a id="na-06"></a>
## `NA-06` Random Names & Unique Column
<!-- Names |  | Why two equal dice throws come after hours, although 99 % of the names are free -->
The simplest way to a name is to throw dice: seven random characters. No counter, no blocks, and nobody can guess the next one. With 3.5 trillion names, two equal ones seem impossible. They come on the first afternoon.

![A curve that rises from 0 to almost 100 percent between 0 and 6 million names. At 1 million it's 13 percent, at 2.35 million the first pair is there on average](./figures/birthday.svg)
*Figure 9: After 5.6 hours at Curto's average pace the first two links share a name, and 99.9999 % of the names are still free. Computed by `names.py`.*

This is the *birthday problem*. The new name isn't compared with one other, but with all that exist. Among n names there are about n² / 2 pairs, and each pair is equal with a chance of 1 in N. For a million names:

> 1,000,000² / (2 × 3,521,614,606,208) = 0.142 pairs are expected, so the chance of at least one is 1 − e^(−0.142) = 13 % (**calc**).

On average the first pair comes after 1.25 × √N names. √N is 1.877 million, so that's 2.35 million, or 5.6 hours. After ten years without a check, about 189 million pairs of links would share a name.

A *hash* doesn't change that. A **hash function** turns any text into a number that looks random, and the same text always gives the same number. If you cut that number down to seven characters, you have dice again, with one difference: the same long address gives the same name each time, so trying again doesn't help. You have to add something to the text first.

**The cure is the book.** The name is the primary key, so the database refuses a second row, and the program throws the dice again:

```sql
INSERT INTO links (name, url) VALUES ('k3Xp9aQ', 'https://example.com/final')
ON CONFLICT (name) DO NOTHING;   -- "INSERT 0 1": yours.  "INSERT 0 0": taken, try another name
```

- **Never look first and write then.** "Is it free?" followed by "then I take it" is exactly the gap between Vera and Oskar. The `INSERT` does both in one step.
- **That's cheap.** Even in the last year only one try in 96 is wasted. Random names with a unique column are a good design, and many services need nothing else.
- **What it costs** is that each new name lands somewhere else in the *index*, the sorted directory in which the database finds a row. That means more to write, and it's measured in [Link Row & Index](#st-15).

<a id="na-07"></a>
## `NA-07` Counter & Base62
<!-- Names |  | How the number 812 becomes D6, and what a rival reads from it -->
Vera's way needs no dice: every link gets the next number. A number is never given twice, so there's nothing to check. To make it short, it's written with 62 digits instead of 10. That's called **base62**.

You know the method from ordinary numbers: 812 is 8 × 100 + 1 × 10 + 2. In base62 the places are worth 1, 62, 3,844 and so on. The digits after 9 are `A` = 10, `B` = 11 up to `z` = 61.

> 812 / 62 = 13, and 6 are left. 13 is `D`, 6 is `6`. So 812 is `D6`. Back: 13 × 62 + 6 = 812.

The example's number, 18,260,734,648, has eleven digits and becomes the six characters `JvoBGC`. That isn't `k3Xp9aQ` yet, because Curto shuffles its numbers first.

It has to, for the same reason as Vera. Gregor makes one link on Monday and one on Friday, turns both names back into numbers and subtracts them. That tells him how many links Curto made in a week. And whoever can count can also walk: `D6`, `D7`, `D8` are all links of strangers. The shuffle is explained in [Shuffled Numbers](#st-16).

<a id="na-08"></a>
## `NA-08` Blocks per Server
<!-- Names |  | Ten servers, one counter, and hardly a word between them -->
One counter for ten servers would be asked 347 times a second at the peak. A database can do that. But every new link would wait for the trip to the counter, and if the counter fails, no link can be made. So each server takes a block, like the clerks their drawers.

![The counter holds the next free number 18,260,760,000. Server A has the block from 730,000 to 739,999, server B the next, server C the one after](./figures/ranges.svg)
*Figure 10: Server A made `k3Xp9aQ`, because 734,648 lies in its block. It didn't ask anybody.*

Taking a block is one short change in the database: add 10,000 to the counter, and the numbers in between are yours.

- **How often?** 10 M links a day need 1,000 blocks a day, for all servers together. One server makes 35 links a second at the peak, so its block lasts 288 seconds (**calc**).
- **What if the counter is down?** Each server goes on with what it has. If it takes the next block when half of the last one is left, that's at least 144 seconds at the peak, and at least 7 minutes at the average pace.
- **What does a crash cost?** All the numbers that the server still holds. With the next block fetched early that's between 5,000 and 15,000, so 10,000 on average. If each of the ten servers restarts five times a day, 500,000 numbers a day are lost, 5 % on top. After ten years 1.09 % of the names are used instead of 1.04 % (**calc**).
- **In another country** a block saves the trip to the counter, and only that. The row still has to be committed in Frankfurt before the server may say "created". Random names need that same trip and no other.

Databases have this built in. In PostgreSQL a counter is called a *sequence*, and `CREATE SEQUENCE link_number CACHE 10000` gives each connection its own 10,000 numbers. [[2]](#r2) Flickr described its way in 2010: two database servers, of which one gives out the odd numbers and the other the even ones. Some hundred thousand more odd than even numbers were in use after a while, and "this hurts no one". [[3]](#r3) Other ways to make numbers without asking, for example from the clock, belong to [Unique ID Generation](../../../distributed-systems/coordination-services/unique-id-generation/README.md).

| Way | Asks somebody | When it breaks | Can the next name be worked out? |
|---|---|---|---|
| Random, with a unique column | the table, at each new link | not checked: two equal names after hours | no |
| Hash of the address, cut | the table, at each new link | the same, and trying again needs an addition | only by whoever knows the address |
| One counter | the counter, at each new link | the counter is down: no new links | yes |
| **Blocks and a shuffle** | the counter, once in 10,000 links | the counter is set back, and gives out old blocks again ([Repeated Blocks](#st-17)) | not without the secret |

Trying names blindly works against all four, see [Dead & Private Links](#st-18).

**`Decision`**: Curto uses blocks and a shuffle, and it's a close call. For it: no second tries, a key of 8 bytes, and a smaller log in the database ([Link Row & Index](#st-15)). Against it: a counter to look after, and a secret that must never be lost. Random names with a unique column need neither, and for a service a tenth this size they're the better choice.

<a id="na-09"></a>
## `NA-09` Custom Aliases
<!-- Names |  | Two bakers, one word, and a trap that opens years later -->
An alias is a name that a person chooses: `curto.example/BREAD`. No counter helps here, since both bakers want the same word at the same second. The unique column decides, as with the random names. The first commit wins, and the other baker gets the status 409 ("conflict") and a friendly sentence.

Three rules save trouble later:

- **An alias never has seven characters of the 62.** `BAKERY1` is also an ordinary name, and the counter may produce it one day. No unique column would notice, because aliases and numbers live in different tables: one path would then mean two links. Curto refuses aliases of exactly that length. The other way is to look into the other table each time, on both sides.
- **Some words are taken from the start**: `links`, `login`, `admin`, `help`, and everything else that the service itself uses as a path.
- **`BREAD` and `bread` are two names** in this alphabet. For aliases that people say aloud, that's a trap. Curto keeps aliases in small letters only, and turns what somebody types into small letters before it looks.

Aliases live in a table of their own, `alias → number`. An alias costs one more lookup, and the link itself has its number like all others.

<a id="re-10"></a>
## `RE-10` 301, 302, 307 & 308
<!-- Redirects | What the window says | Who remembers the answer, for how long, and what that costs you -->
Vera has two answers, HTTP has four. All of them carry a `Location` header, and the phone goes there by itself. They differ in two questions: may the phone remember the answer without being told so, and what happens to a `POST`?

| Code | Means | A cache may keep it if nothing is said | A `POST` stays a `POST` |
|---|---|---|---|
| **301** | for good | yes | not guaranteed, it may become a `GET` |
| **302** | for now | no | not guaranteed, it may become a `GET` |
| **307** | for now | no | yes |
| **308** | for good | yes | yes |

Sources: [[4]](#r4)

For a short link only the first question matters, because clicks are `GET`s. What the choice does to Curto:

| | 301 and nothing else | 302 |
|---|---|---|
| Second click of the same phone | 0 ms, it doesn't ask | the detour again |
| Load | only the first click of each phone | every click |
| Counting | the first click of each phone, and nobody can say how many are missing | every click |
| New address for an old name | phones that remember never learn of it | works at once |
| A link turns out to be a trap | those phones go on walking into it | can be stopped |

A third column is possible. The header `Cache-Control` says how long an answer may be kept, for any code. In `Cache-Control: private, max-age=90`, the word `private` means that only the phone itself may keep the answer, and no server on the way. `max-age=90` means for 90 seconds. That's Vera's "good for today". With it, 301 loses its terror. `max-age=0` means "ask again before you use it", and `no-store` means "don't keep it at all". What real shorteners send is in [Redirect in Bytes](#cl-13).

**`Decision`**: Curto answers 302 with `Cache-Control: private, max-age=0`. Its customers pay for the numbers of clicks, and a trap has to be stoppable. The price is that it answers a billion clicks a day itself. Phones may keep 301 for as long as they like, so the choice can't be taken back: whoever starts with 302 can go to 301 later, but not the other way round.

<a id="re-11"></a>
## `RE-11` Link Cache
<!-- Redirects |  | How much memory keeps how many clicks away from the table -->
A click is one lookup by one key, and a link hardly ever changes. No question is easier to cache. The path is the one of [Cache-Aside](../../caching-strategies/cache-aside/README.md): look in the cache, ask the table if it isn't there, and store the answer.

How large must the cache be? That depends on how unequal the links are. 500 million links still draw clicks. Sort them by their clicks. A simple rule fits many such lists: the link on place k gets 1 / k^s of the clicks of place 1. It's called a *power law*, and the number s says how steep the list falls:

- **s = 1.0**: place 10 gets a tenth of the clicks of place 1, and place 100 a hundredth. The clicks are concentrated on few links.
- **s = 0.8**: place 10 still gets 16 %, and place 100 gets 2.5 %. The clicks are spread out more.

Curto doesn't know its s before it has measured, so it computes both.

![Two rising curves of the share of clicks that the cache answers, against the number of links in it, from 1 million to 500 million. With s = 1.0 the curve goes from 62 to 100 percent, with s = 0.8 from 17 to 100 percent](./figures/hit-ratio.svg)
*Figure 11: How unequal the links are matters most for a small cache: with 1 M links it answers 17 % or 62 % of the clicks. More memory closes most of the gap: with 250 M links it's 82 % or 95 %. Computed by `cache.py`, for a cache that drops what wasn't used for longest.*

```text
$ python3 cache.py
links in cache  memory   s=0.8 best    LRU   database/s   s=1.0 best    LRU   database/s
           1 M  0.3 GB        27.7%  16.7%       28,939        69.8%  62.1%       13,166
           5 M  1.5 GB        38.8%  26.3%       25,590        77.7%  71.0%       10,061
          25 M  7.5 GB        54.2%  41.6%       20,288        85.5%  80.4%        6,817
          50 M 15.0 GB        62.5%  50.8%       17,087        88.8%  84.6%        5,351
         100 M 30.0 GB        72.0%  62.2%       13,112        92.2%  89.0%        3,821
         250 M 75.0 GB        86.8%  81.8%        6,320        96.6%  95.2%        1,672
most popular link, s=0.8: 3.7 M of 1,000 M clicks a day
links with at least one click on a day, s=0.8: 286 M of 500 M
links with at least one click on a day, s=1.0: 136 M of 500 M
check with 100,000 links and 10,000 places, s=0.8: simulated 46.9%, formula 46.9%
check with 100,000 links and 10,000 places, s=1.0: simulated 73.8%, formula 73.7%
```

*Best* is a cache that knows the most popular links beforehand. *LRU* ("least recently used") is a real one, which drops the link that nobody has used for longest. On a single day not all 500 million are clicked, only 286 or 136 million of them. The last two lines check the formula against a simulation with 100,000 links.

- **There's no small cache that catches nearly everything.** With 15 GB and spread-out clicks, every second click still reaches the table.
- **Memory is cheap compared with thinking about it.** 75 GB fit into one large server or a few small ones, and answer 82 to 95 % of the clicks. 150 GB would hold all 500 million.
- **The table could bear more than you'd expect.** Without any cache, each of the 16 database servers would get 34,722 / 16 = 2,170 lookups a second at the peak, each for one row. With the cache it's at most 6,320 / 16 = 395 (**calc**). The cache also makes answers fast, and keeps most links alive when a database server fails.

What is allowed to fail, then?

| Down | New links | Clicks |
|---|---|---|
| Counter | go on for at least 144 s | not affected |
| All naming servers | stop | not affected |
| One of 16 database servers | 1 in 16 fails | of its links, those in the cache or at the edge still work |
| The whole cache | not affected | all from the table, 2,170/s for each database server |
| One edge | not affected | phones are sent to the next one |

The upper path has to be the more reliable one. A person who can't make a link tries again after lunch. A printed poster can't.

Which numbers do these parts really show, down to the byte, and what broke at others?

# Level 3: Under the hood
One tap on `k3Xp9aQ` in milliseconds and in bytes, then the row behind it, the cipher that hides the counter, and four stories in which somebody read, guessed, lost or closed the book.

| Parameter | Value | Origin |
|---|---|---|
| Trips there and back | phone to edge and to the name lookup 15 ms, phone to Frankfurt and to `example.com` 45 ms, edge to Frankfurt 30 ms | set |
| Work in Frankfurt for one click | 1 ms | set |
| One commit on a network disk | 1.67 ms on average, as elsewhere in this archive | set |
| One answer on the wire | 400 bytes with packets and encryption | set |
| Edges in the world | 50 | set |
| Computer of the measurement | Apple M1 Max, macOS, PostgreSQL 17.10 | |

<a id="cl-12"></a>
## `CL-12` One Click in Slow Motion
<!-- The Click | Second by second | Where 210 ms go between the thumb and the page -->
A phone in Lisbon taps the link during the final. It has never spoken to Curto today. That's the messenger's whole walk: find the window, ask, read the envelope, and set off again.

![Slow motion in nine steps. The phone asks the name lookup, greets Curto's edge, agrees on keys, asks for k3Xp9aQ and has the 302 at 60 ms. Then it does the same with example.com and has the first bytes of the page at 210 ms](./figures/click.svg)
*Figure 12: Curto's part ends at 60 ms. The longer part is the second journey, which would also exist without the short link. Times computed by `click.py`.*

| ms | What happens | At the post office |
|---:|---|---|
| 0 | The phone asks where `curto.example` is ([DNS](../../../networking/dns/dns-resolution/README.md)) | "where's the post office?" |
| 15 | It opens a connection to the edge, one trip ([TCP](../../../networking/tcp/three-way-handshake/README.md)) | "good morning" |
| 30 | Both agree on keys, one trip with TLS 1.3 | "is it really you?" |
| 45 | `GET /k3Xp9aQ` leaves the phone | "where's 812?" |
| 60 | 302 is there, with `Location: https://example.com/final` | the envelope comes back |
| 60 | The phone asks where `example.com` is | he looks for Mill Lane |
| 75 | TCP and TLS again, two trips of 45 ms | |
| 165 | `GET /final` leaves | he rings the bell |
| 210 | The first bytes of the page | somebody opens |

What the detour costs depends on who can answer:

| Who answers | Detour | Sum |
|---|---:|---|
| The phone itself, after a 301 it remembers | 0 ms | |
| The edge has a copy | 60 ms | 15 + 3 × 15 |
| The edge has to ask Frankfurt | 91 ms | 60 + 30 + 1 |
| No edge, the phone asks Frankfurt | 151 ms | 15 + 3 × 45 + 1 |

- **Three of four trips are greetings.** A faster database doesn't help: it's in the 1 ms. An edge that has no copy at all, and only does the greetings close to the phone, already saves 60 of 151 ms.
- **A second short link right after it costs 15 ms**, because the connection is still open. HTTP/3 joins the greetings of TCP and TLS into one trip and makes 45 ms of the 60.
- **`http://` in print costs another journey.** The answer to it is first a redirect to `https://` with the same name. So print the `https://` into the QR code.
- **Chains add up.** A short link that leads to a second shortener, then to a page that sends phones to its mobile version, pays each time.

<a id="cl-13"></a>
## `CL-13` Redirect in Bytes
<!-- The Click |  | 46 bytes of question, 181 of answer, and what three real shorteners send -->
What Vera writes on the envelope is one line of text. Here is the whole conversation in HTTP/1.1, before it's encrypted. Each line ends with two bytes that nobody sees, carriage return and line feed.

```text
$ python3 click.py bytes
  23 bytes  GET /k3Xp9aQ HTTP/1.1
  21 bytes  Host: curto.example
   2 bytes
  46 bytes in all

  20 bytes  HTTP/1.1 302 Found
  37 bytes  Date: Wed, 23 Dec 2026 20:14:07 GMT
  37 bytes  Location: https://example.com/final
  35 bytes  Cache-Control: private, max-age=0
  31 bytes  CDN-Cache-Control: max-age=60
  19 bytes  Content-Length: 0
   2 bytes
 181 bytes in all
```

- `302 Found` is the order "go there", and `Location` says where. The body is empty, because the phone never shows it.
- `Cache-Control: private, max-age=0` is for the phone: don't reuse this without asking.
- `CDN-Cache-Control: max-age=60` is for the edge alone. This header was made for servers of that kind, and a server that understands it has to ignore `Cache-Control`. [[5]](#r5) So the edge answers for a minute, and the phone still asks each time.
- `Date` has to be there from a server with a clock. `Server` and the like can go.
- **Traffic**: with packets and encryption around it, it's 400 bytes per answer. A billion of them are 0.4 TB a day and 111 Mbit/s at the peak. A shortener sells names, and its bytes are almost free.

And this is what real shorteners answered on 23 December 2026, asked with a plain `GET`:

| Asked | Status | Headers that decide about memory | What that means |
|---|---|---|---|
| `bit.ly/test` | 301 | `Cache-Control: private, max-age=90` | "for good", but only for 90 seconds, and only in the phone itself |
| `tinyurl.com/2p9x` | 301 | `Cache-Control: no-store, no-cache, must-revalidate` | "for good", and please forget it at once |
| `youtu.be/dQw4w9WgXcQ` | 303 | `Cache-Control: no-cache, no-store, max-age=0, must-revalidate` | "see there", and ask again each time |

The whole answer of `bit.ly`, without its cookie and four headers that don't matter here:

```text
HTTP/1.1 301 Moved Permanently
Server: nginx
Date: Wed, 23 Dec 2026 03:08:44 GMT
Content-Type: text/html; charset=utf-8
Content-Length: 118
Cache-Control: private, max-age=90
Location: http://en.wikipedia.org/wiki/Chris_Messina_(open_source_advocate)
Via: 1.1 google
```

So "301 or 302?" is only half of the question that's asked in interviews. Search engines and other programs read the number. How long a phone remembers is decided by `Cache-Control`. A plain 301 without that header is the dangerous one, because a cache may then choose a time by itself. [[4]](#r4)[[6]](#r6)

**A 404 can be remembered too.** Like 301, it's one of the codes that a cache may keep if nothing is said. [[4]](#r4) Somebody taps the link on a poster one minute before the campaign is switched on, and gets "not found". So send `Cache-Control: no-store` with each 404.

<a id="cl-14"></a>
## `CL-14` Busy Link
<!-- The Click |  | Why reading one link 4 million times is easy, and counting it isn't -->
In the hour of the final, 4 million people tap `k3Xp9aQ`. That's 1,111 a second, and all of them want the same line in the book. Reading it is no trouble: each edge asks Frankfurt once a minute and answers the rest itself. So Frankfurt sees 50 requests a minute, and whoever counts there counts wrong. The clicks have to be counted at the edges.

Now each edge could report each click, and Frankfurt would change one row in a table of counts:

```sql
UPDATE click_counts SET clicks = clicks + 1 WHERE n = 18260734648;
```

While one change to a row is on its way to the disk, all others wait for that row. A commit on a network disk takes 1.67 ms on average, so one row takes 1000 / 1.67 = 599 changes a second. 1,111 arrive. The line grows by 512 every second, and after a minute 30,700 clicks are waiting. If the phone has to wait for the count as well, its link hangs.

| Way | Changes per second to this row | A crash of one edge loses | The phone waits |
|---|---:|---|---|
| Report each click, change the row each time | 1,111 needed, 599 possible | nothing that was reported | only if the edge answers after the report |
| Each edge adds up in memory and reports once a second | 50 | up to 1 s of its clicks, 22 on average | no |
| Each edge writes one line per click into a log and sends the log to a queue. Somebody adds up later | none | the lines not yet sent | no |

For the second row: 1,111 / 50 = 22 clicks (**calc**). **`Decision`**: the third way for customers who pay per click, since a line holds the time, the country and the kind of device, and can be counted again if somebody made a mistake. How a queue keeps its promises is the subject of [Message Queues](../../../distributed-systems/messaging-models/message-queues/README.md).

**What a click is** has to be decided too. Chat programs open a link to show a preview, and mail scanners open it to look for traps. A link that's sent to a group can have clicks before any person has touched it. So keep the raw lines, and let the rules for robots run afterwards.

<a id="st-15"></a>
## `ST-15` Link Row & Index
<!-- The Book | One line, weighed | 212 measured bytes, and what random names do to the index and the log -->
A line in Vera's book is short. A row in a database is a little longer than what's written in it. Curto's table:

```sql
CREATE TABLE links (
    n        bigint PRIMARY KEY,     -- the number behind the name, 8 bytes
    owner    bigint,                 -- who may change it, 8 bytes
    created  timestamptz,            -- 8 bytes
    expires  timestamptz,            -- 8 bytes, or empty: never
    version  int,                    -- grows by one with each change, 4 bytes
    state    smallint,               -- 1 alive, 2 stopped, 3 trap: 2 bytes
    url      text NOT NULL           -- as long as it is
);
```

The order of the columns counts. PostgreSQL starts an 8-byte value only at a multiple of 8, so an 8-byte column behind a 2-byte one leaves 6 empty bytes in each row. That's why the large ones come first.

The name itself isn't in the table. The program turns `k3Xp9aQ` back into 18,260,734,648 and asks for that. The alternative is to store the name as text. An *index* is the sorted directory with which the database finds a row, in PostgreSQL a [B-tree](../../../data-storage/index-types/b-tree-indexes/README.md) in pages of 8 KB. A million rows of each kind, on an Apple M1 Max. In the last line ten servers use up their blocks side by side, as at Curto:

```text
$ python3 row.py
PostgreSQL 17.10 (Homebrew) | 1 M links, address of 100 bytes
key                    table/row  index/row  index pages full  log/row for the last 100,000
name, random text          174 B     29.5 B          68.69 %             514 B
number, one server         174 B     22.5 B          90.06 %             315 B
number, ten servers        174 B     38.5 B          52.71 %             328 B
```

- **A link weighs about 212 bytes** with a web address of 100: 174 in the table and 38.5 in the index. For 36.5 billion links that's 7.8 TB (**calc**). The 500 of the reference table leave room for longer addresses, a title, and free space. Bitly's 40 billion records took 26 TB in 2023, before copies, so 650 bytes each. [[1]](#r1)
- **One server fills the index from left to right.** A page that's full stays full, 90 % by default. Random names land anywhere, full pages split in two, and on average about two thirds are used.
- **Ten servers are the surprise.** Nine of the ten blocks lie in the middle of the index. A full page there splits into halves, and the numbers go on in the right half only. The left one stays half empty for ever. So the index is even larger than with random names: 38.5 bytes against 29.5. Rebuilding it now and then (`REINDEX`) packs it again, since old numbers never come back.
- **The log is where numbers win**, 328 bytes against 514. Before PostgreSQL changes a page for the first time after a *checkpoint* (the moment at which all changed pages are saved), it writes the whole page into its [log](../../../data-storage/engine-internals/write-ahead-log/README.md). Ten servers touch the same ten pages again and again. Random names touch another page each time.

In the real table the last point is stronger than in the measurement. There the index has a hundred million pages, so practically every new link with a random name touches a page that nobody has touched since the last checkpoint. At the peak that's 347 pages of 8 KB = 2.8 MB/s of log, and one read from the disk for each new link (**calc**). A single server can do that. It's a cost, and no reason to rule out random names.

**Which of the 16 servers has the row?** The one that a hash of `n` names. If each server had a range of numbers instead, all new links and most clicks would go to the last one.

**One address, two names?** If Pohl and Adam both shorten the same address, they get two rows. Each wants to count their own clicks and change their own link. To find existing addresses, the table would need a second index over them, which is larger than the first. It pays only for a service without accounts.

<a id="st-16"></a>
## `ST-16` Shuffled Numbers
<!-- The Book |  | A cipher with 3.5 trillion values, and why a multiplication isn't one -->
Vera shuffles her stack before she uses it. Curto can't shuffle 3.5 trillion cards. It needs a rule that gives every number a place that looks random, never the same place for two numbers, and that can be undone. That's a *permutation*, and one with a secret is a cipher.

The first idea is to multiply. With an odd factor, `n × factor mod 2⁴¹` gives each number a place of its own.

![A cloud of 200 points that lie on clear diagonal lines](./figures/weak.svg)
*Figure 13: 200 numbers in a row, multiplied with a secret factor. The names jump around, and the eye still sees the rule at once. Drawn with the factor in `build/break2.py`.*

The lines give it away. Two names in a row always have the same distance, and that distance *is* the factor. Whoever makes three links in a row has the secret, and with it the counter. `break2.py` below does it in six lines.

A **Feistel network** does it better, and it's the skeleton of old ciphers such as Triple DES. [[17]](#r17) Write the number with 42 bits, and cut it into a left and a right half of 21 bits. Then, in each round:

> new left = right, new right = left XOR mix(round, right)

`mix` is a keyed hash, cut to 21 bits. XOR compares two halves bit by bit and gives 1 where they differ. Doing it twice gives the old value back, and that's the trick: `mix` itself can't be undone, but the round can, because `right` is still there to compute the same `mix` again.

![A cloud of 200 points without any visible order](./figures/strong.svg)
*Figure 14: The same 200 numbers through eight rounds with a secret key. Drawn with `build/step5.py`.*

**The last piece is the size.** 42 bits are 4,398,046,511,104 values, and there are only 3,521,614,606,208 names. If the result is above the last name, the program shuffles it once more, until it fits. That's called *cycle walking*, and Black and Rogaway showed in 2002 that it doesn't weaken the cipher. [[7]](#r7) On average it takes 4.398 / 3.522 = 1.25 passes (**calc**).

- **Two numbers never collide**, by construction: each step can be undone. There's nothing to check.
- **The key can't be changed.** With another key, `k3Xp9aQ` leads to another number, and all printed links are wrong. If the key leaks, new links get eight characters and a new key, and the length tells the program which key to use. With seven characters and a new key, one new name in about 96 would hit an old one at the end, because both keys shuffle the same names.
- **It hides, it doesn't protect.** A rival can't count any more. A stranger can still guess ([Dead & Private Links](#st-18)).
- **With a small cipher, take a known one if it matters.** Eight rounds of a keyed hash are fine for hiding a counter. NIST's FF1 is a standard for encrypting short numbers. It's a Feistel network too, and has ten rounds. [[17]](#r17)

<a id="st-17"></a>
## `ST-17` Repeated Blocks
<!-- The Book |  | The one failure that gives two families the same number again -->
Blocks rest on one promise: the counter only goes forward. Picture the page of the book with the last block being torn out. The next clerk sees the page before it, and gives out the same stack once more.

In a database that happens in two ways, and both are ordinary bad days:

- **A [failover](../../../distributed-systems/replication-mechanics/failover-promotion/README.md).** The counter's server dies, and its replica, a second server that receives all changes a moment later, takes over. If it hadn't received the last change yet, it hands out the last block again.
- **A backup.** The counter is restored from last night. A day of blocks comes again, up to 1,000 of them with 10 million names.

What happens then depends on the table. Without a unique column, the second link silently replaces the first, or two rows answer for one name. With it, the database refuses each repeated number. The naming program sees errors for a whole block, and no old link is harmed.

So there are two cures, and Curto has both:

1. **The primary key stays**, although the numbers are "unique by construction". It's the check on the construction.
2. **After every failover and every restore, the counter jumps ahead**, by more than it can have lost. Curto makes 10 M links a day and jumps by 20 M. That costs 0.0006 % of the names (**calc**).

PostgreSQL does the same thing on a small scale. A sequence writes into its log that it's 32 numbers further than it is, so that it doesn't have to write each time. After a crash up to 32 numbers are skipped, and none is given twice. [[8]](#r8)

<a id="st-18"></a>
## `ST-18` Dead & Private Links
<!-- The Book |  | A trap that has to stop within a minute, and why a short name is no secret -->
Not everybody who rents a box is as friendly as the Nowaks. A short link hides where it leads, and that's just what somebody wants who sends out traps. Curto's rules:

- **Look twice.** The address is compared with lists of known traps when the link is made, and again later. The page behind a link can change after the check.
- **Stop within a minute.** First commit `state = 3` and the next `version` in the table. Then *overwrite* the entry in the cache with "stopped, version 2" instead of deleting it. A redirect program that read the old row a moment earlier still wants to store version 1, and the cache refuses it, because it has a newer one. After a plain delete that late copy would get in and stay for days, the race of [Cache-Aside](../../caching-strategies/cache-aside/README.md). The copies at the edge end after 60 seconds, and phones ask again each time because of `max-age=0`. With a plain 301 this rule couldn't be kept.
- **Say it.** The answer is 410 ("gone"), the code for something that was there and won't come back. [[4]](#r4)
- **Never give a name out twice.** The old cards are still in people's pockets. A name that expired and then belongs to somebody else is a trap that Curto built itself.
- **No circles.** A short link that leads to a short link of the same service can go round for ever. Curto refuses its own host as an address.

**A short link isn't a secret.** Its name can be guessed by trying, whatever cipher made it. At the end of its ten years 1.04 % of Curto's names are used, so one guess in 96 finds a link. Somebody who tries 100 a second finds one every second (**calc**). Longer names change that:

| Length | Names | Guesses per link found, at 36.5 billion links |
|---:|---:|---:|
| 6 | 57 billion | 1.6 |
| 7 | 3,522 billion | 96 |
| 11 | 5.2 × 10¹⁹ | 1.4 billion |

So a document that only its receivers may see gets a name of at least 11 characters, better a real login. And whoever asks for hundreds of names that don't exist is slowed down ([Distributed Rate Limiter](../design-a-distributed-rate-limiter/README.md)).

<a id="rc-19"></a>
## `RC-19` goo.gl, 2018 to 2025
<!-- Real Cases | Closed, counted, guessed, seized | What happens when Google wants to close its window -->
**What people saw.** Google ran its own shortener, `goo.gl`. In 2018 it was closed for new links, with a promise to keep the old ones. In 2024 people read that the old ones would stop as well.

| Date | What Google announced |
|---|---|
| 30 March 2018 | the end of the service. From 13 April nobody new can make links, and after 30 March 2019 nobody at all. But "all existing links will continue to redirect to the intended destination" [[9]](#r9) |
| 18 July 2024 | more than 99 % of the old links "had no activity in the last month". After 25 August 2025 all of them would answer 404, except those made by Google's own apps such as Maps [[10]](#r10) |
| from 23 August 2024 | a growing share of the links shows a warning page first [[10]](#r10) |
| about November 2024 | links without any activity in late 2024 lead to a message that they'll be switched off. Google gave no day for this, only "nine months ago" on 1 August 2025 [[11]](#r11) |
| 1 August 2025 | the plan is changed, 24 days before the date: only the links with that message are to end, all others stay [[11]](#r11) |

**What happened inside.** No post speaks of a fault. Google's reasons were that people find content in other ways today, that many other shorteners had come up, and that the old links were used less and less. [[10]](#r10)

**The cause of the trouble** is in the 99 %. It's a share of *links*, and people are hurt by *cards*. A link in a printed book may be asked for once a year, and then it matters. "No activity in the last month" can't tell it from a dead one. Google's own reason for the change was that the links are "embedded in countless documents, videos, posts and more". [[11]](#r11) The new plan still goes by use, so a card that nobody picked up in late 2024 is lost. How many links there were, and whether the silent ones really went dark on that day, these posts don't say.

**What to take from it.** Decide on the first day what happens on the last. The table is small once nobody changes it any more: Curto's 36.5 billion links with 212 bytes are 7.8 TB, less than one large disk. Two ways are cheap: freeze it and serve it from files without a database, or hand the list to an archive.

*At the post office*: the window wanted to close, and then learned how many gravestones have a box number on them.

<a id="rc-20"></a>
## `RC-20` Tank Numbers, 1940 to 1945
<!-- Real Cases |  | How a few serial numbers told more than spies did -->
**What people saw.** In the Second World War the Allies wanted to know how many tanks Germany built. Their intelligence services estimated about 1,400 a month between June 1940 and September 1942. [[12]](#r12)

![The side of a sand-colored tank in a museum hall, with large steel wheels in two rows and a red 131 on the turret](./figures/tiger-tank.jpg)
*Figure 15: A German Tiger tank in the museum of Bovington. The red 131 isn't a counter. It says where the tank belonged: company 1, platoon 3, tank 1. [[18]](#r18) What gave the factory away were small numbers on parts such as gearboxes and road wheels. Photo: skuds, [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0), [source](https://commons.wikimedia.org/wiki/File:Tiger_Tank,_Bovington_tank_museum.jpg). Scaled down.*

**What happened inside.** Captured and destroyed tanks carried serial numbers on several parts, and the gearboxes were numbered in a row. [[13]](#r13) That's a counter that can be read. If you've seen k numbers and the largest is m, the best simple guess for the whole is

> m + m / k − 1

The idea: k numbers leave gaps between them, and the gap above the largest one is about as long as the average gap below it. With five boxes seen on letters, 118, 305, 467, 590 and 812: 812 + 812 / 5 − 1 = 973 boxes (**calc**, `click.py`).

**The result**, compared with the records that were found after the war:

| Month | From serial numbers | From intelligence | German records |
|---|---:|---:|---:|
| June 1940 | 169 | 1,000 | 122 |
| June 1941 | 244 | 1,550 | 271 |
| August 1942 | 327 | 1,550 | 342 |

The table is from Ruggles and Brodie's report of 1947. [[14]](#r14) The report itself wasn't opened for this page, but two later works quote it with the same numbers. [[12]](#r12)[[19]](#r19)

**The cause** is that a number in a row says more than its owner means to say. For the factory it was the name of one gearbox. For whoever read it, it was also a count of all the others.

**For a shortener** it's easier still. Gregor doesn't have to capture anything, he can buy two links. Even without buying, twenty names found on the web give the size of a readable counter with an error of 3.2 % in the middle case (`click.py`). After the shuffle the same twenty names give no answer, and Exercise 2 lets you try it.

*At the post office*: that's Gregor with his boxes 1,012 and 1,040.

<a id="rc-21"></a>
## `RC-21` Six Characters, 2015 to 2016
<!-- Real Cases |  | Two researchers guess 100 million names, and 42 of 100 lead somewhere -->
**What people saw.** Microsoft's OneDrive had a button that made a short link for a private folder. Such a link looks secret: who would guess six random characters?

**What happened inside.** Martin Georgiev and Vitaly Shmatikov tried. They asked bit.ly, which also ran the short links of OneDrive, for 100 million random names of six characters. 42,229,055 of them existed. [[15]](#r15)

![A field of 100 squares, 42 of them orange](./figures/guesses.svg)
*Figure 16: That's how full a space of 57 billion names was. Each orange square is a link of somebody who never gave it to the finder. After Georgiev and Shmatikov, the places of the squares are drawn at random.*

- 100 million is 0.18 % of all names of six characters. The sample held 19,524 links to OneDrive and its predecessor SkyDrive.
- One link opened more than its own file. Until early 2016 its address showed how to reach the rest of the account. From 2,130 links that still worked they reached 227,276 public files.
- 150 of these 2,130 accounts, about 7 %, had a folder into which anybody could *write*. A stranger could have put a file there that then appears on the owner's computers.
- A seventh character didn't help. Bitly had such names too, but the first character was almost always a 1, so there were no more of them than with six. Of another 100 million guesses, 29 in 100 hit.

**The cause** is the arithmetic of [Key Length](#na-05): six characters are plenty for unique names, and far too few for secret ones.

| Date | What changed |
|---|---|
| 28 May 2015 | Microsoft is told. On 1 August it answers that sharing by short link "appears by design" |
| 15 September 2015 | Google is told about short links of Google Maps, which had the same problem |
| 21 September 2015 | new Maps links have 11 or 12 characters |
| March 2016 | Microsoft removes the button that shortens links in OneDrive. The authors report that Microsoft saw no connection with their report |

*At the post office*: a stranger asked Vera for 100 numbers picked blindly, and for 42 of them she read out an address. Some of those were meant only for friends.

<a id="rc-22"></a>
## `RC-22` vb.ly, 2010
<!-- Real Cases |  | A shortener loses its host, and all its links with it -->
**What people saw.** On or around 23 September 2010 the shortener `vb.ly` stopped working. All its links led nowhere. [[16]](#r16)

**What happened inside.** The table and the program were fine. The *host* was gone. `.ly` belongs to Libya, and the Libyan registry, the office that keeps the list of all `.ly` names, had deleted the entry. A phone that asked where `vb.ly` is got no answer, so it never even reached the window.

Both sides told their story in public. They agree on the deletion, and on little else:

| | The registry [[20]](#r20) | The owners [[16]](#r16)[[21]](#r21) |
|---|---|---|
| Why? | The site was made for links to adult pages, as its owners had said themselves. That broke the rules, wherever those pages lay | There was no adult material on the site, and none of the published rules spoke of it |
| Was there a warning? | "On numerous occasions", and then more than three weeks of failed attempts to reach the owners | None before the deletion, although a renewal notice had reached them by e-mail a month and a half earlier |

**The cause** is a choice made on the first day. Two letters and a clever ending make the shortest possible link. They also put every link under the law of the country whose ending it is, and at the mercy of an office on another continent. And the rules can change: since June 2010, new hosts with fewer than four characters under `.ly` are only for people and companies present in Libya. [[16]](#r16)[[20]](#r20)

**What to take from it.** The host is part of each name and can't be changed on printed cards. So take one under rules that you know, pay for many years ahead, protect the account like the database, and let customers bring a host of their own: then their links survive you.

*At the post office*: the book and the clerks are there, and somebody has taken the building.

# Build your own
A shortener of about 200 lines, made in five steps. It needs Python 3.9 or later and nothing else. All files go into one folder.

<a id="by-23"></a>
## `BY-23` Five Steps
<!-- Build Your Own | Type along | From one numbered line to blocks, shuffle and aliases -->
**Step 1: the book.** SQLite is a small database that comes with Python and keeps everything in one file, or in memory. It numbers the rows by itself, and `lastrowid` is the number of the row that was just written. `with db:` makes one commit out of everything inside it, or takes all of it back if something fails. The number becomes the name.

```python
# Step 1: a numbered book. The number of the line becomes the name.
import sqlite3

DIGITS = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"

def base62(n, width=0):                      # 812 -> "D6"
    name = ""
    while n or len(name) < width:
        n, rest = divmod(n, 62)
        name = DIGITS[rest] + name
    return name

def number(name):                            # "D6" -> 812
    n = 0
    for char in name:
        n = n * 62 + DIGITS.index(char)      # an unknown character raises ValueError
    return n

def open_book(path=":memory:"):
    db = sqlite3.connect(path, timeout=60, check_same_thread=False)
    db.execute("CREATE TABLE IF NOT EXISTS links (n INTEGER PRIMARY KEY, url TEXT NOT NULL)")
    return db

def shorten(db, url):
    with db:                                 # one commit
        return base62(db.execute("INSERT INTO links (url) VALUES (?)", (url,)).lastrowid)

def resolve(db, name):
    row = db.execute("SELECT url FROM links WHERE n = ?", (number(name),)).fetchone()
    return row and row[0]

if __name__ == "__main__":
    db = open_book()
    db.execute("INSERT INTO links VALUES (811, 'https://example.com/the-box-before')")
    name = shorten(db, "https://example.com/nowak/mill-lane-4")
    print("new name    ", name, "=", number(name))
    print("looked up   ", resolve(db, name))
    print("unknown name", resolve(db, "D7"))
    print("largest name of 7 characters", f"{number('zzzzzzz'):,}")
```

```text
$ python3 step1.py
new name     D6 = 812
looked up    https://example.com/nowak/mill-lane-4
unknown name None
largest name of 7 characters 3,521,614,606,207
```

`D7` isn't in the book yet, so the answer is `None`. The program starts at 811, so that the Nowaks get their 812.

**Step 2: the window.** Now the book gets a web server. `POST /links` makes a name, `GET /D6` answers with a redirect. `talk` sends the bytes exactly as they stand there, so that you see what a phone and a server really say to each other.

```python
# Step 2: the window opens. POST /links makes a name, GET /name answers with a redirect.
import re, socket, threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from step1 import open_book, resolve, shorten

class Window(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"
    status = 302                             # 302: ask again next time. 301: for good

    def do_POST(self):
        size = self.headers["Content-Length"] or ""
        url = self.rfile.read(int(size)).decode("latin-1") if re.fullmatch("[0-9]{1,4}", size) else ""
        if not re.fullmatch("https?://[!-~]+", url):         # no space, and above all no line break
            return self.answer(400, None)
        self.answer(201, "/" + shorten(self.server.db, url))

    def do_GET(self):
        try:
            url = resolve(self.server.db, self.path[1:])
        except ValueError:                   # a character that no name has
            url = None
        self.server.clicks += url is not None
        self.answer(self.status if url else 404, url)

    def answer(self, status, location):
        self.send_response(status)
        if location:
            self.send_header("Location", location)
        self.send_header("Content-Length", "0")
        self.end_headers()

    def log_message(self, *args):
        pass

def start(status=302):
    server = ThreadingHTTPServer(("127.0.0.1", 0), type("W", (Window,), {"status": status}))
    server.db, server.clicks = open_book(), 0
    server.db.execute("INSERT INTO links VALUES (811, 'https://example.com/the-box-before')")
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server

def talk(server, text):                      # send exactly these bytes, return the answer
    with socket.create_connection(server.server_address) as s:
        s.sendall(text.replace("\n", "\r\n").encode())
        s.shutdown(socket.SHUT_WR)
        return b"".join(iter(lambda: s.recv(4096), b"")).decode()

if __name__ == "__main__":
    server = start()
    url = "https://example.com/nowak/mill-lane-4"
    for question in (f"POST /links HTTP/1.1\nHost: curto.example\nContent-Length: {len(url)}\n\n{url}",
                     "GET /D6 HTTP/1.1\nHost: curto.example\n\n",
                     "GET /D7 HTTP/1.1\nHost: curto.example\n\n"):
        print("\n".join("> " + line for line in question.strip().split("\n")))
        for line in talk(server, question).strip().split("\r\n"):
            if not line.startswith(("Date", "Server")):      # they change from day to day
                print("<", line)
        print()
```

```text
$ python3 step2.py
> POST /links HTTP/1.1
> Host: curto.example
> Content-Length: 37
>
> https://example.com/nowak/mill-lane-4
< HTTP/1.1 201 Created
< Location: /D6
< Content-Length: 0

> GET /D6 HTTP/1.1
> Host: curto.example
< HTTP/1.1 302 Found
< Location: https://example.com/nowak/mill-lane-4
< Content-Length: 0

> GET /D7 HTTP/1.1
> Host: curto.example
< HTTP/1.1 404 Not Found
< Content-Length: 0
```

Lines with `>` go to the server, lines with `<` come back.

**What a stranger hands in.** The window takes only an address that begins with `http://` or `https://` and has no space or line break. That second rule isn't tidiness. Without it, somebody hands in `https://a.example/`, a line break and `Set-Cookie: session=stranger`. The book keeps all of it, and everybody who opens the short link gets the second line as a header of your own server. This is called **response splitting**. Python's `http.server` doesn't stop it: the first version of this step had the hole, with Python 3.9 as well as 3.14.

**Step 3: Tilda's address book.** A client that behaves like Tilda: after a 301 it writes the address down and never asks again. The family moves after the third letter.

```python
# Step 3: Tilda clicks five times, and the family moves after the third. Run: python3 step3.py 302   or   301
import sys
from step2 import start, talk

def click(server, name, address_book):
    if name in address_book:                 # a 301 was here before: nobody asks the window
        return address_book[name], "own address book"
    head = talk(server, f"GET /{name} HTTP/1.1\nHost: curto.example\n\n").split("\r\n")
    place = next(line[10:] for line in head if line.startswith("Location: "))
    if " 301 " in head[0]:
        address_book[name] = place           # "for good", so she writes it down
    return place, "window"

if __name__ == "__main__":
    server, book = start(int(sys.argv[1])), {}
    talk(server, "POST /links HTTP/1.1\nHost: x\nContent-Length: 31\n\nhttps://example.com/mill-lane-4")
    for i in range(1, 6):
        if i == 4:
            with server.db:
                server.db.execute("UPDATE links SET url = 'https://example.com/harbor-9' WHERE n = 812")
            print("  -- the family moves to harbor-9 --")
        place, source = click(server, "D6", book)
        print(f"letter {i} goes to {place[20:]:12}  asked: {source}")
    print("the window counted", server.clicks, "of 5")
```

```text
$ python3 step3.py 302
letter 1 goes to mill-lane-4   asked: window
letter 2 goes to mill-lane-4   asked: window
letter 3 goes to mill-lane-4   asked: window
  -- the family moves to harbor-9 --
letter 4 goes to harbor-9      asked: window
letter 5 goes to harbor-9      asked: window
the window counted 5 of 5
```

```text
$ python3 step3.py 301
letter 1 goes to mill-lane-4   asked: window
letter 2 goes to mill-lane-4   asked: own address book
letter 3 goes to mill-lane-4   asked: own address book
  -- the family moves to harbor-9 --
letter 4 goes to mill-lane-4   asked: own address book
letter 5 goes to mill-lane-4   asked: own address book
the window counted 1 of 5
```

With 301 two of five letters go to a house where nobody lives any more, and the window has counted one of five. That's Figure 5, and the run with 302 is Figure 6.

**Step 4: two clerks.** Vera and Oskar are two *processes*: two running programs that share no memory, as if they stood on two servers. All they share is the file with the book. In the mode `race`, both look at the last number before either of them writes. `both.wait()` is a barrier: whoever comes first waits there for the other.

SQLite lets only one of them write at a time. The other waits its turn, for up to a minute, and that's the `timeout=60` in step 1. With the usual 5 seconds a clerk can give up on a busy computer.

```python
# Step 4: two clerks are two processes. Run: python3 step4.py race   or   python3 step4.py ranges
import multiprocessing as mp, os, sys, tempfile
from step1 import open_book

def careless(path, clerk, both, out):        # look at the last number, add one, write
    db = open_book(path)
    last = db.execute("SELECT max(n) FROM links").fetchone()[0]
    both.wait()                              # the other clerk is looking too
    try:
        with db:
            db.execute("INSERT INTO links VALUES (?, ?)", (last + 1, clerk))
        out.put((clerk, last + 1, "written"))
    except Exception as e:
        out.put((clerk, last + 1, f"refused: {e}"))

def take_block(db, size):                    # the only moment in which clerks need each other
    with db:                                 # UPDATE locks the book until the commit
        db.execute("UPDATE counter SET next = next + ?", (size,))
        end = db.execute("SELECT next FROM counter").fetchone()[0]
    return range(end - size, end)

def careful(path, clerk, both, out, links=2500, size=1000):
    db = open_book(path)
    both.wait()
    numbers, blocks = iter(()), 0
    for _ in range(links):
        n = next(numbers, None)
        if n is None:                        # the drawer is empty
            numbers, blocks = iter(take_block(db, size)), blocks + 1
            n = next(numbers)
        with db:
            db.execute("INSERT INTO links VALUES (?, ?)", (n, clerk))
    out.put((clerk, blocks, links, len(list(numbers))))

if __name__ == "__main__":
    path = os.path.join(tempfile.mkdtemp(), "book.db")
    db = open_book(path)
    with db:
        db.execute("INSERT INTO links VALUES (811, 'the box before')")
        db.execute("CREATE TABLE counter (next INTEGER)")
        db.execute("INSERT INTO counter VALUES (1001)")
    both, out = mp.Barrier(2), mp.Queue()
    work = careless if sys.argv[1] == "race" else careful
    clerks = [mp.Process(target=work, args=(path, name, both, out)) for name in ("Vera", "Oskar")]
    for c in clerks: c.start()
    results = sorted((out.get() for _ in clerks), key=lambda r: r[-1] == "written", reverse=True)
    for c in clerks: c.join()
    if work is careless:
        for _, n, what in results:           # which clerk is first differs from run to run
            print(f"a clerk wants {n}: {what}")
    else:
        for clerk, blocks, links, left in sorted(results):
            print(f"{clerk:5} wrote {links:,} links, asked for {blocks} blocks, {left} numbers left in the drawer")
        rows, names = db.execute("SELECT count(*), count(DISTINCT n) FROM links WHERE n > 1000").fetchone()
        print(f"{rows:,} links, {names:,} different numbers, highest {db.execute('SELECT max(n) FROM links').fetchone()[0]:,}")
```

```text
$ python3 step4.py race
a clerk wants 812: written
a clerk wants 812: refused: UNIQUE constraint failed: links.n
```

```text
$ python3 step4.py ranges
Oskar wrote 2,500 links, asked for 3 blocks, 500 numbers left in the drawer
Vera  wrote 2,500 links, asked for 3 blocks, 500 numbers left in the drawer
5,000 links, 5,000 different numbers, highest 6,500
```

Without the primary key, both would have been told "written". In the second mode, each clerk took three blocks for 2,500 links and has 500 numbers left. The highest number is 6,500, because the last block ends at 7,000 and wasn't used up. On a slow disk this run can take a minute, since each of the 5,000 links is a commit of its own.

**Step 5: shuffle and aliases.** `shuffle` is the cipher from [Shuffled Numbers](#st-16): it cuts the number into two halves and mixes one into the other, eight times. `hmac` is the keyed hash, a hash function that needs a secret as well. Then come the two bakers. At the end the window of step 2 gets the new names, and the shortener is complete.

```python
# Step 5: numbers that nobody can count, and names that people choose.
import hashlib, hmac, sqlite3
import step2
from step1 import base62, number

NAMES = 62 ** 7                              # 3,521,614,606,208
HALF = 21                                    # 42 bits in two halves: 2**42 is just above NAMES
MASK = 2 ** HALF - 1
SECRET = b"curto-28225"

def mix(r, half):                            # a keyed hash, cut to 21 bits
    h = hmac.new(SECRET, bytes([r]) + half.to_bytes(3, "big"), hashlib.sha256)
    return int.from_bytes(h.digest()[:4], "big") & MASK

def shuffle(n):
    while True:
        left, right = n >> HALF, n & MASK
        for r in range(8):
            left, right = right, left ^ mix(r, right)
        n = left << HALF | right
        if n < NAMES:                        # above the last name: shuffle once more
            return n

def unshuffle(n):
    while True:
        left, right = n >> HALF, n & MASK
        for r in reversed(range(8)):
            left, right = right ^ mix(r, left), left
        n = left << HALF | right
        if n < NAMES:
            return n

def choose(db, alias, url):                  # the unique column decides who was first
    if len(alias) == 7:
        return "refused: 7 characters belong to the counter"
    try:
        with db:
            db.execute("INSERT INTO aliases VALUES (?, ?)", (alias, url))
        return "yours"
    except sqlite3.IntegrityError:
        return "taken"

def shorten(db, url):
    with db:
        n = db.execute("INSERT INTO links (url) VALUES (?)", (url,)).lastrowid
    return base62(shuffle(n), 7)

def resolve(db, name):                       # 7 characters: from the counter. Everything else: an alias
    if len(name) == 7:
        row = db.execute("SELECT url FROM links WHERE n = ?", (unshuffle(number(name)),)).fetchone()
    else:
        row = db.execute("SELECT url FROM aliases WHERE alias = ?", (name,)).fetchone()
    return row and row[0]

if __name__ == "__main__":
    for n in (812, 813, 814, 18_260_734_648):
        name = base62(shuffle(n), 7)
        assert unshuffle(number(name)) == n
        print(f"{n:>14,} -> {name} -> {unshuffle(number(name)):,}")
    step2.shorten, step2.resolve = shorten, resolve      # the window learns the new names
    server = step2.start()
    db = server.db
    db.execute("CREATE TABLE aliases (alias TEXT PRIMARY KEY, url TEXT NOT NULL)")
    for baker, alias in (("Pohl", "BREAD"), ("Adam", "BREAD"), ("Adam", "bread"), ("Adam", "BAKERY1")):
        print(f"Baker {baker} wants {alias:8}", choose(db, alias, f"https://example.com/{baker.lower()}"))
    url = "https://example.com/nowak/mill-lane-4"
    step2.talk(server, f"POST /links HTTP/1.1\nHost: x\nContent-Length: {len(url)}\n\n{url}")
    for name in ("TTTJAF1", "BREAD", "D6"):
        answer = step2.talk(server, f"GET /{name} HTTP/1.1\nHost: x\n\n").split("\r\n")
        print(f"GET /{name:8}", answer[0][9:], *[line for line in answer if line.startswith("Location")])
```

```text
$ python3 step5.py
           812 -> TTTJAF1 -> 812
           813 -> MlkZ90M -> 813
           814 -> eXbTGv7 -> 814
18,260,734,648 -> k3Xp9aQ -> 18,260,734,648
Baker Pohl wants BREAD    yours
Baker Adam wants BREAD    taken
Baker Adam wants bread    yours
Baker Adam wants BAKERY1  refused: 7 characters belong to the counter
GET /TTTJAF1  302 Found Location: https://example.com/nowak/mill-lane-4
GET /BREAD    302 Found Location: https://example.com/pohl
GET /D6       404 Not Found
```

812, 813 and 814 have nothing in common any more. The window now answers for `/TTTJAF1` and for `/BREAD`, and `/D6` is unknown. The secret `curto-28225` was searched for this page, so that number 18,260,734,648 gets the name `k3Xp9aQ`. Yours should come from `secrets.token_bytes(32)` and be kept like a password. `bread` is still free here, because the toy lacks the rule with the small letters.

<a id="by-24"></a>
## `BY-24` Break It
<!-- Build Your Own |  | Two addresses with one name, and a secret that lasts three links -->
**Cut a hash until two addresses share a name.** Nobody checks here, as in many first versions.

```python
# Break it, 1: the name is the beginning of a hash, and nobody looks whether it's taken. Run: python3 break1.py
import hashlib
from step1 import base62

def cut_hash(url, length):
    return base62(int.from_bytes(hashlib.sha256(url.encode()).digest()[:8], "big") % 62 ** length, length)

for length in (3, 4, 5):
    book, i = {}, 0
    while (name := cut_hash(f"https://example.com/{i}", length)) not in book:
        book[name], i = i, i + 1
    print(f"{length} characters: /{book[name]} and /{i} are both {name}, after {i + 1:,} of {62 ** length:,} names ({(i + 1) / 62 ** length:.3%})")
```

```text
$ python3 break1.py
3 characters: /35 and /448 are both 8rG, after 449 of 238,328 names (0.188%)
4 characters: /4940 and /8508 are both 8KJC, after 8,509 of 14,776,336 names (0.058%)
5 characters: /5157 and /15042 are both 0aFT3, after 15,043 of 916,132,832 names (0.002%)
```

The formula 1.25 × √N says 612, 4,818 and 37,935. One run can lie far from the average, in both directions: 8,509 is almost twice as many, 15,043 less than half. The average of 1,000 runs comes close, and `names.py` shows it:

```text
$ python3 names.py
...
4 characters, 1,000 trials: first pair after 4,807 names on average, formula 4,818
7 characters, 5 trials: 2,391,546, 2,697,673, 3,000,934, 3,178,983, 3,215,476 formula 2,351,965
```

The five runs with real names of seven characters all lie above the formula. With only five that's chance.

**Undo a weak shuffle.** Gregor makes three links in a row and sees nothing but names.

```python
# Break it, 2: a rival buys three links in a row and undoes a weak shuffle. Run: python3 break2.py
from step1 import base62, number
from step5 import shuffle

SIZE = 2 ** 41                               # a power of two below 62**7
SECRET_FACTOR = 1_234_567_890_123            # odd, so that every number gets its own name
weak = lambda n: n * SECRET_FACTOR % SIZE

def attack(make, first):                     # sees only names
    a, b, c = (number(base62(make(first + i), 7)) for i in range(3))
    factor = (b - a) % SIZE                  # each step adds the factor once
    if (c - b) % SIZE != factor or factor % 2 == 0:
        return "no pattern"
    return f"the counter stands at {a * pow(factor, -1, SIZE) % SIZE:,}"

print("multiplied:", attack(weak, 18_260_734_648))
print("Feistel:   ", attack(shuffle, 18_260_734_648))
```

```text
$ python3 break2.py
multiplied: the counter stands at 18,260,734,648
Feistel:    no pattern
```

`pow(factor, -1, SIZE)` finds the number that undoes the multiplication. An odd factor always has one, which is why the trick works for Curto, and for Gregor too.

<a id="by-25"></a>
## `BY-25` Exercises
<!-- Build Your Own |  | From a sum on paper to a restored backup -->
1. **On paper.** A smaller service makes 1 M links a day for 5 years. How many names are used with six characters, and how many guesses does a stranger need for a hit?
2. **Be Gregor.** Take twenty numbers at random from 1 to 18,260,734,648 and turn them into names, once with step 1 and once with step 5. What does the formula m + m / k − 1 from [Tank Numbers](#rc-20) say?
3. **Stop a trap.** Give the server of step 2 a way to answer 410 for a stopped link, and make sure that its name never comes back.
4. **Count in groups.** Count 4,500 clicks, once with a commit for each and once with a commit per 1,000. The program dies after the last click. What's lost?
5. **On paper.** Curto's counter is restored from a backup that's 6 hours old. How many names would come twice, how do you notice, and what do you do first?

<details><summary>Answer 1</summary>

5 years are 1,826.25 days, so 1.826 billion links. Six characters give 56.8 billion names: 1.826 / 56.8 = 3.2 % are used. A stranger needs 56.8 / 1.826 = 31 guesses for a hit. For unique names six characters are fine here: at the end a new random name needs 1 / (1 − 0.032) = 1.03 tries. For anything private they aren't.

</details>

<details><summary>Answer 2</summary>

```python
# Exercise 2: how many links are there? Twenty names found on the web answer it. Run: python3 answer2.py
import random
from step1 import base62, number
from step5 import shuffle

LINKS = 18_260_734_648                       # what the rival wants to know
rng = random.Random(8)
found = [rng.randint(1, LINKS) for _ in range(20)]

def guess(names):
    largest = max(number(name) for name in names)
    return largest + largest / len(names) - 1

print(f"names from step 1: {guess([base62(n, 7) for n in found]):21,.0f}")
print(f"names from step 5: {guess([base62(shuffle(n), 7) for n in found]):21,.0f}")
print(f"the truth:         {LINKS:21,}")
```

```text
$ python3 answer2.py
names from step 1:        18,679,864,508
names from step 5:     3,630,399,095,489
the truth:                18,260,734,648
```

The names of step 1 give the truth with an error of 2 %. The names of step 5 say 3.6 trillion, which is just the number of all possible names. Gregor learns how long a name is, and he knew that before.

</details>

<details><summary>Answer 3</summary>

```python
# Exercise 3: a link dies. 410 for ever, and its name is never given out again. Run: python3 answer3.py
from step1 import number
from step2 import Window, start, talk

class Careful(Window):
    def do_GET(self):
        row = self.server.db.execute("SELECT url FROM links WHERE n = ?", (number(self.path[1:]),)).fetchone()
        if row == ("",):
            self.answer(410, None)           # the row stays, only its address is gone
        else:
            super().do_GET()

server = start()
server.RequestHandlerClass = Careful
make = lambda url: talk(server, f"POST /links HTTP/1.1\nHost: x\nContent-Length: {len(url)}\n\n{url}").split("\r\n")
ask = lambda: talk(server, "GET /D6 HTTP/1.1\nHost: x\n\n").split("\r\n")[0]
make("https://example.com/trap")
print("before:", ask())
with server.db:
    server.db.execute("UPDATE links SET url = '' WHERE n = 812")
print("after: ", ask())
print("next:  ", next(line for line in make("https://example.com/cake") if line.startswith("Location")))
```

```text
$ python3 answer3.py
before: HTTP/1.1 302 Found
after:  HTTP/1.1 410 Gone
next:   Location: /D7
```

The row stays, with an empty address. So its number is still taken, and the next link gets `D7`. If you delete the row instead, and it's the last one, SQLite gives its number out again.

</details>

<details><summary>Answer 4</summary>

```python
# Exercise 4: count clicks in memory, write them down in groups. Run: python3 answer4.py
import collections, os, sqlite3, tempfile

def book():
    db = sqlite3.connect(os.path.join(tempfile.mkdtemp(), "clicks.db"))
    db.execute("CREATE TABLE clicks (n INTEGER PRIMARY KEY, total INTEGER NOT NULL)")
    db.execute("INSERT INTO clicks VALUES (812, 0)")
    db.commit()
    return db

def write(db, counts):
    with db:
        db.executemany("UPDATE clicks SET total = total + ? WHERE n = ?", [(c, n) for n, c in counts.items()])
    counts.clear()

for group in (1, 1000):
    db, counts, commits = book(), collections.Counter(), 0
    for click in range(1, 4501):             # killed after click 4,500: what's in memory is gone
        counts[812] += 1
        if click % group == 0:
            write(db, counts)
            commits += 1
    total = db.execute("SELECT total FROM clicks").fetchone()[0]
    print(f"groups of {group:5,}: {commits:5,} commits, {total:,} of 4,500 clicks written, {sum(counts.values())} lost")
```

```text
$ python3 answer4.py
groups of     1: 4,500 commits, 4,500 of 4,500 clicks written, 0 lost
groups of 1,000:     4 commits, 4,000 of 4,500 clicks written, 500 lost
```

500 clicks were still in memory. 4 commits instead of 4,500, for a loss that's never larger than one group. If you also write once a second, no matter how full the group is, a quiet link doesn't wait for hours.

</details>

<details><summary>Answer 5</summary>

Six hours at the average pace are 10 M / 4 = 2.5 million names, in 250 blocks. You notice it by a flood of errors from the primary key when the servers take new blocks. If there's no unique column, you notice it by customers whose links lead to strangers.

First stop the naming servers, so that no more blocks are taken. Clicks go on, they don't need the counter. Then set the counter to the highest number in the table plus a reserve, because servers may hold blocks above it. 100 blocks = 1 million is plenty for ten servers. Then start the servers again, so that they forget the old blocks they still hold.

</details>

More to try: `python3 cache.py` and `python3 click.py` print the tables of Level 2 and 3, and `python3 row.py` weighs a row if you have PostgreSQL 17 (`PGBIN` names its folder).

# Reference
For looking up: the mistakes, the formulas and the words of this page, and where its numbers come from.

<a id="rf-26"></a>
## `RF-26` What People Get Wrong
<!-- Reference | Look it up | Seven sentences that sound right -->
| People say | What's true |
|---|---|
| "A hash of the address is unique" | The whole hash practically is. Cut to seven characters, the first two addresses share a name after about 2.35 million links |
| "Only 1 % of the names are used, so a check isn't worth it" | The new name is compared with *all* old ones. After ten years, 189 million pairs would be equal |
| "301 is cached for ever, 302 never" | `Cache-Control` decides for both. bit.ly sends 301 for 90 seconds, and a 302 with `max-age` is kept as well |
| "Base62 hides the number" | It's only another way to write it. Everybody can turn it back |
| "The database is the hard part" | Clicks are lookups of one row. The hard parts are names, counting, traps and the last day |
| "Blocks can't collide, so the unique column can go" | After a failover or a restored backup they can. The column is what notices |
| "Nobody can guess a random name" | At 1.04 % used, one guess in 96 finds a link |

<a id="rf-27"></a>
## `RF-27` Formulas & Glossary
<!-- Reference |  | Five formulas with Curto's numbers, and the words of this page -->
| Question | Formula | Curto |
|---|---|---|
| How many names? | 62^length | 62⁷ = 3,521,614,606,208 |
| When does the first random pair come? | 1.25 × √N | 2.35 M names, 5.6 hours |
| Chance of a pair among n names | 1 − e^(−n² / 2N) | 13 % for 1 M |
| Tries per random name | 1 / (1 − share used) | 1.01 after 10 years |
| How long does a block last? | size / new links per second and server | 10,000 / 34.7 = 288 s |
| How many exist, from k numbers seen? | m + m / k − 1 | 973 boxes from five |

| Word | Meaning |
|---|---|
| **Alias** | a name chosen by a person |
| **Base62** | writing a number with the 62 digits `0-9A-Za-z` |
| **Birthday problem** | among many random things, two equal ones come far sooner than one expects |
| **Block** | a range of numbers that belongs to one server |
| **Cycle walking** | shuffle again until the result fits into a smaller range |
| **Edge** | a server near the reader that answers with copies |
| **Feistel network** | a way to build a cipher that can be undone from a function that can't |
| **LRU** | a cache that drops what wasn't used for longest |
| **Permutation** | a new order in which nothing is lost and nothing comes twice |
| **Redirect** | a response with a status from 300 to 399 and a `Location` |

<a id="rf-28"></a>
## `RF-28` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Z. McCormick, "From MySQL to NoSQL: Bitly's big move to Bigtable", Google Cloud Blog, 19 July 2023 [link](https://cloud.google.com/blog/products/databases/bitly-migrates-link-data-from-mysql-to-bigtable-for-scalability) | `read` |
| <a id="r2"></a>2 | PostgreSQL 17 documentation, "CREATE SEQUENCE" [link](https://www.postgresql.org/docs/17/sql-createsequence.html) | `read` |
| <a id="r3"></a>3 | Flickr, "Ticket Servers: Distributed Unique Primary Keys on the Cheap", 8 February 2010 [link](https://code.flickr.net/2010/02/08/ticket-servers-distributed-unique-primary-keys-on-the-cheap/) | `read` |
| <a id="r4"></a>4 | R. Fielding, M. Nottingham, J. Reschke, RFC 9110, "HTTP Semantics", 2022, sections 15.1, 15.4 and 15.5.11 [link](https://www.rfc-editor.org/rfc/rfc9110.txt) | `read` |
| <a id="r5"></a>5 | S. Ludin, M. Nottingham, Y. Wu, RFC 9213, "Targeted HTTP Cache Control", 2022 [link](https://www.rfc-editor.org/rfc/rfc9213.txt) | `read` |
| <a id="r6"></a>6 | R. Fielding, M. Nottingham, J. Reschke, RFC 9111, "HTTP Caching", 2022, section 4.2.2 [link](https://www.rfc-editor.org/rfc/rfc9111.txt) | `read` |
| <a id="r7"></a>7 | J. Black, P. Rogaway, "Ciphers with Arbitrary Finite Domains", CT-RSA 2002 [link](https://web.cs.ucdavis.edu/~rogaway/papers/subset.pdf) | `read` |
| <a id="r8"></a>8 | PostgreSQL 17.10 source code, `src/backend/commands/sequence.c`, `SEQ_LOG_VALS` [link](https://raw.githubusercontent.com/postgres/postgres/REL_17_10/src/backend/commands/sequence.c) | `read` |
| <a id="r9"></a>9 | M. Hermanto, "Transitioning Google URL Shortener to Firebase Dynamic Links", Google Developers Blog, 30 March 2018 [link](https://developers.googleblog.com/en/transitioning-google-url-shortener-to-firebase-dynamic-links/) | `read` |
| <a id="r10"></a>10 | S. Chandel, E. Mathokkil Babu, "Google URL Shortener links will no longer be available", Google Developers Blog, 18 July 2024, updated 1 August 2025 [link](https://developers.googleblog.com/en/google-url-shortener-links-will-no-longer-be-available/) | `read` |
| <a id="r11"></a>11 | Google, "We're updating our plans for goo.gl links", 1 August 2025 [link](https://blog.google/technology/developers/googl-link-shortening-update/) | `read` |
| <a id="r12"></a>12 | Wikipedia, "German tank problem", with the table of Ruggles and Brodie, p. 89 [link](https://en.wikipedia.org/wiki/German_tank_problem) | `read` |
| <a id="r13"></a>13 | "How math helped the Allies win World War II", Scientific American [link](https://www.scientificamerican.com/article/how-math-helped-the-allies-win-world-war-ii/) | `read` |
| <a id="r14"></a>14 | R. Ruggles, H. Brodie, "An Empirical Approach to Economic Intelligence in World War II", Journal of the American Statistical Association 42, 1947 | `lit` |
| <a id="r15"></a>15 | M. Georgiev, V. Shmatikov, "Gone in Six Characters: Short URLs Considered Harmful for Cloud Services", 2016 [link](https://arxiv.org/abs/1604.02734) | `read` |
| <a id="r16"></a>16 | B. Metcalfe, "The .ly domain space to be considered unsafe", 6 October 2010 [link](https://benmetcalfe.com/blog/2010/10/the-ly-domain-space-to-be-considered-unsafe/) | `read` |
| <a id="r17"></a>17 | M. Dworkin, NIST Special Publication 800-38G, "Methods for Format-Preserving Encryption", 2016, sections 2 and 4.5 [link](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-38G.pdf) | `read` |
| <a id="r18"></a>18 | Wikipedia, "Tiger 131" [link](https://en.wikipedia.org/wiki/Tiger_131) | `read` |
| <a id="r19"></a>19 | C. M. Simon, "A Bayesian treatment of the German tank problem", 2023, table 1 [link](https://arxiv.org/abs/2301.00046) | `read` |
| <a id="r20"></a>20 | NIC.ly, "NIC.LY statement regarding the decision to block vb.ly", October 2010, kept by the Wayback Machine [link](https://web.archive.org/web/20101010132227/http://nic.ly/anvp.php) | `read` |
| <a id="r21"></a>21 | B. Metcalfe, "Our response to NIC.ly's statement on the vb.ly domain deletion", 8 October 2010 [link](https://benmetcalfe.com/blog/2010/10/our-response-to-nic-lys-statement-on-the-vb-ly-domain-deletion/) | `read` |
