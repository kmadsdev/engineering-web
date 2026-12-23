<!-- AD-07.19 | deep | M -->
# Architecture Decision Records (ADRs)
`AD-07.19` [System Design](../../README.md) › Design Process › Architecture Records · about 61 minutes

A decision outlives the people who made it. Years later somebody finds its result, a rope across a jetty or a strange line in a program, and has to guess whether it may go. An architecture decision record is one page that spares them the guess: what was decided, why, what else was possible, what it costs, and when to look at it again. After this page you can write such a record, replace it without losing the old one, let a program guard the whole collection, and say what it costs.

**Needs**: nothing for Level 1. For the program in Build your own it helps to have used Git before. **Leads to**: [Constraints & Assumptions](../../requirements/constraints-assumptions/README.md), [C4 Model](../c4-model/README.md), [Quality Attribute Scenarios (ATAM)](../quality-attribute-scenarios/README.md), [Reference Architectures](../reference-architectures/README.md), [Simplicity vs Flexibility](../../core-trade-offs/simplicity-vs-flexibility/README.md), [Deprecation & Sunset](../../system-evolution/deprecation-sunset/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <tr><td colspan="4" align="left"><b>Level 1: The idea</b> · You've never heard of it · about 8 minutes</td></tr>
    <!-- The Idea -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>The Idea</h3>
    <h8>A scene</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Rope across the Jetty</a></td><td>How a sensible person removes the one thing that kept the boats safe</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Book with Numbered Pages</a></td><td>What five short answers on one page would have changed</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">From Jetty to Web Shop</a></td><td>What the rope, the rock and the book are in a computer system</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 16 minutes</td></tr>
    <!-- Writing -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Writing</h3>
    <h8>One page per decision</h8></td>
    <td nowrap><code>WR-04</code></td><td><a href="#wr-04">Decisions Worth a Record</a></td><td>Which decisions get a page, and which would only fill the book</td></tr>
    <tr><td nowrap><code>WR-05</code></td><td><a href="#wr-05">Complete Record</a></td><td>What a whole record looks like, with real reasons and real numbers</td></tr>
    <tr><td nowrap><code>WR-06</code></td><td><a href="#wr-06">Context & Forces</a></td><td>How the context lets a stranger check the decision years later</td></tr>
    <tr><td nowrap><code>WR-07</code></td><td><a href="#wr-07">Alternatives, Downsides & Dissent</a></td><td>Why the ways not taken are the part that readers need most</td></tr>
    <!-- Lifecycle -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Lifecycle</h3>
    <h8>From proposed to replaced</h8></td>
    <td nowrap><code>LI-08</code></td><td><a href="#li-08">Status & Supersession</a></td><td>Why an old record is replaced and never rewritten</td></tr>
    <tr><td nowrap><code>LI-09</code></td><td><a href="#li-09">Look-Again Conditions</a></td><td>How a decision says itself when it's out of date</td></tr>
    <!-- In a Team -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>In a Team</h3>
    <h8>Which text for what</h8></td>
    <td nowrap><code>TE-10</code></td><td><a href="#te-10">ADR, RFC & Design Doc</a></td><td>Which document argues, which one decides, which one explains</td></tr>
    <tr><td nowrap><code>TE-11</code></td><td><a href="#te-11">Price of a Record</a></td><td>How often a page has to help until it has paid for itself</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 23 minutes</td></tr>
    <!-- In Motion -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>In Motion</h3>
    <h8>From proposal to replacement</h8></td>
    <td nowrap><code>MO-12</code></td><td><a href="#mo-12">Life of a Record</a></td><td>What happens to one page and one line of code in three and a half years</td></tr>
    <tr><td nowrap><code>MO-13</code></td><td><a href="#mo-13">Real Record & Its Git History</a></td><td>What a record of a government website shows about haste and links</td></tr>
    <tr><td nowrap><code>MO-14</code></td><td><a href="#mo-14">Two Records, One Number</a></td><td>Why Git merges two pages with the same number without a word</td></tr>
    <tr><td nowrap><code>MO-15</code></td><td><a href="#mo-15">From Code to Record</a></td><td>How the person with the scissors finds a page they've never heard of</td></tr>
    <tr><td nowrap><code>MO-16</code></td><td><a href="#mo-16">Years until Nobody Knows</a></td><td>How soon a reason is gone, if a fifth of the people leaves each year</td></tr>
    <tr><td nowrap><code>MO-17</code></td><td><a href="#mo-17">Records of Three Repositories</a></td><td>What 147 real records say about writing, replacing and forgetting</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>Three ropes</h8></td>
    <td nowrap><code>RC-18</code></td><td><a href="#rc-18">Debian and the Line without a Reason</a></td><td>How removing one line made the keys of two years guessable</td></tr>
    <tr><td nowrap><code>RC-19</code></td><td><a href="#rc-19">Ariane 5 and the Reason That Stayed Behind</a></td><td>How a rule of an old rocket brought down a new one</td></tr>
    <tr><td nowrap><code>RC-20</code></td><td><a href="#rc-20">Cosmos SDK and the Page That Points Nowhere</a></td><td>How two ideas are marked as replaced by one that was given up</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 12 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>A book in five steps</h8></td>
    <td nowrap><code>BY-21</code></td><td><a href="#by-21">New Page & Replacement</a></td><td>How a page gets its number, and how two pages point to each other</td></tr>
    <tr><td nowrap><code>BY-22</code></td><td><a href="#by-22">Check of the Links, and How to Break It</a></td><td>What a program can find in a folder of pages without understanding one</td></tr>
    <tr><td nowrap><code>BY-23</code></td><td><a href="#by-23">Look Again, Guard & Build Server</a></td><td>How a page speaks up on the right day and at the right file</td></tr>
    <tr><td nowrap><code>BY-24</code></td><td><a href="#by-24">Exercises</a></td><td>Four things to compute and build, and one to write</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>To look up</h8></td>
    <td nowrap><code>RF-25</code></td><td><a href="#rf-25">What People Get Wrong</a></td><td>Eight sentences that sound right and aren't</td></tr>
    <tr><td nowrap><code>RF-26</code></td><td><a href="#rf-26">Template & Glossary</a></td><td>A page to copy, and each word in one line</td></tr>
    <tr><td nowrap><code>RF-27</code></td><td><a href="#rf-27">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A rowing club on a small lake. No computer needed.

<a id="id-01"></a>
## `ID-01` Rope across the Jetty
<!-- The Idea | A scene | How a sensible person removes the one thing that kept the boats safe -->
Signe is the new caretaker of a rowing club. On her first day she walks along the water. The club has two jetties. Across the second one hangs a thick rope, so nobody can use it, and on sunny days the boats wait in line at the first. She asks around. Nobody knows what the rope is for. Old Albin, who looked after everything for twenty years, would know, but he has moved to the coast.

![A calm bay with a red wooden hut, two narrow wooden jetties and two small boats tied up between rocks](./figures/jetty.jpg)
*Figure 1: Small jetties, small boats, and a shore full of rocks. The rocks above the water are easy to see. Photo: W.carter, [CC0](https://creativecommons.org/publicdomain/zero/1.0/), [source](https://commons.wikimedia.org/wiki/File:Fishing_hut,_jetties_and_boats_in_Loddebo.jpg). Scaled down.*

So she does what most of us would do. The rope is in everybody's way, nobody can name a reason for it, and she cuts it.

![Three pictures. In April Signe cuts the rope at jetty 2. On a dry Sunday in August Pim's boat hits a rock below the water. In the evening they understand what the rope was for](./figures/cut.svg)
*Figure 2: For four months Signe was right. The reason for the rope shows itself only when the lake is low.*

All spring the second jetty is a success. Then comes a dry August, and the lake sinks. On a Sunday Pim rows up to jetty 2 and hits a rock that lies 20 cm below the surface. He gets wet, and the boat gets a hole.

![A lake from the side. A rope closes the way to jetty 2. A rock lies deep under the water in most months, and close below the surface in a dry August](./figures/lake.svg)
*Figure 3: The rope was the answer to a question that comes up in one month of a dry year. In April there's nothing to see.*

Signe wasn't careless. She looked, and she asked. The reason existed only in Albin's head, and his head had moved to the coast. She had two choices, and both were blind: leave the rope there for ever without knowing why, or cut it without knowing why.

<a id="id-02"></a>
## `ID-02` Book with Numbered Pages
<!-- The Idea |  | What five short answers on one page would have changed -->
That evening the club buys a book. From now on every decision that would puzzle a newcomer gets one page with a number, and each page answers the same five questions:

1. **What** did we decide?
2. **Why?** What was true on that day?
3. **What else** was possible, and why didn't we take it?
4. **What does it cost us?** Each decision has a bad side.
5. **When do we look at it again?**

They begin with the strange things that already exist. Signe telephones Albin, and the rope, which is back in its place, gets page 7. The page also names two other ways that they thought of, so that nobody has to think them through again: a warning sign, which rowers would miss, and a buoy, a floating marker above the rock, which costs 300 euros every year while the rope costs nothing. And it names the bad side of the rope: one jetty that nobody can use. And the last line says: *look again if the rock is gone.*

![Three pictures. Page 7 holds the rope, its reason, two other ways and its price. Years later the rock is blown up. Page 31 replaces page 7, and page 7 stays in the book with the number 31 on it](./figures/book.svg)
*Figure 4: The book doesn't keep the rope for ever. It says when the rope may go.*

Years later the town blows up the rock. Signe opens the book, reads page 7, and sees that its reason is gone. Now she can take the rope away and sleep well. She doesn't tear out page 7, and she doesn't write over it. She writes a new page, number 31: no rope, because the rock is gone. On page 7 she notes "now: page 31".

Why keep a page that no longer counts? Because the next caretaker will find two old posts at jetty 2 and wonder. Page 7 tells what they were for, and page 31 why they're empty.

<a id="id-03"></a>
## `ID-03` From Jetty to Web Shop
<!-- The Idea |  | What the rope, the rock and the book are in a computer system -->
Programs are full of ropes. Somebody new opens the program of a web shop and finds that each order is stored twice. That's slow, it's ugly, and nobody in the room knows why. Deleting the second copy takes five minutes. And it works, on every day except the busiest one of the year. On that evening the shop has more to do than it can, and customers who want to pay can't.

![Signe wants to change the program. A note at the strange line says: see page 7. Next to the program lies a folder with the pages 7 and 31. A second program looks at every change](./figures/shop.svg)
*Figure 5: The book is a folder next to the program. The strange line carries the number of its page, so Signe finds the page without knowing that the book exists. And a second program reminds whoever overlooks the note.*

The book is a folder of small text files, one per decision. Such a file is called an **architecture decision record**, or ADR for short. "Architecture" means the decisions about a building or a program that are hard to change later: where the walls stand, and not which color they have.

| Word | At the lake | In plain words |
|---|---|---|
| **Decision** | a rope across jetty 2 | what was chosen when more than one way was open |
| **Context** | a rock, close below the surface in a dry August | what was true on the day of the decision |
| **Alternative** | a sign, a buoy | a way that was possible and wasn't taken, with the reason |
| **Consequence** | one jetty that nobody can use | what the decision makes better and what it makes worse |
| **Record** | page 7 | one decision on one page |
| **Condition** | "look again if the rock is gone" | the event after which the decision may be wrong |
| **Superseded** | "now: page 31" | replaced by a newer record, but still there to read |

**Where the picture stops being true.** Everybody sees a rope. A decision in a program is often invisible: nothing hangs there that says "I'm here on purpose". So the program has to point to the page. And at the club Signe writes in the book alone. In a company several people write new pages in the same hour, and two of them may take the same number. Level 3 shows how that happens.

**Where you've met it.** The note on a fuse box, "don't switch off, freezer", is a record with its reason. A sign that says only "don't switch off" is a rope. Laws often begin with the reasons for which they were made. And the minutes of a meeting that say "we agreed on B", without A and without a why, are the page that this club would have liked to have and didn't.

**In one breath**: people leave, and their reasons leave with them, so a team writes down each important decision on one page while it still knows the reason. The page says what, why, what else was possible, what it costs and when to look again. If the reason goes away, a new page replaces the old one, and the old one stays readable.

That's easy with one rope and one book. How does it work when seven people change a program every day, and the reason is a sum that only comes out wrong on one evening of the year?

# Level 2: How it works
The club becomes Maré, a web shop with a million orders a day. Signe is a new engineer in the team that looks after the orders, Albin was one of the people before her, and Pim is a customer.

The words that this level needs:

- A **database** is the program that keeps the orders safe. A **core** is the part of a computer that does the work, and a machine has several. One core does one thing at a time.
- A **repository** is a folder with all files of a program and with their whole history. **Git** is the tool that keeps this history.
- A **commit** is one saved change in that history, with a date, an author and a sentence about it.
- A **pull request** is a change that somebody proposes and others read before it becomes part of the program.
- A **build server** runs checks on every proposed change. If one fails, the change can't go in.
- A **server** is a computer that answers questions from other computers over the network.
- A **cache** keeps answers for a while, so that the same question needn't be worked out twice.
- **ms** is a millisecond, a thousandth of a second, and **46/s** means 46 in each second.
- **Black Friday** is a Friday in late November with special prices, for many web shops the busiest day of the year.
- A **copy in the search index**: the shop has a second store, made for searching. It's fast at finding things, and it can be a few seconds behind.

![Pim pays, and the orders service writes the order to the database. A job copies it to the search index. The list my orders reads the copy, and not the database](./figures/system.svg)
*Figure 6: Record 7 is about the last arrow: the list reads the copy and leaves the database alone.*

This is the way of one order through the shop:

1. Pim pays. The **orders service**, the program that takes the orders, writes his order to the database.
2. He sees the page "Thank you", which comes from the same program.
3. Within 30 seconds a **job**, a program that runs by itself without anybody clicking, copies the order to the search index.
4. Later Pim opens the list "my orders". It reads the copy.

The records are text files in the folder `doc/adr`, in the same repository as the program. One change goes through these stations:

1. Somebody sees that a decision is needed, and writes a record with the status "Proposed".
2. The team reads it in a pull request, asks, and improves it.
3. The team decides. The status becomes "Accepted" or "Rejected".
4. The program is changed, and the strange place gets a comment with the number of the record.
5. Whoever wants to change that place later finds the number, reads the page, and decides with open eyes.
6. If the reason is gone, a new record replaces the old one.

## Reference shop
| Parameter | Value | Origin |
|---|---|---|
| Records of the orders service | 36, from January 2022 to December 2026 | set |
| Record that this page follows | ADR-0007, October 2022, replaced by ADR-0031 in February 2026 | set |
| Orders database | 8 cores, since February 2026 32 cores | set |
| Orders | 46/s at the peak of an ordinary evening, 116/s on Black Friday | set |
| Lists "my orders" | 200/s at the ordinary peak, 500/s on Black Friday | set |
| Work per order | 40 ms of one core of the database | set |
| Work per list | 8 ms of one core of the database | set |
| Delay of the copy | up to 30 s | set |
| Search index | has room for 1,500 more requests a second. On Black Friday it gets 500 lists and 116 copies | set |
| Deciders | 8: the seven people of the orders team, and Theo from search | set |
| People who leave | 20 % a year | set |
| Writing a record | 45 minutes, and 10 minutes for each of 8 readers | set |
| The same talk again | 8 people for an hour | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude.

<a id="wr-04"></a>
## `WR-04` Decisions Worth a Record
<!-- Writing | One page per decision | Which decisions get a page, and which would only fill the book -->
The club writes no page about the color of the towels. Michael Nygard, whose text of November 2011 made these records popular, keeps them for decisions that are "architecturally significant": those that affect the structure, the qualities of the system such as speed or safety, the things that others depend on, or the way it's built. [[1]](#r1)

Two questions are enough in daily work:

- **Would it be expensive to change later?** A store for orders, a format that other companies read, a language: yes. The name of a variable: no.
- **Would a newcomer want to undo it?** If the result looks wrong and is right, it needs a page, even when it's small. That's the rope.

| Decision at Maré | Expensive to change? | Looks wrong? | Record? |
|---|---|---|---|
| Orders are kept in PostgreSQL, a database | yes | no | yes |
| The list "my orders" reads a copy | a few days | yes | yes, ADR-0007 |
| Prices are copied into each order | yes | yes | yes: the price may change tomorrow, the order may not |
| Tests run in random order | no | a little | a comment is enough |
| Buttons are blue | no | no | no |

The second question finds the pages that help most often. A team remembers which database it uses. What gets lost is why the odd thing is there.

What doesn't belong in a record: how the program works in detail. That changes every week, and the page would be wrong in a month. The record holds what stays true: on that day, with those facts, we chose this.

<a id="wr-05"></a>
## `WR-05` Complete Record
<!-- Writing |  | What a whole record looks like, with real reasons and real numbers -->
Page 7 of Maré's book is this file, `doc/adr/0007-the-list-my-orders-reads-a-copy.md`. The program `life.py` writes it into a real Git repository and prints it:

```text
$ python3 life.py record
# 7. The list my orders reads a copy

Date: 2022-10-07

## Status

Accepted

Look again: 2025-10-01, or db_cores >= 16
Guards: shop/my_orders.py

## Context

The orders database has 8 cores. It takes the orders, and it answers the list "my orders".

| Evening | Orders | Lists | Cores needed |
|---|---|---|---|
| ordinary peak | 46/s x 40 ms = 1.84 | 200/s x 8 ms = 1.60 | 3.44 of 8 |
| Black Friday | 116/s x 40 ms = 4.64 | 500/s x 8 ms = 4.00 | 8.64 of 8 |

On Black Friday that's more than there is, and then customers can't pay.
It is 25 November, seven weeks from now. The search index has room for 1,500 more requests a second.

Options:
1. A database machine with 16 cores. No: twice the price all year, for one day.
2. A second database server that only reads. No: nobody in the team has run one, and there are seven weeks.
3. A cache for the lists. No: most customers look once, so hardly any answer is used twice.
4. A copy of each order in the search index. Yes: 500 lists and 116 copies are 616 of 1,500 requests, 41 %.

## Decision

The orders service writes each order to the database, and a job copies it to the search index.
`shop/my_orders.py` reads the list from the copy. The database stays the truth.
Decided by the orders team (seven people) and Theo from search. Rosa was against it: "We will need
the second server anyway, so let's learn it now."

## Consequences

- Good: the database needs 4.64 of 8 cores on Black Friday, 58 %.
- Bad: every order is stored twice. A job compares both each night, and somebody reads its report.
- Bad: if the search index stops, the list stops too.
- Bad: the list can be 30 s behind. Who has just paid sees the order on the page "Thank you", not in the list.
```

The parts are those of Nygard's text, which names them in this order: title, context, decision, status, consequences. [[1]](#r1) Here the status stands at the top, because it's what a reader has to know first. Four things are added. The first is the date. The options stand in the context, because he has no place of their own for them. `Look again` and `Guards` are two lines that a program can read: the first says when to open the page again, the second names the file that nobody should change without having seen the page. Level 3 shows both at work.

The page has about 350 words. Whoever finds the strange line in `shop/my_orders.py` learns in two or three minutes what eight people discussed for a week.

Two notes on the form. The title is the decision itself and not its subject. Nygard asks for a short noun phrase, such as "LDAP for Multitenant Integration", which names the choice too. [[1]](#r1) "The list my orders reads a copy" tells more in a list of 36 files than "Database load". And the sentences are whole sentences. "Perf issues, see ticket" was clear to its author, on that day.

<a id="wr-06"></a>
## `WR-06` Context & Forces
<!-- Writing |  | How the context lets a stranger check the decision years later -->
The context is the rock and the water level. It holds the facts that pushed the decision one way or the other, and it names no winner. A good test: somebody who reads only the context should find at least two answers possible.

Numbers make it checkable. "The database is overloaded" can't be checked three years later. This can:

![Four columns. Without the copy the database needs 3.44 cores on an ordinary evening and 8.64 on Black Friday, above the line of 8. With the copy it needs 1.84 and 4.64](./figures/cores.svg)
*Figure 7: Remove the copy on any ordinary evening, and nothing happens. The line is crossed on one evening of the year. Computed by load.py from the set values.*

The sum for Black Friday by hand. In each second 116 orders arrive, and each needs 0.040 seconds of work: 116 × 0.040 = 4.64 seconds of work. One core does one second of work per second, so 4.64 cores are busy. The lists need 500 × 0.008 = 4.00 more. Together that's 8.64, and the machine has 8. It gets 8 / 8.64 = 92.6 % of the work done. More than 7 % is left over in each second, and the line of waiting customers grows for as long as the peak lasts. Pim, who wants to pay on that evening, waits behind people who only look at their lists.

```text
$ python3 load.py
evening        cores   list reads the database   list reads the copy
ordinary peak      8          3.44 =  43.0%           1.84 = 23.0%
Black Friday       8          8.64 = 108.0%           4.64 = 58.0%
ordinary peak     16          3.44 =  21.5%           1.84 = 11.5%
Black Friday      16          8.64 =  54.0%           4.64 = 29.0%
ordinary peak     32          3.44 =  10.8%           1.84 =  5.8%
Black Friday      32          8.64 =  27.0%           4.64 = 14.5%

the search index gets 616 of 1,500 more requests a second that it can take: 41%
Black Friday, 8 cores, no copy: 8.64 asked, 8 there, so 7.4% of the work can't be done
```

The work goes somewhere else, so that place needs its own sum. The search index gets 500 lists and 116 copies a second, 616 of the 1,500 that it has room for, or 41 %.

The rows with 16 and 32 cores are the useful part for later. They say at which size the reason goes away: with 16 cores the database could do both, at 54 %. That's where the condition on the page comes from.

<a id="wr-07"></a>
## `WR-07` Alternatives, Downsides & Dissent
<!-- Writing |  | Why the ways not taken are the part that readers need most -->
A newcomer who sees the copy has a better idea within a minute: "Why not a cache? Why not a second server?" These ideas aren't stupid. The team had them too. If the page doesn't list them, each newcomer brings them up again, and the talk starts from zero.

**An alternative needs its reason.** "We looked at a cache" is worth little. A reason lets the reader check whether it still holds:

| Not taken | Reason on the page | How a reader checks it today |
|---|---|---|
| 16 cores | twice the price all year, for one day | ask for the price again |
| Second server | nobody has run one, seven weeks are left | ages fastest: somebody may have learned it by now |
| Cache | most customers look at their list once | count how often a list is opened twice |

**A record without a downside is an advertisement.** Three signs that a page has been written to win and not to inform:

- All bad points belong to the other options.
- The consequences say "none", or repeat the decision in other words.
- One option is so silly that nobody would have taken it.

ADR-0007 names three costs under "Bad", and the last line came from a question that Rosa asked in the review: what does a customer see who has just paid? The answer, a list that is up to 30 s behind, belongs on the page. Otherwise the support team finds it out by telephone.

**Dissent gets one sentence with a name.** Rosa wanted the second server. She was outvoted, and she works with the result all the same. Her sentence is on the page because she may be right later, and because a decision that looks unanimous and wasn't misleads the next reader. The name must be welcome to its owner: ask before you write it.

<a id="li-08"></a>
## `LI-08` Status & Supersession
<!-- Lifecycle | From proposed to replaced | Why an old record is replaced and never rewritten -->
A record has a state, as the pages of the club's book do: valid, or "now: page 31".

```mermaid
stateDiagram-v2
    [*] --> Proposed
    Proposed --> Accepted: team agrees
    Proposed --> Rejected: team says no
    Accepted --> Superseded: a new record replaces it
    Accepted --> Deprecated: the thing itself is gone
```
*Figure 8: Up to the decision the text may change. After it only the status does.*

- **Proposed**: under discussion. Everything on the page may change.
- **Accepted**: in force. The text now stays as it is.
- **Rejected**: also kept. It says no for a reason, and saves the next person the same proposal.
- **Superseded**: replaced by a newer record, whose number stands there.
- **Deprecated**: no longer in force, and nothing took its place. The program that it spoke about is gone. (Nygard uses this word and "superseded" alike, for a page that has a replacement. [[1]](#r1) This page keeps them apart.)

Nygard wants the old record kept and marked, and its number never used again. [[1]](#r1) A guide by Amazon for its customers calls an accepted record immutable, which means that it isn't changed any more: who has a new insight writes a new one. [[2]](#r2)

Why so strict? Suppose Signe changes page 7 to "the list reads the database". The page is now right, and the story is gone. The nightly job that compares two stores is still in the program, and no page explains it. A reader of an old commit that says "ADR-0007" lands on a page that says the opposite. The replacement costs one more file and avoids both.

**What may still change on an accepted page**: the status, the line "Look again", a broken link, a typing error. Teams that write "Update, June 2024: ..." below the old text also keep the story, as long as the date stands there. That's fine for a small addition. If the decision itself turns around, it needs a new page.

<a id="li-09"></a>
## `LI-09` Look-Again Conditions
<!-- Lifecycle |  | How a decision says itself when it's out of date -->
"Look again if the rock is gone" is the line that let Signe take the rope away with a good conscience. Without it an old record becomes a rope of its own: "We can't do that, ADR-0007 says so."

A good condition can be read off a value, and it's written on the day of the decision, when everybody still knows the sum:

| Weak | Strong |
|---|---|
| "when the load changes" | `db_cores >= 16`: the database can do both at 54 % |
| "in the future" | 2025-10-01, three years after the decision and before the next Black Friday |
| "if it becomes a problem" | at 150 orders/s: the copy keeps the database free until 8 / 0.040 = 200 orders/s |

The third row is missing on Maré's page, and it shouldn't be. A condition can fall in two directions: the reason goes away, or the cure is no longer enough.

A date alone is weak too. It finds nothing in the years in which nothing has changed, and people learn to push it forward without reading. It works as a net below the condition: at least once in three years somebody does the sum again.

And a condition that nobody reads is a wish. So it stands in a form that a program can read, and the build server looks each night. `BY-23` builds that in 20 lines.

<a id="te-10"></a>
## `TE-10` ADR, RFC & Design Doc
<!-- In a Team | Which text for what | Which document argues, which one decides, which one explains -->
Teams mix up four kinds of text, and then write the same thing three times. They differ in the question that they answer:

| Text | Its question | Length | After the decision |
|---|---|---|---|
| **RFC** ("request for comments") | What should we do? Please argue | 3 to 20 pages, typ | closed. The discussion is its value |
| **Design doc** | How will it work in detail? | 5 to 20 pages, typ | ages with the program |
| **ADR** | What did we decide, and why? | 1 to 2 pages | stays as it is |
| **Diagram** | What does the system look like today? | one picture | changed with the system |

A large question goes through all of them: an RFC collects the arguments, an ADR of one page holds the result and links to it, and the design doc explains the building. A small question needs only the ADR, and its pull request is the discussion. The Cosmos SDK, a public toolbox for blockchains whose records `MO-17` counts, writes this order into its rules: an ADR documents a decision that is already made. [[3]](#r3)

The neighbors: how large proposals work in public is in [Enhancement Proposals (PEPs, RFCs, JEPs)](../../../languages-compilers/language-evolution/enhancement-proposals/README.md), the drawings are in the [C4 Model](../c4-model/README.md), and rules that a program can test, such as "the web pages never talk to the database directly", are in [Architecture Fitness Functions](../../../engineering-craft/static-checks/architecture-fitness-functions/README.md). A remark that concerns only one line belongs next to that line: [Comments That Explain Why](../../../engineering-craft/documentation/comments-that-explain-why/README.md).

<a id="te-11"></a>
## `TE-11` Price of a Record
<!-- In a Team |  | How often a page has to help until it has paid for itself -->
A page in the club's book costs an evening. A record costs work as well, and whoever says otherwise has never written a good one.

```text
$ python3 cost.py
one record                2.1 hours of work
the same talk again       8.0 hours, three times 24
pays off if it saves a talk in 26% of the cases, about 1 of 4
36 records                 75 hours in five years, 15 a year
reading all 36 again        6 hours for a new colleague
```

By hand: 45 minutes of writing and 8 × 10 minutes of reading are 125 minutes. If the same eight people meet for an hour because nobody remembers the reasons, that's 480 minutes. 125 / 480 = 26 %, so about one record in four has to save one such meeting.

That's a fair bet for a decision like ADR-0007, and a bad one for the color of the buttons. The sum also says what goes wrong in the other direction. A team that writes a page for everything pays 125 minutes each time, and a newcomer meets 200 pages and reads none. **When a record loses**: the decision can be undone in an hour, only one person is concerned, or the program will be thrown away next month.

What the sum leaves out is the rock. A meeting too many costs a day. A removed copy costs Black Friday.

So the records exist, they have a state, and they know when they're out of date. But will the person with the scissors ever read them? Level 3 follows one record through its whole life, down to the line of the program, and counts how three public projects do it.

# Level 3: Under the hood
The scissors come out on 11 March 2025. This level follows page 7 in its real files.

The outputs come from Git 2.50.1 on a Mac, in repositories that the programs make for a moment and throw away. The dates and people of Maré are **set**. The three public repositories in `MO-13`, `MO-14`, `MO-17` and `RC-20` are real, each at a fixed commit.

<a id="mo-12"></a>
## `MO-12` Life of a Record
<!-- In Motion | From proposal to replacement | What happens to one page and one line of code in three and a half years -->
It's the story of the lake once more: a rope with a reason, somebody who leaves, somebody with scissors, a rock that disappears. This time the rope is a line in `shop/my_orders.py`, and the book is there from the start.

![Slow motion in eleven steps from October 2022 to March 2026. The record is proposed, changed and accepted, the program follows, Albin leaves, a check stops Signe, the database grows, and record 31 replaces record 7](./figures/life.svg)
*Figure 9: The page is written in one week and works for more than three years. It's needed most after its author has left.*

| Date | At the lake | What happens at Maré | What the page does |
|---|---|---|---|
| 3 Oct 2022 | somebody finds the rock | Albin proposes: the list reads a copy | status "Proposed" |
| 5 Oct 2022 | | Rosa asks what a customer sees who has just paid | one more line under "Bad" |
| 7 Oct 2022 | the rope is hung up | eight people decide, one is against | status "Accepted", the text is fixed |
| 20 Oct 2022 | | the program changes, with the comment `# ADR-0007` | is named by the program |
| 25 Nov 2022 | a dry August | Black Friday: 4.64 of 8 cores are busy, without the copy 8.64 would be needed | |
| April 2024 | Albin moves to the coast | Albin leaves | knows what he knew |
| 11 Mar 2025 | the scissors | Signe wants to remove the copy, a check stops her, she reads | explains |
| 1 Oct 2025 | | the day to look again: still 8 cores, the sum hasn't changed | gets a new day, a year later |
| 2 Feb 2026 | the rock is blown up | the database moves to 32 cores | its condition has fallen, the nightly check reports it |
| 20 Feb 2026 | page 31 | ADR-0031: the list reads the database again, at 27 % on Black Friday | status "Superseded by 31" |
| 2 Mar 2026 | the rope goes | the program changes, with `# ADR-0031` | stays |

Git keeps the steps that changed a file. This is the history of the page and of the program file in a repository that `life.py` builds with these dates, oldest first:

```text
$ python3 life.py log
7eeaac0  2022-10-03  Albin  ADR-0007 proposed
999dde9  2022-10-05  Albin  ADR-0007: what a customer sees (Rosa asked)
7af0e30  2022-10-07  Albin  ADR-0007 accepted
3e293d6  2022-10-20  Albin  Read my orders from the copy (ADR-0007)
4fca866  2025-10-01  Signe  ADR-0007: sums done again, still 8 cores
66ab737  2026-02-20  Signe  ADR-0031 accepted, replaces ADR-0007
66cbac4  2026-03-02  Signe  Read my orders from the database (ADR-0031)
```

The first word of each row is the short name of the commit. On 11 March nothing was committed, because the check said no. And the move to 32 cores changed another file, `facts.json`, which holds the values that the conditions ask for. On that day the nightly check found the page:

```text
$ python3 life.py due
2026-02-01: nothing
2026-02-02: 0007: db_cores is 32, and the page holds below 16
```

Eighteen days later page 31 came. It answers the same five questions, and it has its own day and value at which to look again:

```text
$ python3 life.py 31
# 31. The list my orders reads the database again

Date: 2026-02-20

## Status

Accepted

Look again: 2029-02-20, or orders_per_s >= 232
Guards: shop/my_orders.py

Supersedes ADR-0007

## Context

Since 2 February 2026 the orders database has 32 cores. On Black Friday it needs 8.64 of them with the
list, 27 %. The reason for ADR-0007 is gone. Its costs aren't: the nightly job, and a list that is 30 s behind.

## Decision

`shop/my_orders.py` reads the list from the orders database. The copy and its nightly job are removed.

## Consequences

- Good: one place for each order, and a new order is in the list at once.
- Bad: list and payment share a database again. If both double, Black Friday needs 17.28 of 32 cores, 54 %.
```

What changed on page 7 is this, and nothing else. A minus is an old line, a plus a new one:

```text
$ python3 life.py diff
Signe, 2026-02-20: ADR-0031 accepted, replaces ADR-0007

diff --git a/doc/adr/0007-the-list-my-orders-reads-a-copy.md b/doc/adr/0007-the-list-my-orders-reads-a-copy.md
index 8946d66..4d7c7b7 100644
--- a/doc/adr/0007-the-list-my-orders-reads-a-copy.md
+++ b/doc/adr/0007-the-list-my-orders-reads-a-copy.md
@@ -6,6 +6,3 @@ Date: 2022-10-07

-Accepted
-
-Look again: 2026-10-01, or db_cores >= 16
-Guards: shop/my_orders.py
+Superseded by ADR-0031
```

The two lines for programs are gone, since a page that's no longer in force shouldn't stop anybody. The new page guards the file now.

The context with its sum for 8 cores is untouched, although the database has 32 by now. It was right on 7 October 2022, and that's what the date on the page is for.

<a id="mo-13"></a>
## `MO-13` Real Record & Its Git History
<!-- In Motion |  | What a record of a government website shows about haste and links -->
Page 7 is a model page. Real ones are written between two meetings. This is a whole record from the public repository with which the British government set up the servers of its website GOV.UK on Amazon's cloud, computers that one rents over the internet: [[4]](#r4)

```text
# 4. DNS definitions for hosts and services

Date: 2017-07-14

## Status

Superseded by [DNS Infrastructure]

## Context

For our current monitoring to work we need Icinga to be able to communicate with hosts and services.

## Decision

Each stack will have an internal, private, zone for internal services such as the puppetmaster. These
will be in the following format:

    $servicename.$stackname.internal

    puppet.perftesting.internal
    monitoring.mystack.internal

## Consequences

TBC
```

Part by part:

- **`# 4.`** is the number, the same as in the file name.
- **`Superseded by [DNS Infrastructure]`** is the arrow to the new page. In the file the address of the link follows in round brackets, `0015-dns-infrastructure.md`. It's left out here.
- **Context** names one need: Icinga, a program that watches servers, has to reach them. No second option is named, so a reader can't see what else was possible.
- **Decision** gives the form of the names, with two examples. That's the strongest part: it can be checked against the running system.
- **Consequences: `TBC`**, "to be confirmed". Nobody came back.

Git tells the rest. The page was added on 4 July 2017 with the status "Pending" and one sentence as its decision. On 10 July the form of the names came in. On 14 July at 14:19, British summer time, somebody wrote a new record, number 15, and 25 minutes later a commit let page 4 point to it. [[4]](#r4)[[5]](#r5) So it lived for ten days, and it was never "Accepted".

Now open page 15. It describes the new system in detail, and it doesn't mention page 4 at all. [[6]](#r6) The way leads from old to new and not back. Somebody who starts at the new page doesn't learn that there was an old one. The check in `BY-22` finds exactly this.

Paper books had the same rule long before Git: add, and don't erase.

![Two pages of a handwritten ship's logbook of March 1786. The days stand at the left edge, the notes follow each other, and coastlines are drawn between them](./figures/logbook.jpg)
*Figure 10: Logbook of the Dutch frigate Medea, March 1786. Each day has its entry below the one before, with drawings of the coast. Photo: A.A. Buyskes, [Public domain](https://creativecommons.org/publicdomain/mark/1.0/), [source](https://commons.wikimedia.org/wiki/File:Page_from_the_logbook_of_the_Dutch_warship_Medea_in_1786.jpg). Scaled down.*

<a id="mo-14"></a>
## `MO-14` Two Records, One Number
<!-- In Motion |  | Why Git merges two pages with the same number without a word -->
At the club one person has the pen. In a company two people write at the same time, and the next free number is the same for both.

A **branch** is a private line of commits, on which somebody works until the change is ready. A **merge** brings it back into the common line, which is called `main`. Git reports a conflict if both sides changed the same place in the same file. Two new pages have two different file names, so for Git there's nothing to see:

```text
$ python3 race.py
signe  writes 0008-mails-wait-in-a-queue.md: check is green
rosa   writes 0008-refunds-need-two-people.md: check is green
main after merging signe: no conflict, check is green
main after merging rosa: no conflict, 0008 exists 2 times: the later one needs a new number
doc/adr/0008-mails-wait-in-a-queue.md
doc/adr/0008-refunds-need-two-people.md
```

Both checks were green, and both people did everything right. The mistake exists only after the second merge.

It happened at GOV.UK on the same day on which page 4 was replaced. [[5]](#r5)[[7]](#r7)[[8]](#r8)

```mermaid
sequenceDiagram
    participant D as Branch<br/>"DNS"
    participant M as main
    participant T as Branch<br/>"data structure"
    Note over D: 14 July, 14:19<br/>writes 0015
    Note over T: 14 July, 15:32<br/>writes 0015
    D->>M: 16:33, merged
    T->>M: 17:18, merged
    Note over M: two pages 0015<br/>no conflict
    M->>M: 20 July, 11:05<br/>one becomes 0017
```
*Figure 11: For almost six days "ADR 15" meant two things. Whoever wrote that number into a comment in this time wrote half a link. Times from the Git history, in British summer time, one hour ahead of UTC: for "writes" the time of the commit, for the arrows the time of the merge.*

On the same 20 July the team wrote a small script that looks for two pages with one number, and gave its build server a step "ADR check". [[8]](#r8) That's the first of four cures. Each one has its price:

| Cure | How | Its price |
|---|---|---|
| Check `main` too | the build server runs the check after each merge | finds the mistake, doesn't prevent it. `main` fails its check until somebody renames a page |
| Merge one after the other | a branch must be up to date before it goes in, or a [merge queue](../../../devops-platform/continuous-integration/merge-queues/README.md) tests it on top of the others | prevents it. Each branch waits its turn |
| Number at the end | the page is called `new-...` until the merge gives it a number | needs a program that does it, and nobody can quote the number during the discussion |
| No counted number | the day and a short name, `2026-03-04-mails-wait` | two pages can share a day but hardly a name. In talk "ADR 7" is easier |

For a handful of people the first cure is enough. The page that came later gets the new number, since fewer places point to it.

<a id="mo-15"></a>
## `MO-15` From Code to Record
<!-- In Motion |  | How the person with the scissors finds a page they've never heard of -->
Signe doesn't know that there's a page 7. She sees a line of code. So the way has to start there.

**The comment.** `git blame` prints for each line which commit touched it last. Here's her file on 11 March 2025:

```text
$ python3 life.py line
3e293d60 (Albin 2022-10-20 1) def my_orders(customer):
3e293d60 (Albin 2022-10-20 2)     return search.orders_of(customer)      # ADR-0007
```

The number of the page stands in the line itself, and the date and Albin's name in front of it. If the comment is missing, the message of commit `3e293d6` still names the page. If the line has moved since, `git log -S "search.orders_of"` finds the commits that brought these words in or took them out. [[9]](#r9)

**The guard.** Not everybody reads comments. The line `Guards: shop/my_orders.py` on the page turns the direction around: the page knows its files. The build server compares the changed files of each pull request with these lines:

```text
$ python3 life.py guard
STOP shop/my_orders.py: read ADR-0007, "The list my orders reads a copy", and name it in your message
```

It doesn't forbid anything. A message that names the record passes. The guard only makes sure that nobody cuts this rope without having seen the title of the page.

What the guard can't see:

- **A renamed file.** After the renaming the pattern still says `shop/my_orders.py`, and it matches nothing. The renaming itself is seen only if Git lists the old name too, with `--no-renames`. That's the moment to change the line `Guards`.
- **The other end.** Whoever switches off the job that fills the copy, in another repository, passes.
- **Whether anybody read it.** Typing "ADR-0007" is quick. The reviewer of the pull request has to ask.
- **Its own noise.** If it speaks at each second change, people add the number without looking. Guard the few files that hold the odd thing, and not the whole folder.

**When there's no page.** Then you're Signe in April, and you write page 7 yourself, afterwards. `git blame` gives the commit and its day, the pull request often has the discussion, and the author can be asked for as long as somebody has the telephone number. Write what you know as fact, and mark the rest as a guess: "Reconstructed on 12 March 2025 from commit 3e293d6 and a call with Albin. We don't know whether a second server was considered." The British Ministry of Justice has such a page too: one record of its Cloud Platform carries the status "Accepted (documenting an existing thing)". [[10]](#r10)

Begin with the ten oddest places, and not with a plan to document everything.

<a id="mo-16"></a>
## `MO-16` Years until Nobody Knows
<!-- In Motion |  | How soon a reason is gone, if a fifth of the people leaves each year -->
"Somebody will remember." That can be computed. If 20 % leave each year, one person is still there after five years with a chance of 0.8⁵ = 0.328, and gone with 0.672. Two people are both gone with 0.672 × 0.672 = 45 %.

![Three rising curves over ten years. For one person who knew, the chance that nobody is left is 67 percent after five years, for two people 45 percent, for eight people 4 percent](./figures/left.svg)
*Figure 12: Eight people carry a reason for years, two often don't. Computed by people.py with 20 % leaving each year.*

```text
$ python3 people.py
years  left of 8  nobody left of:  1       2       8
    0        8.0                  0.0%    0.0%    0.0%
    1        6.4                 20.0%    4.0%    0.0%
    2        5.1                 36.0%   13.0%    0.0%
    3        4.1                 48.8%   23.8%    0.3%
    4        3.3                 59.0%   34.9%    1.5%
    5        2.6                 67.2%   45.2%    4.2%

A median stay of 4.1 years would mean that 16% leave each year
With 20% a year the median stay is 3.1 years
```

After five years 2.6 of the eight deciders are left on average, and the chance that all of them have gone is only 4 %. So a decision that eight people really made together survives in heads for quite a while. The dangerous one is the decision that Albin made alone on a Thursday afternoon. It needs the page most, and it gets one least often, because there was no meeting to write down.

Three things make the real world worse than the curve, which lets each person leave independently of the others. People leave together, when a team is dissolved. They change the team without leaving the company. And they forget: some who are still there after five years remember only *that* there was a reason.

Is 20 % much? The median employee in the United States had been with the same employer for 4.1 years in January 2026. [[11]](#r11) If the same share left each year, that would be about 16 %.

<a id="mo-17"></a>
## `MO-17` Records of Three Repositories
<!-- In Motion |  | What 147 real records say about writing, replacing and forgetting -->
How do real books look after some years? `history.py` read the records of three public repositories and the day on which each one appeared, and `count.py` counts them: GOV.UK on Amazon's cloud, the Cosmos SDK (a toolbox for blockchains) and the Cloud Platform of the British Ministry of Justice. [[4]](#r4)[[12]](#r12)[[10]](#r10) They were counted as they stood at one fixed commit each: GOV.UK's at that of 24 October 2024, the other two at those of 18 December 2026.

```text
$ python3 count.py
repository       records  replaced  in force      open   dropped  open > 1 year  1st year
govuk-aws             38         1        30         7         0              7        32
cosmos-sdk            60         2        22        33         3             33         8
cloud-platform        49         1        34        12         2             12         8
together             147         4        86        52         5             52        48

replaced: 2.7% of all, open for more than a year: 35%
open by their status, although it also says "implemented": 3

new records / commits of all kinds, per year
govuk-aws       17: 30/1035  18: 4/627  19: 3/982  20: 0/409  21: 0/307  22: 1/398  23: 0/364  24: 0/71
cosmos-sdk      18: 1/3795  19: 9/1031  20: 19/1786  21: 12/1144  22: 12/1557  23: 6/2221  24: 0/1983  25: 1/935  26: 0/599
cloud-platform  18: 8/79  19: 7/238  20: 5/638  21: 11/590  22: 6/520  23: 0/393  24: 1/409  25: 1/279  26: 10/345
```

![Three stair curves of the number of records over the years since the first one. GOV.UK reaches 30 within three months and 38 after some years. The others grow over years, and Cloud Platform stands still for a long time and then rises again](./figures/records.svg)
*Figure 13: A folder of records doesn't grow evenly with the program. It grows in bursts. Counted by count.py from the Git histories.*

Four things can be read from it:

- **Writing comes in bursts.** GOV.UK wrote 32 of its 38 records in the first twelve months. In 2019 there were 982 commits and 3 new records, and in the two years after it 716 commits and none. Cloud Platform had no new record in 2023, and ten in 2026. A new project has many large decisions, so a steep start is normal. A flat line can mean that nothing large was decided, or that nobody wrote it down. The count can't tell which.
- **Few are replaced**: 4 of 147, or 2.7 %. Either decisions live long, or the old pages aren't marked. Two of the four are the ones in `RC-20`, and there the mark is wrong.
- **Many never leave the first state.** 52 of 147 records, 35 %, were still proposed, pending or a draft, or had no status at all (4 of them), more than a year after they appeared. Is the decision in force? The page doesn't say. In the Cosmos SDK that's partly on purpose: its rules let a proposed record be merged. [[3]](#r3) But three of its open records also say "implemented".
- **Many books stay thin.** A study of 2023 of the records on GitHub found that about half of all repositories that have any contain just one to five. The authors take it as a sign that the idea was tried and not yet adopted for good. [[13]](#r13)

These three repositories were chosen because they have many records. They show what can happen, and not how often it does.

What follows for your own book: the status is worth a check of its own. A record that has been "Proposed" for more than a month is a question that nobody answered.

<a id="rc-18"></a>
## `RC-18` Debian and the Line without a Reason
<!-- Real Cases | Three ropes | How removing one line made the keys of two years guessable -->
**What people saw.** On 13 May 2008 Debian, a widely used version of Linux, announced that the random numbers of its OpenSSL package could be predicted. OpenSSL is a library with which programs make secret keys. Debian asked its users to replace all keys made with it on Debian systems since version 0.9.8c-1, uploaded on 17 September 2006. [[14]](#r14) That's 604 days of keys. For a given kind and size, the program for login keys could produce only 32,767 different ones. [[15]](#r15) Whoever wants to break in can try them all.

**What happened inside.** A program that needs a random number stirs many unpredictable bytes into a **pool** and draws from it. In OpenSSL the function `RAND_add` does the stirring, in one line. The same line also stood in `RAND_bytes`, which draws from the pool. Valgrind, a tool that finds mistakes with memory, complained about both, because now and then a piece of memory was stirred in whose content nobody had set. [[15]](#r15)[[16]](#r16)

```c
/* line 247, in RAND_add */
MD_Update(&m,buf,j);

/* line 467, in RAND_bytes */
#ifndef PURIFY
MD_Update(&m,buf,j); /* purify complains */
#endif
```

The second one has a sign on it: it's left out when one hunts for mistakes with Purify, another such tool. The first one, through which the random bytes go, has none.

![The bytes from the random sources enter the pool through one line in RAND_add. That line was removed. What remained was the number of the process, between 1 and 32,767](./figures/pool.svg)
*Figure 14: Two lines that look the same. One may go, and the other is the way in for the random bytes.*

**The decision.** On 1 May 2006 a Debian maintainer asked on the mailing list of the OpenSSL developers. The mail named both lines and proposed to take them out, adding: "But I have no idea what effect this really has on the RNG", the random number generator. [[16]](#r16) An answer from an OpenSSL developer came after three hours and twenty minutes: "If it helps with debugging, I'm in favor of removing them." [[17]](#r17) A second answer on the list also spoke for removing the line. [[15]](#r15) It went out of Debian's package. From then on only the number of the running process, 1 to 32,767, made a difference between two keys of the same kind and size. [[15]](#r15)

**What was changed.** Debian repaired the package and asked everybody to replace the keys. [[14]](#r14) Russ Cox, who took the case apart a week later, calls it "a failure of process, not of intelligence". His lessons: code that is easy to understand, and a real review that shows the file before and after, instead of a mail. [[15]](#r15)

**The rule**: an odd line that carries weight says so in its own place. A page in a folder wouldn't have been enough, if nothing at the line pointed to it. Six words above line 247 might have started another talk: "all random bytes enter here, keep".

**At the lake**: Signe describes two ropes in a letter and asks whether they can go. Two people write back yes. The letter didn't say what each rope closes.

<a id="rc-19"></a>
## `RC-19` Ariane 5 and the Reason That Stayed Behind
<!-- Real Cases |  | How a rule of an old rocket brought down a new one -->
**What people saw.** On 4 June 1996 the first Ariane 5 broke up and exploded, about half a minute after it had left the ground. A number in its navigation computers had become too large for its place in memory. What happened second by second is told in [Functional Requirements](../../requirements/functional-requirements/README.md). Here only the decision counts. [[18]](#r18)

**The decision that nobody looked at again.** The number came from the alignment, with which the computers find their bearings on the ground. It ran on for about 40 seconds of flight, and that was a rule from Ariane 4: if a countdown stopped in its last seconds, the start could be tried again soon, instead of after 45 minutes or more. It was used once, in 1989. Ariane 5 gets ready in another order and doesn't need it. The report says that it was kept "for commonality reasons", and presumes that nobody wanted to change what worked well on Ariane 4. [[18]](#r18)

![Two bars over the seconds from the command that lights the main engine. On Ariane 4 the countdown may stop between second -9 and -5, and the alignment runs on until 41. On Ariane 5 it runs from -3 to 47, serves no purpose after lift-off at about 7, and fails at 36.7](./figures/ariane.svg)
*Figure 15: The reason stayed with the old rocket, and the rule flew with the new one. The clock is that of the report: zero is the command that lights the main engine, and Ariane 5 lifts off about 7 seconds later. Values from the report of the inquiry board.*

**The reason that was hard to find.** The partners had agreed to leave this number without a protection. The board found no reference to the reason in the source code, and calls the assumption "essentially obscured, though not deliberately, from any external review". [[18]](#r18)

**The rule**: a record names the world in which it's true, and moving the code into another world is a fallen condition. "Holds for the path of Ariane 4. Look again if the rocket changes." Whoever copies a program copies its decisions, and has to read them again.

**At the lake**: the club builds a jetty at another lake and hangs a rope across it, because the old one had one. Nobody asks where the rocks are here.

<a id="rc-20"></a>
## `RC-20` Cosmos SDK and the Page That Points Nowhere
<!-- Real Cases |  | How two ideas are marked as replaced by one that was given up -->
**What a reader sees.** Two records of the Cosmos SDK, number 10 of 2019 and number 22 of 2020, say in their status: "SUPERSEDED by ADR-045". Both were marked on 14 September 2021. [[19]](#r19)[[20]](#r20) So the reader goes to number 45.

**What happened inside.** Number 45 wanted to build one part of the system in a new way. In December 2021 it was still being refined. For 17 May 2022 its list of changes says: "ADR is abandoned, as middlewares are deemed too hard to reason about." [[21]](#r21) Three days later the first part of the change that took the program back, "Revert middlewares to antehandlers", was merged. [[22]](#r22) Antehandlers are the subject of number 10.

```mermaid
flowchart LR
    A["ADR-010, 2019<br/>superseded by 045"] --> C["ADR-045, 2021<br/>ABANDONED in 2022"]
    B["ADR-022, 2020<br/>superseded by 045"] --> C
    C --> D["no page"]
```
*Figure 16: Two arrows lead to a page that leads nowhere.*

**The cause.** The marks were set when the new idea was new, and weren't taken back when it was given up. Each link works. Only the end of the chain is wrong.

**What was changed.** On these two pages nothing: on 18 December 2026, four and a half years later, both still say that they've been replaced. The harm is small, since a reader who opens number 45 sees "ABANDONED" in its status. But a program that lists only the records in force leaves number 10 out.

**The rule**: a record is replaced when its successor is accepted, and not when it's proposed. The tool in `BY-21` insists on that. And whoever gives up a record looks at the pages that point to it. Exercise 3 adds a check for it.

**At the lake**: page 7 says "now: page 31", and page 31 says "we didn't do this after all".

# Build your own
A book for your own repository: numbered pages, links in both directions, and three checks. You need Python 3.9 or later. Make an empty folder and open a terminal in it. Save each step there under the name that stands in its command, `step1.py` and so on, because each one imports the ones before. Git is needed only at the end, for your own repository.

<a id="by-21"></a>
## `BY-21` New Page & Replacement
<!-- Build Your Own | A book in five steps | How a page gets its number, and how two pages point to each other -->
**Step 1.** A page is a text with fixed headings. The next number is the largest one in the folder, plus one.

```python
"""Step 1: write a page, and give it the next free number."""
import re, tempfile
from pathlib import Path

PAGE = """# {number}. {title}

Date: {day}

## Status

{status}

## Context

{context}

## Decision

{decision}

## Consequences

{consequences}
"""
EMPTY = dict(context="What is true today, with numbers?", decision="We will ...", consequences="What gets worse?")
TITLES = ["Keep decisions next to the code", "PostgreSQL holds the orders", "One interface for all payment providers",
          "Order numbers carry no date", "Prices are copied into the order", "Orders are never deleted",
          "The list my orders reads a copy"]

def pages(folder):
    return sorted(Path(folder).glob("[0-9]*.md"))

def number_of(page):
    return int(page.name.split("-")[0])

def new(folder, title, day, status="Accepted", **parts):
    number = max([number_of(p) for p in pages(folder)], default=0) + 1
    name = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
    page = Path(folder) / f"{number:04}-{name}.md"
    page.write_text(PAGE.format(number=number, title=title, day=day, status=status, **{**EMPTY, **parts}))
    return page

if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        for title in TITLES:
            page = new(folder, title, "2022-10-07")
        print(*[p.name for p in pages(folder)], sep="\n")
        print("\n" + page.read_text()[:75] + "...")
```

```text
$ python3 step1.py
0001-keep-decisions-next-to-the-code.md
0002-postgresql-holds-the-orders.md
0003-one-interface-for-all-payment-providers.md
0004-order-numbers-carry-no-date.md
0005-prices-are-copied-into-the-order.md
0006-orders-are-never-deleted.md
0007-the-list-my-orders-reads-a-copy.md

# 7. The list my orders reads a copy

Date: 2022-10-07

## Status

Accepted...
```

**Step 2.** The new page replaces an old one. Each one gets a line that points to the other. The function `shop` makes the book of Maré: seven pages with names, 23 from a loop, and page 31.

```python
"""Step 2: a new page replaces an old one, and both say so."""
import re, tempfile
from step1 import TITLES, new, number_of, pages

def find(folder, number):
    for page in pages(folder):
        if number_of(page) == number:
            return page
    raise SystemExit(f"there is no ADR-{number:04}")

def status_of(page):
    found = re.search(r"^## Status\n+(?!#)(.*?)\n+(?=## |\Z)", page.read_text(), re.S | re.M)
    return found[1] if found else ""                          # some pages have no such part

def set_status(page, status):
    text = page.read_text()
    page.write_text(text.replace(f"## Status\n\n{status_of(page)}\n", f"## Status\n\n{status}\n", 1))

def supersede(folder, old, by):
    old_page, new_page = find(folder, old), find(folder, by)                 # both must be there before one is changed
    if old == by:
        raise SystemExit(f"ADR-{old:04} can't replace itself")
    for number, page in ((old, old_page), (by, new_page)):
        if not status_of(page).startswith("Accepted"):
            state = status_of(page).split("\n")[0] or "without a status"
            raise SystemExit(f"ADR-{number:04} is \"{state}\": only accepted pages replace each other")
    set_status(new_page, status_of(new_page) + f"\n\nSupersedes ADR-{old:04}")
    before = re.findall(r"^Supersedes .*", status_of(old_page), re.M)        # what it replaced itself stays readable
    set_status(old_page, "\n\n".join([f"Superseded by ADR-{by:04}", *before]))   # its rules go, its reasons stay

def shop(folder):
    """Seven pages with names, 23 more from a loop, and page 31, which replaces page 7."""
    for title in TITLES + [f"Decision {n}" for n in range(8, 31)]:
        new(folder, title, "2022-10-07")
    new(folder, "The list my orders reads the database again", "2026-02-20")
    supersede(folder, 7, by=31)

if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        shop(folder)
        for number in (7, 31):
            print(f"{number:04} says: {status_of(find(folder, number))}\n")
        for old, by in ((31, 31), (7, 30), (99, 31)):
            try:
                supersede(folder, old, by)
            except SystemExit as refusal:
                print(f"supersede {old} {by}: {refusal}")
```

```text
$ python3 step2.py
0007 says: Superseded by ADR-0031

0031 says: Accepted

Supersedes ADR-0007

supersede 31 31: ADR-0031 can't replace itself
supersede 7 30: ADR-0007 is "Superseded by ADR-0031": only accepted pages replace each other
supersede 99 31: there is no ADR-0099
```

`supersede` wants two different pages that are there and accepted, and it looks before it writes. A new page that's still under discussion can't replace page 7, which would lose its force and its guard. And a page that has been replaced can't be replaced again: whoever tries it wants to replace its successor. So the tool never makes a circle.

The line `before` is there for a reason. The first version of this program wrote the new status over the whole old one. When page 31 was replaced itself, its line "Supersedes 7" was gone, and the check of the next step complained.

<a id="by-22"></a>
## `BY-22` Check of the Links, and How to Break It
<!-- Build Your Own |  | What a program can find in a folder of pages without understanding one -->
**Step 3.** The check needs no understanding. It counts the numbers, looks for a status, follows each link, and asks whether the other side points back.

```python
"""Step 3: a check that finds broken links, links without a way back, missing and double numbers."""
import re, sys, tempfile
from collections import Counter
from step1 import new, number_of, pages
from step2 import find, set_status, shop, status_of

BACK = {"Superseded by": "Supersedes", "Supersedes": "Superseded by"}

def links(page):
    """All links in the status, "ADR-0031" or a Markdown link to the file: [("Superseded by", 31)]"""
    found = re.findall(r"(Superseded by|Supersedes) (?:ADR-|\[[^\]]*\]\()(\d+)", status_of(page))
    return [(word, int(number)) for word, number in found]

def check(folder):
    problems, count = [], Counter(number_of(p) for p in pages(folder))
    for number in range(1, max(count, default=0) + 1):
        if count[number] == 0:
            problems.append(f"{number:04} is missing: a page is replaced, never removed")
        if count[number] > 1:
            problems.append(f"{number:04} exists {count[number]} times: the later one needs a new number")
    for page in pages(folder):
        if not status_of(page):
            problems.append(f"{page.name[:4]} has no status: is it in force?")
        for word, target in links(page):
            if not count[target]:
                problems.append(f"{page.name[:4]} says \"{word}\" {target:04}, and that page isn't there")
            elif (BACK[word], number_of(page)) not in links(find(folder, target)):
                problems.append(f"{page.name[:4]} says \"{word}\" {target:04}, but {target:04} doesn't say \"{BACK[word]}\"")
    return problems

if __name__ == "__main__":
    for harm in sys.argv[1:] or ["nothing"]:
        with tempfile.TemporaryDirectory() as folder:
            shop(folder)
            if harm == "delete":
                find(folder, 7).unlink()
            if harm == "forget":
                set_status(find(folder, 31), "Accepted")
            if harm == "markdown":                            # the same mistake as GOV.UK writes it
                set_status(find(folder, 31), "Accepted")
                set_status(find(folder, 7), "Superseded by [The list reads the database again]" + "(0031-the-list.md)")
            if harm == "double":
                page = new(folder, "Mails wait in a queue", "2026-03-04")
                page.rename(page.with_name("0031-mails-wait-in-a-queue.md"))
            print(f"{harm}:", *check(folder) or ["all links lead there and back"], sep="\n  ")
```

**Break it.** `delete` tears out page 7. `forget` leaves out the way back, and `markdown` does the same in the form of the GOV.UK record of `MO-13`, with a link instead of a number. `double` gives two pages the same number, as in `MO-14`.

```text
$ python3 step3.py nothing delete forget markdown double
nothing:
  all links lead there and back
delete:
  0007 is missing: a page is replaced, never removed
  0031 says "Supersedes" 0007, and that page isn't there
forget:
  0007 says "Superseded by" 0031, but 0031 doesn't say "Supersedes"
markdown:
  0007 says "Superseded by" 0031, but 0031 doesn't say "Supersedes"
double:
  0031 exists 2 times: the later one needs a new number
  0007 says "Superseded by" 0031, but 0031 doesn't say "Supersedes"
```

The torn page is found twice: its number is missing from the row, and page 31 points to a hole. That's what the numbers are good for. A folder of pages with names alone would only show the hole, and only because another page pointed there.

`double` gives two messages for one mistake. The first is the cause. The second follows from it: two files are number 31, the program opens the first of them, and that's the page about mails, which replaces nothing.

<a id="by-23"></a>
## `BY-23` Look Again, Guard & Build Server
<!-- Build Your Own |  | How a page speaks up on the right day and at the right file -->
**Step 4.** `due` reads the line "Look again": a date, and behind it a value if there is one. It speaks when the day has come, or when a value in the facts has reached the limit.

```python
"""Step 4: find the pages whose day has come, or whose condition has fallen."""
import re, tempfile
from step1 import pages
from step2 import find, set_status, shop, status_of

def in_force(folder):
    return [p for p in pages(folder) if status_of(p).startswith("Accepted")]

def due(folder, today, facts):
    found = []
    for page in in_force(folder):
        line = re.search(r"^Look again: (.*)", status_of(page), re.M)
        rule = line and re.fullmatch(r"(\d{4}-\d\d-\d\d)(?:, or (\w+) >= (\d+))?", line[1].strip())
        if line and not rule:
            found.append(f"{page.name[:4]}: no program can read \"{line[1]}\"")
        elif rule and today >= rule[1]:                         # 2026-02-02 sorts like a date
            found.append(f"{page.name[:4]}: its day was {rule[1]}")
        elif rule and rule[2] and facts.get(rule[2], 0) >= int(rule[3]):
            found.append(f"{page.name[:4]}: {rule[2]} is {facts[rule[2]]}, and the page holds below {rule[3]}")
    return found

if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        shop(folder)
        set_status(find(folder, 7), "Accepted\n\nLook again: 2026-10-01, or db_cores >= 16")   # as if 31 didn't exist
        for today, cores in (("2026-02-01", 8), ("2026-02-02", 32), ("2026-10-01", 8)):
            print(today, f"{cores:2} cores:", *due(folder, today, {"db_cores": cores}) or ["nothing to look at"])
        set_status(find(folder, 7), "Accepted\n\nLook again: when the load changes")
        print("a weak condition:   ", *due(folder, "2026-02-01", {}))
```

```text
$ python3 step4.py
2026-02-01  8 cores: nothing to look at
2026-02-02 32 cores: 0007: db_cores is 32, and the page holds below 16
2026-10-01  8 cores: 0007: its day was 2026-10-01
a weak condition:    0007: no program can read "when the load changes"
```

The first row is the day before the move. In the second the condition has fallen, eight months before the day on the page. In the third nothing has changed but the calendar. The last row is a condition that only a person understands. The program says so, because a line that it skipped in silence would never fall. Two gaps stay: a page without the line "Look again" is never reported, and a value that's missing in the facts counts as 0.

**Step 5.** `guard` compares the changed files with the lines "Guards", and wants the number of the record in the message.

```python
"""Step 5: stop a change to a guarded file until its message names the record."""
import fnmatch, re, tempfile
from step2 import find, set_status, shop, status_of
from step4 import in_force

def guard(folder, files, message):
    stops = []
    for page in in_force(folder):
        rule = re.search(r"Guards: (.+)", status_of(page))
        hit = [f for f in files if rule and any(fnmatch.fnmatch(f, p) for p in rule[1].split())]
        if hit and f"ADR-{page.name[:4]}" not in message:
            title = page.read_text().splitlines()[0].split(". ", 1)[1]
            stops.append(f"STOP {hit[0]}: read ADR-{page.name[:4]}, \"{title}\", and name it in your message")
    return stops

if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        shop(folder)
        set_status(find(folder, 7), "Accepted\n\nGuards: shop/my_orders.py shop/copy_*.py")
        for files, message in ((["shop/basket.py"], "Bigger buttons"),
                               (["shop/my_orders.py"], "Remove the copy, nobody needs it"),
                               (["shop/my_orders.py"], "Sort the list by day, the copy stays (ADR-0007)")):
            print(f"{files[0]:18} | {message}\n   ", *guard(folder, files, message) or ["goes through"])
```

```text
$ python3 step5.py
shop/basket.py     | Bigger buttons
    goes through
shop/my_orders.py  | Remove the copy, nobody needs it
    STOP shop/my_orders.py: read ADR-0007, "The list my orders reads a copy", and name it in your message
shop/my_orders.py  | Sort the list by day, the copy stays (ADR-0007)
    goes through
```

**In your own repository.** `adr.py` puts the five steps behind one command. It works in the folder `doc/adr`. The way of a page is: `new`, fill in the text and the two lines below the status, let the others read it, change "Proposed" to "Accepted" by hand, and if it replaces another page, `supersede`.

```python
"""The tool for your own repository. Run it in the repository's top folder:
  adr.py new TITLE        adr.py supersede OLD NEW      adr.py check
  adr.py due [facts.json] git diff --name-only --no-renames main... | adr.py guard "MESSAGE" """
import datetime, json, sys
from pathlib import Path
from step1 import new
from step2 import supersede
from step3 import check
from step4 import due
from step5 import guard

FOLDER, today = Path("doc/adr"), datetime.date.today().isoformat()
START = "Proposed\n\nLook again: YYYY-MM-DD, or some_value >= 100\nGuards: path/to/the_odd_file.py"

def main(command="help", *args):
    found = []
    if command == "new":
        FOLDER.mkdir(parents=True, exist_ok=True)
        print(new(FOLDER, args[0], today, status=START))
    elif command == "supersede":
        supersede(FOLDER, int(args[0]), by=int(args[1]))
    elif command == "check":
        found = check(FOLDER)
    elif command == "due":
        found = due(FOLDER, today, json.loads(Path(args[0]).read_text()) if args else {})
    elif command == "guard":
        found = guard(FOLDER, sys.stdin.read().splitlines(), args[0])
    else:
        print(__doc__)
    print(*found, sep="\n", end="\n" if found else "")
    return 1 if found else 0                                  # a build server stops at 1

if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:]))
```

The build server runs two lines on each pull request. `git diff --name-only --no-renames main...` lists the files that the branch has changed since it left `main`, with the old and the new name of a renamed one, and `git log main..` its commits. So the guard gets the changed files and all messages:

```bash
python3 adr.py check
git diff --name-only --no-renames main... | python3 adr.py guard "$(git log main.. --format=%B)"
```

`python3 adr.py due facts.json` belongs in a nightly job, and not in this list. On a pull request it would stop everybody's work on 1 October, because of a page that has nothing to do with it.

<a id="by-24"></a>
## `BY-24` Exercises
<!-- Build Your Own |  | Four things to compute and build, and one to write -->
The answers of 1 to 4 are functions of one file, `answers.py`, next to the steps. It begins and ends like this:

```python
"""Answers to the exercises. Run: python3 answers.py 1|2|3|4"""
import sys, tempfile
from step1 import new, number_of, pages
from step2 import find, set_status, shop, status_of, supersede
from step3 import check, links
```

```python
if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        shop(folder)
        answer = {"1": one, "2": two, "3": three, "4": four}[sys.argv[1]]
        answer(folder)
```

**1. Tear out the last page.** Delete page 31 instead of page 7. What does the check find, and which number does the next page get?

<details><summary>Answer</summary>

```python
def one(folder):
    find(folder, 31).unlink()
    print("after deleting 0031:", *check(folder), sep="\n  ")
    print("next page:", new(folder, "Mails wait in a queue", "2026-03-04").name)
    print("now:", *check(folder), sep="\n  ")
```

```text
$ python3 answers.py 1
after deleting 0031:
  0007 says "Superseded by" 0031, and that page isn't there
next page: 0031-mails-wait-in-a-queue.md
now:
  0007 says "Superseded by" 0031, but 0031 doesn't say "Supersedes"
```

No number is missing, since 31 was the last one. Only the link of page 7 gives the loss away. And then the number is given out a second time: page 7 says that it was replaced by ADR-0031, and that's a page about mails. If the last page had replaced nothing, no check in this folder would notice. What helps is the history: the build server compares the folder with `main` and refuses a pull request that deletes a page.

</details>

**2. Follow the chain.** Page 31 is replaced by page 32. Write a function that starts at page 7 and finds the page that's in force today. What happens if somebody closes the chain to a circle?

<details><summary>Answer</summary>

```python
def newest(folder, number, seen=()):
    """Follows "Superseded by" from page to page. A circle would never end, so it's an error."""
    if number in seen:
        raise ValueError(f"circle: {[*seen, number]}")
    for word, target in links(find(folder, number)):
        if word == "Superseded by":
            return newest(folder, target, (*seen, number))
    return number
```

```python
def two(folder):
    new(folder, "The list my orders has its own table", "2027-01-15")
    supersede(folder, 31, by=32)
    print("0007 leads to", newest(folder, 7), "| check:", check(folder))
    set_status(find(folder, 32), "Superseded by ADR-0007")
    try:
        newest(folder, 7)
    except ValueError as error:
        print(error)
```

```text
$ python3 answers.py 2
0007 leads to 32 | check: []
circle: [7, 31, 32, 7]
```

`seen` holds the pages on the way. Without it the function would call itself until Python stops it. The tool makes no circle, but a hand can: if pages 8 and 9 each say that they replace the other and are replaced by it, all links lead there and back, and the check of step 3 is content. Only following the chain finds it.

</details>

**3. Find the page that points nowhere.** Page 31 is abandoned, and page 7 still says that it was replaced by it, as in `RC-20`. The check of step 3 finds nothing wrong. Which rule is missing?

<details><summary>Answer</summary>

A chain has to end at a page that's accepted:

```python
def ends(folder):
    """A chain of replaced pages must end at one that is accepted."""
    found = []
    for page in pages(folder):
        last = newest(folder, number_of(page))
        state = status_of(find(folder, last)).splitlines()[0]
        if last != number_of(page) and state != "Accepted":
            found.append(f"{page.name[:4]} leads to {last:04}, and that page is: {state}")
    return found
```

```python
def three(folder):
    page = find(folder, 31)
    set_status(page, status_of(page).replace("Accepted", "Abandoned", 1))
    print("check:", check(folder), "| ends:", *ends(folder))
```

```text
$ python3 answers.py 3
check: [] | ends: 0007 leads to 0031, and that page is: Abandoned
```

The old check says `[]`, no problems, because both links are in order. The new one knows what a link means.

</details>

**4. Three people knew.** In another company 10 % leave each year. Three people know the reason. How likely is it that nobody is left after five years? And if only two knew?

<details><summary>Answer</summary>

One person has left with a chance of 1 − 0.9⁵ = 1 − 0.590 = 0.410. All three: 0.410³.

```python
def four(folder):
    gone = 1 - 0.9 ** 5                                       # one person has left after five years
    print(f"one: {gone:.1%}, all three: {gone ** 3:.1%}, two of them: {gone ** 2:.1%}")
```

```text
$ python3 answers.py 4
one: 41.0%, all three: 6.9%, two of them: 16.8%
```

One more person who knows lowers the chance from 17 % to 7 %.

</details>

**5. Repair this record.** "ADR 12: Kafka. Status: done. We use Kafka because it's the industry standard and scales. Alternatives: none. Consequences: better performance."

<details><summary>Answer</summary>

One possible version, with values made up for the exercise:

> **12. Order events go through Kafka.** Status: Accepted. Look again: 2028-03-04, or reading_teams >= 10. **Context**: five teams need to hear of each order, 46/s in the evening. Today the orders service calls each of them, and if one is slow, the customer waits. New readers come about twice a year. **Options**: (1) keep the calls and give each a time limit. No: a call that runs out is an order that this team never hears of. (2) A table in our database that the teams read. No: five teams would then depend on our columns. (3) Kafka, a store for streams of events. Yes. **Consequences**: good, a new reader needs no change on our side. Bad, a team can read an event twice and must be able to take it, and two of us have to learn to run Kafka, about a month of work. With ten reading teams two people are no longer enough to look after it.

What was wrong: the title names a product and not a decision. "Industry standard" would be just as true in the next company, so it explains nothing about this one. No other way is named, so each newcomer proposes one. And a consequence without a bad side means that nobody looked for it.

</details>

The other programs of this page print its tables: `load.py`, `cost.py`, `people.py`, `count.py`, `race.py`, and `life.py` with one of the words `record`, `31`, `guard`, `due`, `log`, `line`, `diff`.

# Reference
This part is for looking things up: errors, a page to copy, words, formulas and sources.

<a id="rf-25"></a>
## `RF-25` What People Get Wrong
<!-- Reference | To look up | Eight sentences that sound right and aren't -->
| What people say | What's true |
|---|---|
| "We have a wiki for that" | A wiki lives far away from the code, and its pages are often overwritten. The record lies in the repository, and is changed in the same pull request as the program |
| "The code documents itself" | The code shows what it does. It can't show the three ways that weren't taken, nor the evening for which it was built |
| "A record has to be kept up to date" | Only its status and its look-again line. The text is right for its date. What describes today's system is another document |
| "A record is a law" | It holds for as long as its reasons do. A good one says itself when they end |
| "First decide everything, then write it down" | Writing finds the gaps. Rosa's question came because there was a text to read |
| "More records are better" | Each costs about two hours, and a book of 200 trivial pages hides the ten that matter |
| "The architect writes them" | Whoever makes the decision writes it. Otherwise the decisions of a Thursday afternoon are missing |
| "If all links work, the book is in order" | Links can be right and their end wrong, see `RC-20`. And a third of 147 real records never got past the first state |

<a id="rf-26"></a>
## `RF-26` Template & Glossary
<!-- Reference |  | A page to copy, and each word in one line -->
```markdown
# 12. The decision as a sentence

Date: 2026-03-04

## Status

Proposed

Look again: 2028-03-04, or some_value >= 100
Guards: path/to/the_odd_file.py

## Context

What is true today, with numbers? What forces us to decide now?

Options:
1. ... No, because ...
2. ... Yes.

## Decision

We will ... Decided by ... Against it was ..., because ...

## Consequences

- Good: ...
- Bad: ... (at least one)
```

| Word | Meaning |
|---|---|
| **ADR** | architecture decision record: one decision on one page |
| **Architecturally significant** | expensive to change later, or something that others depend on |
| **Branch, merge** | a private line of commits, and its way back into the common one |
| **Commit** | one saved change with date, author and message |
| **Condition** | the value or event after which the decision has to be looked at again |
| **Force** | a fact that pushes the decision to one side |
| **Guard** | a check that wants the record named when certain files change |
| **Immutable** | not changed after it's accepted, apart from status and look-again line |
| **RFC** | a request for comments: the discussion before the decision |
| **Superseded** | replaced by a newer record, and kept |

| Formula | With the values of this page |
|---|---|
| cores = orders/s × work per order + lists/s × work per list | 116 × 0.040 + 500 × 0.008 = 8.64 |
| nobody left = (1 − (1 − leaving share)^years)^people | (1 − 0.8⁵)² = 45 % |
| worth it if chance ≥ price of the page / price of the talk | 125 / 480 min = 26 % |

<a id="rf-27"></a>
## `RF-27` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Michael Nygard, "Documenting Architecture Decisions", 15 November 2011 [link](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions) | `read` |
| <a id="r2"></a>2 | AWS Prescriptive Guidance, "Architectural decision record process", as of December 2026 [link](https://docs.aws.amazon.com/prescriptive-guidance/latest/architectural-decision-records/adr-process.html) | `read` |
| <a id="r3"></a>3 | Cosmos SDK, "ADR Creation Process", at commit c080468 [link](https://raw.githubusercontent.com/cosmos/cosmos-sdk/c080468085b367bc39e3dd3d8062118e0178cb8e/docs/architecture/PROCESS.md) | `read` |
| <a id="r4"></a>4 | GOV.UK, record 4 of the repository govuk-aws, at commit 81ee9f6, MIT License, Crown Copyright (Government Digital Service) [link](https://raw.githubusercontent.com/alphagov/govuk-aws/81ee9f6e91fd8692fbf751ecf980c671c13aa3c0/docs/architecture/decisions/0004-dns-definitions-for-hosts-and-services.md), added in [7593ac6](https://github.com/alphagov/govuk-aws/commit/7593ac65), replaced in [52979fc](https://github.com/alphagov/govuk-aws/commit/52979fc8) | `read` |
| <a id="r5"></a>5 | GOV.UK, commit "Add DNS ADR", 14 July 2017 [link](https://github.com/alphagov/govuk-aws/commit/12684541), merged in [024ef8f](https://github.com/alphagov/govuk-aws/commit/024ef8f6) | `read` |
| <a id="r6"></a>6 | GOV.UK, record 15, at commit 81ee9f6 [link](https://raw.githubusercontent.com/alphagov/govuk-aws/81ee9f6e91fd8692fbf751ecf980c671c13aa3c0/docs/architecture/decisions/0015-dns-infrastructure.md) | `read` |
| <a id="r7"></a>7 | GOV.UK, merge of the second record 15, 14 July 2017 [link](https://github.com/alphagov/govuk-aws/commit/bbb8b086) | `read` |
| <a id="r8"></a>8 | GOV.UK, commit "Fix ADR numbering & links", 20 July 2017 [link](https://github.com/alphagov/govuk-aws/commit/9fa6a550), merged in [e4ae8d8](https://github.com/alphagov/govuk-aws/commit/e4ae8d8e). The script: [2012e20](https://github.com/alphagov/govuk-aws/commit/2012e209), the build step: [9af3f6a](https://github.com/alphagov/govuk-aws/commit/9af3f6a9) | `read` |
| <a id="r9"></a>9 | Git, "git-log", option -S [link](https://git-scm.com/docs/git-log) | `read` |
| <a id="r10"></a>10 | Ministry of Justice, Cloud Platform, folder of records at commit 4dadd18 [link](https://github.com/ministryofjustice/cloud-platform/tree/4dadd1881d98bc4b66d097b45eb9115da78f1c8b/architecture-decision-record) | `read` |
| <a id="r11"></a>11 | U.S. Bureau of Labor Statistics, "Employee Tenure in 2026", 24 September 2026 [link](https://www.bls.gov/news.release/tenure.nr0.htm) | `read` |
| <a id="r12"></a>12 | Cosmos SDK, folder of records at commit c080468 [link](https://github.com/cosmos/cosmos-sdk/tree/c080468085b367bc39e3dd3d8062118e0178cb8e/docs/architecture) | `read` |
| <a id="r13"></a>13 | Buchgeher and others, "Using Architecture Decision Records in Open Source Projects: An MSR Study on GitHub", IEEE Access 2023, abstract only [link](https://api.openalex.org/works/doi:10.1109/access.2023.3287654) | `read` |
| <a id="r14"></a>14 | Debian Security Advisory DSA-1571-1, 13 May 2008, archived copy [link](https://web.archive.org/web/2008/http://www.debian.org/security/2008/dsa-1571) | `read` |
| <a id="r15"></a>15 | Russ Cox, "Lessons from the Debian/OpenSSL Fiasco", 21 May 2008 [link](https://research.swtch.com/openssl) | `read` |
| <a id="r16"></a>16 | Mail to openssl-dev, "Random number generator, uninitialised data and valgrind", 1 May 2006, 19:14 [link](https://marc.info/?l=openssl-dev&m=114651085826293&w=2) | `read` |
| <a id="r17"></a>17 | Answer on openssl-dev, 1 May 2006, 22:34 [link](https://marc.info/?l=openssl-dev&m=114652287210110&w=2) | `read` |
| <a id="r18"></a>18 | Inquiry Board (chairman J. L. Lions), "Ariane 5, Flight 501 Failure", 19 July 1996, copy of the University of Minnesota [link](https://www-users.cse.umn.edu/~arnold/disasters/ariane5rep.html) | `read` |
| <a id="r19"></a>19 | Cosmos SDK, ADR 010, at commit c080468 [link](https://raw.githubusercontent.com/cosmos/cosmos-sdk/c080468085b367bc39e3dd3d8062118e0178cb8e/docs/architecture/adr-010-modular-antehandler.md) | `read` |
| <a id="r20"></a>20 | Cosmos SDK, ADR 022, at commit c080468 [link](https://raw.githubusercontent.com/cosmos/cosmos-sdk/c080468085b367bc39e3dd3d8062118e0178cb8e/docs/architecture/adr-022-custom-panic-handling.md) | `read` |
| <a id="r21"></a>21 | Cosmos SDK, ADR 045, at commit c080468 [link](https://raw.githubusercontent.com/cosmos/cosmos-sdk/c080468085b367bc39e3dd3d8062118e0178cb8e/docs/architecture/adr-045-check-delivertx-middlewares.md) | `read` |
| <a id="r22"></a>22 | Cosmos SDK, pull request 11979, "Revert middlewares to antehandlers (part 1/2)", merged 20 May 2022 [link](https://github.com/cosmos/cosmos-sdk/pull/11979) | `read` |
