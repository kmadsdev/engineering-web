<!-- AD-07.40 | deep | M -->
# Bounded Contexts
`AD-07.40` [System Design](../../README.md) › Architecture Styles › Domain-Driven Design · about 59 minutes

The same word can mean four things in one company, and everybody is right. A bounded context is the part of a company, and of its software, in which a word has exactly one meaning. Programs that ignore this can grow one class with dozens of fields that nobody dares to touch. And when NASA lost a spacecraft in 1999, the root cause was a number that crossed such a border in the wrong unit. [[1]](#r1) After this page you can hear where a border runs, build two models with a translator between them, and test that border so that it breaks before a release and not after it.

**Needs**: [Classes & Objects](../../../low-level-design/building-blocks/classes-objects/README.md). **Leads to**: [Context Mapping](../context-mapping/README.md), [Anti-Corruption Layer](../anti-corruption-layer/README.md), [Aggregates](../aggregates/README.md), [Service Decomposition](../../microservice-patterns/service-decomposition/README.md), [Modular Monolith](../../single-deployment-styles/modular-monolith/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <tr><td colspan="4" align="left"><b>Level 1: The idea</b> · You've never heard of it · about 7 minutes</td></tr>
    <!-- The Idea -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>The Idea</h3>
    <h8>A scene</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">One Form for the Apple</a></td><td>Why a form that asks everything stops the person who sells</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Four Cards and a Delivery Note</a></td><td>How each keeps their own words and they still work together</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">From the Farm to the Shop</a></td><td>What is the card, the note and the crate number in a computer</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 16 minutes</td></tr>
    <!-- One Word, Four Meanings -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>One Word, Four Meanings</h3>
    <h8>The class with 58 fields</h8></td>
    <td nowrap><code>WD-04</code></td><td><a href="#wd-04">One Class for Everybody</a></td><td>Who really needs which of its fields</td></tr>
    <tr><td nowrap><code>WD-05</code></td><td><a href="#wd-05">The Price of Agreement</a></td><td>How many questions a change needs with one class and with four</td></tr>
    <!-- Drawing the Border -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Drawing the Border</h3>
    <h8>Five things, one line</h8></td>
    <td nowrap><code>BC-06</code></td><td><a href="#bc-06">What Belongs to a Context</a></td><td>What has to end at the same line for the border to hold</td></tr>
    <tr><td nowrap><code>BC-07</code></td><td><a href="#bc-07">Finding the Borders</a></td><td>Which sentences, rules and rhythms show where a meaning ends</td></tr>
    <tr><td nowrap><code>BC-08</code></td><td><a href="#bc-08">Same Number, Different Card</a></td><td>What the four records of an order share, and why an address may exist twice</td></tr>
    <tr><td nowrap><code>BC-09</code></td><td><a href="#bc-09">Who Translates</a></td><td>Five ways to treat a border, and when each one is right</td></tr>
    <tr><td nowrap><code>BC-10</code></td><td><a href="#bc-10">Module, Schema or Service</a></td><td>Three kinds of wall, what each costs, and which one to build first</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 24 minutes</td></tr>
    <!-- At the Border -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>At the Border</h3>
    <h8>In slow motion</h8></td>
    <td nowrap><code>DD-11</code></td><td><a href="#dd-11">One Order, Four Records</a></td><td>What each context writes down while order 8412907 passes</td></tr>
    <tr><td nowrap><code>DD-12</code></td><td><a href="#dd-12">The Note, Byte by Byte</a></td><td>One message, and what two translators take from it</td></tr>
    <tr><td nowrap><code>DD-13</code></td><td><a href="#dd-13">Loud and Silent Changes</a></td><td>Which changes of a note are noticed, and which ones only the books show</td></tr>
    <tr><td nowrap><code>DD-14</code></td><td><a href="#dd-14">A Real Order Class</a></td><td>How many fields a big shop program puts on its order, and why it can live with them</td></tr>
    <tr><td nowrap><code>DD-15</code></td><td><a href="#dd-15">Walls in a Database</a></td><td>How PostgreSQL keeps Books out of Buying's tables and still gives it the total</td></tr>
    <!-- Moving the Border -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Moving the Border</h3>
    <h8>One group of fields at a time</h8></td>
    <td nowrap><code>MB-16</code></td><td><a href="#mb-16">Out of the Big Class</a></td><td>How a context leaves a running program without a stop</td></tr>
    <tr><td nowrap><code>MB-17</code></td><td><a href="#mb-17">Deleting Across a Border</a></td><td>Why the customer may vanish in one context and has to stay in another</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3></td>
    <td nowrap><code>RC-18</code></td><td><a href="#rc-18">Mars Climate Orbiter, 1999</a></td><td>A number that crossed a border without translation</td></tr>
    <tr><td nowrap><code>RC-19</code></td><td><a href="#rc-19">Shopify's Shop, 2020</a></td><td>How one setting left a class of more than 3,000 lines</td></tr>
    <tr><td nowrap><code>RC-20</code></td><td><a href="#rc-20">GitLab's List of Contexts, 2024</a></td><td>What it takes to write 71 borders into one file, and to have a program guard them</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 10 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Build Your Own</h3></td>
    <td nowrap><code>BY-21</code></td><td><a href="#by-21">Four Steps to a Tested Border</a></td><td>From the class that refuses a gift card to a border that stops a bad release</td></tr>
    <tr><td nowrap><code>BY-22</code></td><td><a href="#by-22">Break It</a></td><td>Cause the error of the Mars Climate Orbiter with a parcel scale</td></tr>
    <tr><td nowrap><code>BY-23</code></td><td><a href="#by-23">Exercises</a></td><td>Four exercises, from a sum to a delete in two contexts</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td nowrap><code>RF-24</code></td><td><a href="#rf-24">What People Get Wrong</a></td><td>Seven sentences that sound right and lead to the wrong line</td></tr>
    <tr><td nowrap><code>RF-25</code></td><td><a href="#rf-25">Formulas</a></td><td>The sums of this page in one table</td></tr>
    <tr><td nowrap><code>RF-26</code></td><td><a href="#rf-26">Glossary</a></td><td>Terms with an everyday image</td></tr>
    <tr><td nowrap><code>RF-27</code></td><td><a href="#rf-27">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
An apple farm in September. No computer needed.

<a id="id-01"></a>
## `ID-01` One Form for the Apple
<!-- The Idea | A scene | Why a form that asks everything stops the person who sells -->
Berta grows apples. Kjell drives them to town, Lupe sells them at the market, and Mr. Adeyemi keeps the books. Each of them has a notebook, and all four notebooks are about apples.

![Pickers beside a red harvesting machine at the edge of a long row of apple trees under nets](./figures/apple-harvest.jpg)
*Figure 1: One apple, many trades: whoever picks it, drives it, sells it and books it needs other facts about it. Photo: Marsupium, [CC0](https://creativecommons.org/publicdomain/zero/1.0/), [source](https://commons.wikimedia.org/wiki/File:Apple_harvest_in_South_Tyrol_2015.jpg). Scaled down.*

Berta's nephew Emil wants to help. Four notebooks for the same apples look like a waste to him. So he asks everybody what they need to know, and prints one form for "the apple", with all the questions on it. There are 58. Each crate gets one, and the rule is that a form has to be complete.

![Four pictures. Emil shows a form with 58 questions. Lupe can't sell crate 417 because the question about its place on the truck is unanswered. She writes a 1 and multiplies the weight 19.4 by 2.50. Mr. Adeyemi finds 48.50 in the books instead of 45.00](./figures/one-form.svg)
*Figure 2: One word on the form had two meanings. Kjell's weight includes the wooden crate, and Lupe sells only what's in it.*

1. A customer wants the whole crate 417. The form isn't complete: "place on the truck" is empty. That's a question for Kjell, and Lupe has no truck.
2. She writes a 1, so that the form is full.
3. She reads "weight: 19.4" and multiplies it by 2.50 a kilo. That's 48.50.
4. In the evening Mr. Adeyemi finds that they sold wood. The crate itself weighs 1.4 kilos. The apples weigh 18.0, and 18.0 × 2.50 is 45.00.

Two different things went wrong here. The empty line was annoying, but at least it was *visible*. The weight was worse. The form was full, the number was correct, and it meant something else than Lupe thought.

Emil didn't do sloppy work. His mistake was to believe that there's one apple. For Berta an apple is a tree and a week in September. For Kjell it's a box on a truck. For Lupe it's a color and a price, and for Mr. Adeyemi it's a line in a book. All four are right.

<a id="id-02"></a>
## `ID-02` Four Cards and a Delivery Note
<!-- The Idea |  | How each keeps their own words and they still work together -->
So they throw the form away. Each gets a card that asks only what that person needs, in that person's words. On Kjell's card "weight" is what the truck carries. On Lupe's card "weight" is what the customer eats.

Two things hold the cards together:

- **The number of the crate** is on all four. That's how they know that they're talking about the same one.
- **The delivery note** travels with the crate from Kjell to Lupe. It's the one place where his language is turned into hers. It says "19.4 on the truck, 1.4 of that is the crate", so that nobody has to guess. Lupe takes one off the other and writes 18.0 on her own card.

![Five pictures. Berta's card has the tree and the day. Kjell's card has weight 19.4 and height. Kjell gives Lupe a note: 19.4 on the truck, 1.4 of wood. Lupe's card says weight 18.0 and price 45.00. Mr. Adeyemi's card says sold 45.00](./figures/four-cards.svg)
*Figure 3: The crate number stays the same on every card. The weight changes at one place only, and there Lupe translates it.*

When Kjell buys a new truck and wants to note the height of the crates, he changes his card, and nobody else has to know. Only when he wants to change something *on the note* does he have to talk to Lupe.

That costs something, too. The crate number now stands on four cards, and Lupe has to do the sum with each note. For one person with ten crates it would be silly. The cards pay off when several people with different work use the same word.

<a id="id-03"></a>
## `ID-03` From the Farm to the Shop
<!-- The Idea |  | What is the card, the note and the crate number in a computer -->
A web shop has the same problem with the word "order". For the people at the checkout an order is a promise to a customer: three things for 79.00 euros. For payments it's an amount on a card. For the warehouse it's a parcel with a weight, and for the bookkeeping it's a sale with tax.

![Order 8412907 as four cards. Buying: a promise, a shoe and two pairs of socks, 79.00 euros. From it an arrow goes to each of the others. Payments: an amount on a card. Goods: a parcel, 3 pieces, 1,600 grams. Books: an entry, 66.39 and 12.61 of tax](./figures/shop.svg)
*Figure 4: Four parts of the program, and each has its own card for order 8412907. Each arrow is a delivery note, and each receiver turns it into their own words.*

If programmers build one big description of "the order" for all four, they've built Emil's form. If each part has its own small one, and a translation wherever two parts meet, they've built the four cards. Checkout, which programmers here call *Buying*, is Berta, where the thing begins. Payments is Lupe, the warehouse (*Goods*) is Kjell, and the *Books* stay with Mr. Adeyemi. Crate 417 is order number 8412907, and the delivery note is a short message from one part to another. In the shop it's Buying that writes the note. The rule is the one from the farm: whoever receives it translates.

| Word | On the farm | In plain words |
|---|---|---|
| **Model** | a card | the few facts about a thing that somebody needs for their work |
| **Bounded context** | one person's work, with their notebook and their words | the area in which each word has one meaning |
| **Border** | the handover from Kjell to Lupe | where a word may change its meaning |
| **Translation** | Lupe takes the wood off the weight on the note | turning the words of one side into those of the other |
| **Shared number** | 417 on every card | how both sides know that they mean the same thing |
| **One model for all** | the form with 58 questions | the attempt to describe a thing once for everybody |
| **Leaked rule** | "place on the truck must be filled in" at the market stall | a rule of one area that stops the work of another |

**Where the picture stops being true.** There's only one crate 417, and it travels from hand to hand. An order doesn't travel. All four parts keep their own record of it, at the same time and for years. And people ask back: Lupe could have called Kjell and said "is that with the crate?" A program never asks. It takes the 19.4 and calculates.

**Where you've met it.** Say "date" to a farmer, a historian and somebody in love. Or look at an online order that says "completed" while you're still waiting for the parcel: for the payment part it was complete.

**In one breath**: the same word means different things to different people, and all of them are right. So good software doesn't build one big description for everybody, but a small one for each kind of work. A shared number connects them, and wherever two of them meet, somebody translates.

How do you find the borders in a real company, what does a border look like in a program, and what does it cost?

# Level 2: How it works
The farm becomes Maré, a web shop with 40 engineers and a million orders a day. In its program there's a class `Order`, and it has 58 fields.

These words come up all the time from here on:

- A **class** describes one kind of thing in a program: its **fields** (the facts) and its rules.
- A **module** is a part of a program with its own folder and a list of what others may use. A **service** is a program that runs on its own and is asked over the network.
- A **table** is where a database keeps records of one kind, a row for each. A **schema** in the database PostgreSQL is a named drawer of tables, with its own permissions.
- A **transaction** is a group of changes in a database that happen all together or not at all. The **commit** is the moment at which they become final.
- A **view** is a stored query that looks like a table. Others can be allowed to read it instead of the table itself.
- A **message** is a note that one part leaves for others, such as "order placed". It's usually written in **JSON**, a way to write data as text: `{"order": 8412907}`.
- A **release** puts a new version of the program into use.
- **Gross** is a price with tax, **net** is without. `total_cents` 7900 is 79.00 euros.
- An **object** is one thing made from a class, for example order 8412907 with its 58 values. A **byte** is about one letter of a text in the computer.
- **On-call** means that somebody can be woken at night when the service fails.
- **ms** is a millisecond, a thousandth of a second.

The way of an order through the four contexts:

1. **Buying** takes the click and asks **Goods** to put the three things aside.
2. Buying asks **Payments** to secure the money. Payments lets the bank promise it, and answers yes or no.
3. Buying says "order placed". Goods hears it and packs a parcel. **Books** hears it and opens a line.
4. Goods says "parcel left". Payments takes the promised money and tells Books, Books writes the sale with its tax, and Buying tells the customer.

```mermaid
flowchart LR
  B["Buying<br/>a promise"] -->|"1 put aside"| G["Goods<br/>a parcel"]
  B -->|"2 secure 79.00"| P["Payments<br/>an amount"]
  B -->|"3 order placed"| G
  B -->|"3 order placed"| K["Books<br/>an entry"]
  G -->|"4 parcel left"| P
  G -->|"4 parcel left"| K
  G -->|"4 parcel left"| B
  P -->|"4 money taken"| K
```
*Figure 5: Four parts, and each arrow is a border where words change. The numbers are those of the list.*

## Reference shop
Maré is invented. **set** is a value chosen for this page, **calc** is computed here.

| Parameter | Value | Origin |
|---|---|---|
| Company | 40 engineers in 6 teams, 60 changes a week, 1 M orders a day | set, as on [Monolith](../../single-deployment-styles/monolith/README.md) |
| Class `Order` | 58 fields: the number, and 16 of Buying, 11 of Payments, 14 of Goods, 16 of Books | set, [fields.py](fields.py) |
| Changes to `Order` | 12 of the 60 a week, 3 for each context | set |
| Order 8412907 | a shoe for 49.00 and two pairs of socks for 15.00 each = 79.00 EUR gross | set |
| Its tax | 19 % inside the price: 79.00 / 1.19 = 66.39 net and 12.61 tax | calc |
| Its parcel | 900 g + 2 × 290 g + 120 g of cardboard = 1,600 g | set, calc |
| Messages | a note such as "order placed" is read 0.3 s after it was written | set |
| Times | own work 20 ms, putting the goods aside 20, payment 160, commit 5 = 205 ms until "placed" | set, as on [Synchronous vs Asynchronous Communication](../../core-trade-offs/synchronous-vs-asynchronous-communication/README.md) |

<a id="wd-04"></a>
## `WD-04` One Class for Everybody
<!-- One Word, Four Meanings | The class with 58 fields | Who really needs which of its fields -->
Emil's form exists in many older programs. It's a class or a table with the name of something central: Order, Customer, Product. It started small, and each team added what it needed. In code such a thing is called a **god class**.

![58 squares in four rows by context. Eleven of them have a thick black edge: six of Buying, two of Payments, three of Goods, none of Books](./figures/fields.svg)
*Figure 6: Eleven of the 58 fields matter to more than one context. The other 46 and the shared number live together only because of a word. Drawn from the lists in fields.py.*

```text
$ python3 fields.py mare
context    own  of others  number  needs   of 58
Buying      16          4       1     21     36%
Payments    11          3       1     15     26%
Goods       14          2       1     17     29%
Books       16          7       1     24     41%
11 of 58 fields cross a border, 16 readings in all
most read: left_at 3, total_cents 2, currency 2, lines 2
```

"Needs" is what a context decides itself, plus what it reads from others, plus the number. Even Books, which reads the most, needs 24 of the 58. So the class is mostly noise for everybody. That alone would only be ugly. Three things make it expensive:

- **One question has four right answers.** "Is order 8412907 finished?" Buying says yes when it's placed, Payments when the money has arrived, Goods when the parcel has left, and Books when the invoice is paid. A field `status` has room for one of them. Whoever adds a value to it changes the answer for the other three.
- **Rules leak.** Goods needs a weight, so the class demands one. Then the shop wants to sell gift cards, which weigh nothing, and the checkout refuses them. That's the unanswered question at the market stall.
- **Nobody knows who reads a field.** So nobody removes one, and each change needs a look at everything.

Bigger discipline doesn't help. The more carefully four departments agree on "the" order, the longer the agreement takes, and the result is a compromise that fits none of them. Eric Evans, whose book "Domain-Driven Design" made bounded contexts known, writes that unifying the whole model of a large system "will not be feasible or cost-effective". [[2]](#r2)

<a id="wd-05"></a>
## `WD-05` The Price of Agreement
<!-- One Word, Four Meanings |  | How many questions a change needs with one class and with four -->
If Kjell wants a new line on the common form, he has to ask three people. If he wants it on his own card, he asks nobody. For Maré that can be computed, from the set values: 12 changes a week, and the lists of who reads what.

**One class.** Nobody knows for sure who reads a field, so before each of the 12 changes a week somebody asks all three other contexts: 12 × 3 = **36 questions a week**.

**Four contexts.** A change matters to others only if it touches a field that crosses a border. The eleven crossing fields are read 16 times in all: `left_at` by three other contexts, `total_cents`, `currency` and `lines` by two each, and seven fields by one. If changes hit all 58 fields equally often, a change leads to 16 / 58 = 0.28 questions, and 12 changes to **3.3 a week**.

![Questions a week against the number of groups. With one class the line climbs from 6 at two groups over 36 at four to 168 at eight and 396 at twelve. With contexts it goes from 0.5 over 3.3 and 15.6 to 36.8](./figures/questions.svg)
*Figure 7: With Maré's set values, contexts divide the questions by about eleven. The line still bends upward, as long as every group needs something from every other. Computed by fields.py.*

```text
$ python3 fields.py questions
groups  pairs  one class  contexts   (questions a week)
     2      1          6       0.5
     4      6         36       3.3
     6     15         90       8.3
     8     28        168      15.6
    12     66        396      36.8
```

With *n* groups that bring three changes a week each, one class needs 3 × n × (n - 1) questions. For contexts the program assumes that each new group is like the first four: 57 / 4 fields of its own, and 16 / 12 readings from each other group. With eight groups the class has 1 + 8 × 14.25 = 115 fields. There are 8 × 7 = 56 ways from one group to another, with 56 × 16 / 12 = 74.7 readings. So 24 changes a week lead to 24 × 74.7 / 115 = 15.6 questions.

So a border isn't a cure for growth by itself. In this model it makes each pair eleven times cheaper. The other half of the cure is that most pairs have nothing to say to each other.

**What this model hides.** It's easy to believe that contexts save *borders*. Between four groups there are 4 × 3 / 2 = 6 pairs, and at Maré all six exchange something, even after the split. What shrinks is what crosses them. If your contexts pass 50 of 58 fields around, you've gained only extra work. And real changes don't hit all fields equally often. So 36 and 3.3 are results of an invented shop and no measurement of a real one. The way to compute them carries over, the factor of eleven doesn't: count your own fields and readers.

<a id="bc-06"></a>
## `BC-06` What Belongs to a Context
<!-- Drawing the Border | Five things, one line | What has to end at the same line for the border to hold -->
On the farm a card alone wasn't enough. Kjell's card worked because Kjell also has his own words, his own notebook and the right to change both. A bounded context is a line at which five things end together:

| What ends there | At Maré, for Goods | If it doesn't end there |
|---|---|---|
| **The words** | "order" means a parcel | meetings in which two people agree and mean two things |
| **The model** | class `Parcel` with 17 fields: 14 of its own, 2 that it reads, the number | the class with 58 |
| **The rules** | "a parcel has a weight" | gift cards that can't be sold |
| **The data** | its own tables, and nobody else reads them | a renamed column breaks the bookkeeping |
| **The owner** | one team that decides alone | each change waits for a meeting |

The common language *inside* the line has a page of its own: [Ubiquitous Language](../ubiquitous-language/README.md). Evans puts all of this in one instruction: set the boundaries explicitly in terms of team organization, of usage in parts of the application, and of code bases and database schemas. [[3]](#r3)

**One team can own several contexts, but one context shouldn't have two teams.** At Maré the money team owns Payments and Books. They're still two contexts, because "finished" means something else in each. If two teams share one, they need an agreement for each change again, and the line is only on paper.

<a id="bc-07"></a>
## `BC-07` Finding the Borders
<!-- Drawing the Border |  | Which sentences, rules and rhythms show where a meaning ends -->
Nobody can see a border in a list of tables. You hear it. Sit with the people who do the work, and listen for the moment at which somebody says "well, *for us* an order is ...".

![An electricity meter on a wall with a small display and a bundle of cables below](./figures/meter.jpg)
*Figure 8: One device on a wall. In one company its name meant three things. Photo: GautamSudhanshu, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:Electricity_meter_in_India.jpg). Scaled down.*

Martin Fowler tells of an electricity company in which "meter" had subtly different meanings: the connection between the grid and a place, the connection between the grid and a customer, or the device on the wall, which can be replaced when it's faulty. In talk such differences can be smoothed over, in a program they can't: does the customer get a new meter when the box is swapped? [[2]](#r2)

Four signs, the strongest first:

1. **One word, two definitions.** Ask each department to finish the sentence "an order is finished when ...". Two answers, two contexts. Two *words* for the same thing are a hint as well: "customer" at the checkout, "debtor" in the books.
2. **Rules that must hold in the same moment stay together.** "The total is the sum of the lines" has to be true at any time, so lines and total belong in one context. "What's packed is what was ordered" may become true an hour later. That's a line you can cut along. Inside a context the same question comes back on a smaller scale. An order and its lines are always saved together, as one piece. Such a piece is called an [aggregate](../aggregates/README.md).
3. **Different rhythm.** Buying tries something new each week. Books changes when a tax law does. If they live in one class, the weekly release carries the tax along.
4. **Different experts.** If you have to call another person to understand a rule, you've probably crossed a line.

```mermaid
flowchart TB
  A["Two groups use the word 'order'"] --> B{"Same definition?"}
  B -->|no| C["Two contexts"]
  B -->|yes| D{"Must their rules hold<br/>in the same moment?"}
  D -->|yes| E["One context"]
  D -->|no| F{"Do they change for<br/>different reasons?"}
  F -->|yes| C
  F -->|no| E
```
*Figure 9: Meaning decides first, then the rules, then the rhythm. The size of the code isn't a question at all.*

**Three cuts that go wrong.** *By table* ("the customer service"): every action then needs all services. *By screen*: the page "my orders" shows facts of three contexts, and it's a view on them and no context of its own. *By today's organization chart*: it changes in the next reorganization, and the meaning of "order" doesn't.

<a id="bc-08"></a>
## `BC-08` Same Number, Different Card
<!-- Drawing the Border |  | What the four records of an order share, and why an address may exist twice -->
417 is on all four cards. In the same way 8412907 is in all four contexts, and it's the only thing that all four must share. Everything else is private, or it's handed over.

- **The number is given once**, by the context in which the thing begins. The others store it and never invent one. Goods has its own parcel number as well, since one order can become two parcels.
- **Refer by number.** Goods writes down `order = 8412907`, just the number. If it got Buying's whole object in its hands, it would soon read fields that nobody promised.

Then the delivery address stands in Buying, in Goods and on the invoice in Books. Isn't that the duplication that every programmer learns to avoid? Look at what each copy means:

| Copy | Says | When the customer moves |
|---|---|---|
| Buying: `deliver_to` | where the parcel should go | can be changed until the parcel is packed |
| Goods: `address` | where the box went | stays, because it's a fact about the past |
| Books: `bill_to` | whom the invoice names | stays, an invoice is only corrected by another document |

They're three facts that happen to have the same letters on the first day. It would be a real duplicate if one were *supposed* to follow the other and there were no message for it. So the question for each copy is: who may change it, and how does the copy find out?

<a id="bc-09"></a>
## `BC-09` Who Translates
<!-- Drawing the Border |  | Five ways to treat a border, and when each one is right -->
Kjell writes what's on the truck and what the wood weighs. Lupe takes off the wood. **The one who receives translates**, because only the receiver knows what they need. The sender's duty is another one: write a clear note and keep to it.

| Way | How it works | Take it when | It loses when |
|---|---|---|---|
| **Published language** | the sender defines one note for everybody, such as `OrderPlaced`, and keeps it stable | several contexts read the same facts | there's one reader, and both sides change every week |
| **Anti-corruption layer** | the receiver has a translator, and only its result enters the model | the sender's words don't fit, or come from old or bought software | the models are nearly the same, and it only copies fields |
| **Conformist** | the receiver takes over the sender's words as they are | the other side won't move and its model is good enough | its words change your rules |
| **Shared kernel** | both own a small common piece, `Money` for example | it's tiny and seldom changes | it grows: then it's Emil's form again |
| **Separate ways** | no connection | the shared piece costs more than it brings | people start to copy data by hand |

The names come from Eric Evans, and you'll meet them in many books and talks. [[3]](#r3) At Maré, Buying publishes a note, and Goods and Books each have a translator of about ten lines. That's the usual pair. The whole map with all borders is the subject of [Context Mapping](../context-mapping/README.md).

<a id="bc-10"></a>
## `BC-10` Module, Schema or Service
<!-- Drawing the Border |  | Three kinds of wall, what each costs, and which one to build first -->
The four people of the farm can work in one barn or in four. A context says where a *meaning* ends. How thick the wall is there is a second question.

![Three drawings of the border between Buying and Books: a function between modules, a view between database schemas, a message between services](./figures/walls.svg)
*Figure 10: The same line three times. What crosses it is a function call, a prepared view or a message, and each time it's a chosen list of fields.*

| Wall | What stops somebody from reaching over | Costs | Moving the line later |
|---|---|---|---|
| **Module** in one program | a check at each build, or good manners | next to nothing | move files |
| **Schema** in one database | the database refuses, see [Walls in a Database](#dd-15) | a permission for each role | move tables |
| **Service** with its own database | there's no way around it | network, late data, its own release and on-call | a project |

**Start with the thin wall.** In the first year you'll put some lines in the wrong place, and then you want to move files and not databases. [Microservices](../../distributed-styles/microservices/README.md) counts what the thick one costs a company of Maré's size. A service that shares its class with three others has the costs of the wall and none of its use.

**When one model is enough.** A team of five, one product, one meaning for each word: build one model. A translator between two things that are the same is pure work. The time for a second context comes with the first sentence that needs "for us".

What does such a note look like in full, how does a changed word slip through, and what did it do to a spacecraft?

# Level 3: Under the hood
One order in slow motion, the bytes at the border, a wall that a database guards, and three real cases.

<a id="dd-11"></a>
## `DD-11` One Order, Four Records
<!-- At the Border | In slow motion | What each context writes down while order 8412907 passes -->
Crate 417 went from Kjell to Lupe, and at the note "19.4" became "18.0". Here order 8412907 of customer 88213, Ana, goes through the shop, and at each border its words change in the same way.

![Slow motion in nine steps. Four contexts with three empty boxes each. Buying fills first, Goods puts three pieces aside, then Payments. After half a second Goods and Books go on. The next day the parcel leaves and the last words change](./figures/order.svg)
*Figure 11: One order, four records, and no moment at which all four use the same word for how far it is.*

| Time | Who | What's written down | What crosses the border |
|---|---|---|---|
| 0 ms | Buying | three things, 79.00 EUR, `open` | |
| 20 ms | Goods | 3 pieces, `reserved` | number, products and quantities |
| 40 ms | Payments | reference 8412907, 79.00 EUR, asking the bank | number, amount, currency |
| 200 ms | Payments | `authorized` | yes |
| 205 ms | Buying | `placed`, and the note in the same commit | |
| 0.5 s | Goods | 1,600 g, `to pack` | the note, for its address |
| 0.5 s | Books | 79.00 with tax, waiting | the note, for total, currency, customer, lines and time |
| next day, 09:10 | Goods | `left` | "parcel left" with number and time |
| 0.3 s later | Payments, Books, Buying | `captured` / 66.39 + 12.61 `booked` / `on its way` | "money taken" from Payments to Books. Books notes its time when it arrives |

- **40 ms** is 20 of Buying's own work and 20 for the question to Goods. The bank needs 160, and the commit 5.
- **`authorized` isn't `captured`.** First the bank promises the money, later the shop takes it. Both would be "paid" in a class with one status.
- **The four records agree later, not at once.** Between 205 ms and 0.5 s Goods holds three pieces for a number and doesn't know if anybody will pay. A screen that reads both has to be able to say "being prepared". If the message must not get lost when a program crashes, it's stored together with the order, see [Transactional Outbox](../../../distributed-systems/transaction-protocols/transactional-outbox/README.md).
- **The end of a reservation is a race.** If it ends after five seconds and the note "order placed" needs six, the shoes are sold a second time. So it has to live much longer than the bank's time limit and the delay of a message together. And if the note still comes too late, Goods tries to reserve again, and if nothing is left, the order is canceled and the bank's promise is given back. No money has been taken yet.
- **Nobody holds a lock on all four**, and the reservation is the reason. The rule "never promise more shoes than there are" must hold at every moment. It lives in *one* context, Goods, in one transaction there. Buying only gets a yes or no. If the bank then refuses, Buying tells Goods to let the pieces go, and in case that message never comes, a reservation ends by itself. If a rule can't be brought into one context like this, the border runs through the wrong place.

<a id="dd-12"></a>
## `DD-12` The Note, Byte by Byte
<!-- At the Border |  | One message, and what two translators take from it -->
This is Maré's delivery note as it crosses the border. Below it stands what the two receivers keep.

```text
$ python3 payload.py
{
  "type": "OrderPlaced",
  "placed_at": "2026-12-16T20:14:03Z",
  "customer": 88213,
  "currency": "EUR",
  "order": 8412907,
  "total_cents": 7900,
  "deliver_to": "Lindenstr. 12, Bremen",
  "lines": [{"product": 31007, "quantity": 1, "each_cents": 4900}, {"product": 88, "quantity": 2, "each_cents": 1500}]
}
Goods keeps: {"number": 8412907, "pieces": 3, "grams": 1600, "address": "Lindenstr. 12, Bremen"}
Books keeps: {"number": 8412907, "net_cents": 6639, "vat_cents": 1261}
note 268 bytes, parcel 76 bytes, entry 52 bytes
```

| Field | Goods | Books |
|---|---|---|
| `order` | becomes `number` | becomes `number` |
| `lines[].quantity` | 1 + 2 = 3 pieces | the same |
| `lines[].product` | looked up in *its own* list of weights: 900 + 2 × 290 + 120 = 1,600 g | the same |
| `total_cents` | not read | 7900 / 1.19 = 6639, the rest is tax: 1261 |
| `lines[].each_cents` | not read | needed as soon as products have different tax rates. The toy has one rate and skips it |
| `deliver_to` | the address on the box | not read. The country decides the tax rate, and the toy knows only one |

- **The weight isn't on the note.** Buying doesn't know it, and shouldn't. If Goods needs a new fact about products, it adds that to its own list.
- **A name has to answer what the reader can't ask.** `each_cents` says cents, and it says per piece. `total_cents` says cents, but gross or net? The name leaves that open. The next topic shows what it costs.
- **A note can arrive twice, or in the wrong order.** A sender that isn't sure sends again. So each receiver stores the pair `OrderPlaced`, 8412907 in the same transaction as its own change, and ignores the second one. That pair is enough only because an order is placed once. An order in two parcels sends "parcel left" twice, and both are true, so that note needs the parcel number as well. And if "parcel left" reaches Books before "order placed", Books keeps it until the other one is there. The translators of the toy leave this out.
- **The note is smaller than the model behind it.** Everything on it is a promise that Buying has to keep. A programmer who publishes the whole class "to be on the safe side" has published the form with 58 fields.
- The page [Event-Driven Architecture](../../distributed-styles/event-driven-architecture/README.md) shows a sister of this note in a standard envelope. Here it has `deliver_to` as well. That's the price of a full note: an address then lies wherever the messages are kept. The other way is a short note, after which Goods asks for the address.

This is the translator of Goods, whole:

```python
def parcel_from(note):                         # the translator, and it belongs to Goods
    grams = sum(GRAMS[line["product"]] * line["quantity"] for line in note["lines"])
    if grams == 0:
        return None                            # nothing to pack
    pieces = sum(line["quantity"] for line in note["lines"])
    return Parcel(note["order"], pieces, grams + CARTON, note["deliver_to"])
```

<a id="dd-13"></a>
## `DD-13` Loud and Silent Changes
<!-- At the Border |  | Which changes of a note are noticed, and which ones only the books show -->
An unanswered question on the form stops the sale, and everybody notices. The weight that meant something else passed through. Changes to a note come in the same two kinds.

| Change by the sender | What the receiver sees | Kind |
|---|---|---|
| a new field | nothing, if it ignores what it doesn't know | harmless |
| a field removed or renamed | an error at the first message, if the reader insists on the field. With a default it reads 0 | loud, or silent |
| a new value, `status: "part_shipped"` | depends on the last `else` in its code | often silent |
| **same name, new meaning**: gross becomes net, grams become pounds | a plausible number | silent |

So a translator insists: `note["total_cents"]`, and never "or else 0".

The last row is the expensive one. If `total_cents` becomes a net price from one day to the next, Books takes the tax out a second time. For order 8412907 it books 1,060 cents of tax instead of 1261. The type is right, the field is there, and each single entry looks normal.

![Three rows. A note with total_cents 7900 gives 6639 and 1261 of tax. A note with 6639, now without tax, gives 5579 and 1060, with no error. The example of Books turns red, because it wanted 1261 and got 1060](./figures/silent.svg)
*Figure 12: Nothing in the second row looks broken. Only an example that knows the right result notices it. Values from build/step4.py.*

A check of names and types (a *schema*) finds the field that's gone. It finds a new value only if it lists the allowed ones. To a new meaning it's blind. What helps is an **example with its result**: the receiver keeps one note and writes next to it what must come out, "7900 has to give 6639 and 1261". The sender runs that before each release. It's called a consumer-driven contract, because the consumer says what it relies on. [[4]](#r4) How to run such tests between many teams is on [Contract Tests](../../../engineering-craft/test-levels/contract-tests/README.md).

What it can't see is a meaning that no example touches. If only foreign orders become net and the example is a domestic one, the test stays green. So Books takes one example per rule: domestic, foreign, with a voucher, a gift card. The translator can also add up: 4900 + 2 × 1500 has to be 7900, and a total of 6639 fails at once. (Vouchers and shipping then have to be on the note, too.) The daily comparison with Payments finds entries that are lost or doubled. It does *not* find a new meaning, because Payments gets its amount from the same field.

And **never compute a published number back from a rounded one**. A pair of socks for 1500 has a net price of 1261, and 1261 × 1.19 gives 1501. Buying keeps the gross price that the customer agreed to, and stores net beside it.

If a meaning really has to change, it gets a new name. `net_cents` comes *beside* `total_cents`, the readers move, and the old field leaves at the end: [Expand & Contract](../../system-evolution/expand-contract/README.md).

<a id="dd-14"></a>
## `DD-14` A Real Order Class
<!-- At the Border | Measured | How many fields a big shop program puts on its order, and why it can live with them -->
Is a class with 58 fields made up? Odoo is an open-source program with which companies run sales, stock and bookkeeping. It consists of modules, and each may add fields to the classes of others. So its source code says exactly who wanted what. This counts the fields that its modules declare for one class, `sale.order`, in version 18.0 of the public repository. It looks only into the two files where they usually stand, `sale_order.py` and `sale.py`, so the real number is at least this high [[5]](#r5):

```text
$ python3 fields.py odoo
sale                      61   44%
sale_project              14   10%
sale_stock                12    9%
website_sale               8    6%
delivery                   7    5%
sale_loyalty               5    4%
sale_pdf_quote_builder     4    3%
sale_product_matrix        4    3%
14 more modules           25
at least 140 declarations in 22 modules, 79 of them not in the module sale
```

![Bars of the modules that declare fields for sale.order. sale has 61, sale_project 14, sale_stock 12, website_sale 8, delivery 7, sale_loyalty 5, two have 4, and 14 more modules have 25 together](./figures/odoo.svg)
*Figure 13: More than half of the declarations found come from modules other than the one that owns the order. A lower bound, counted by fields.py in two files per module of Odoo 18.0.*

The 58 fields of Maré are modest. How to read the number:

- It counts declarations in the files `sale_order.py` and `sale.py` of each module, without the country packages. One field, `expected_date`, is declared twice. A module that adds fields in another file is missing, so it's a lower bound.
- A company gets only the fields of the modules it installs, and some are computed when they're read, not stored.

**Does Odoo do it wrong?** Not for its purpose. It's sold to many small and middle-sized companies, and there one person may sell, pack and write the invoice. One order that shows everything is what they want to see. And the code isn't one lump: the warehouse's 12 fields stand in the warehouse's module. The price is paid by whoever changes `sale`, because at least 21 other modules hang on the same class. The design fits a product whose words are given by one vendor. It fits worse the more independent teams have to change those words.

<a id="dd-15"></a>
## `DD-15` Walls in a Database
<!-- At the Border |  | How PostgreSQL keeps Books out of Buying's tables and still gives it the total -->
Good manners last until the first evening on which something is urgent. Then somebody writes a query across the border, because the table is right there. In one database the wall can be real: each context gets a schema and a role, and what others may read is a **view**, a stored query that looks like a table.

```text
$ python3 pg.py
one table for all:
  ERROR:  null value in column "weight_g" of relation "orders" violates not-null constraint
Books reaches over the wall:
  ERROR:  permission denied for table orders
Books reads what Buying hands out:
   number  | total_cents
  ---------+-------------
   8412907 |        7900
   8412908 |        5000
what the view forbids Buying:
  ERROR:  cannot alter type of a column used by a view or rule
a view that asks for the rights of its reader:
  ERROR:  permission denied for table orders
```

The program does five things to a PostgreSQL 17:

1. **One table for all** has the leaked rule as `weight_g int NOT NULL`. The gift card is refused by the database, just as Lupe's sale was.
2. **Two schemas.** The role `books_app` may enter the drawer `buying` (`GRANT USAGE`), but it has no permission for the table in it. Both are needed. [[6]](#r6) The query across the border ends with an error on the first day and not in a review a year later.
3. **The view** `buying.placed_orders` has two columns and a permission. Then Buying renames its column from `total_cents` to `gross_cents`, and Books still reads `total_cents`. Books needs no permission for the table, because a view normally reads it with the rights of the view's *owner*. [[14]](#r14)
4. **The view holds Buying to its promise.** Buying can rename columns and add new ones. But PostgreSQL refuses to change the type of a column that the view reads. A new *meaning* passes through unnoticed, as in the topic before.
5. **One setting closes the door.** With `security_invoker` a view reads with the rights of whoever asks. [[14]](#r14) That's good for other uses, and here it makes the view useless.

These are the statements. The lines that end with an error are the last ones of parts 1, 2 and 5, and the `ALTER COLUMN` of part 4:

```sql
-- one table for all
CREATE TABLE orders (number bigint PRIMARY KEY, total_cents int NOT NULL, weight_g int NOT NULL);
INSERT INTO orders VALUES (8412908, 5000, NULL);
-- Books reaches over the wall
CREATE SCHEMA buying; CREATE SCHEMA books; CREATE ROLE books_app;
CREATE TABLE buying.orders (number bigint PRIMARY KEY, total_cents int NOT NULL);
INSERT INTO buying.orders VALUES (8412907, 7900), (8412908, 5000);
GRANT USAGE ON SCHEMA buying TO books_app;
SET ROLE books_app;
SELECT * FROM buying.orders;
-- Books reads what Buying hands out
RESET ROLE;
CREATE VIEW buying.placed_orders AS SELECT number, total_cents FROM buying.orders;
GRANT SELECT ON buying.placed_orders TO books_app;
ALTER TABLE buying.orders RENAME COLUMN total_cents TO gross_cents;
SET ROLE books_app;
SELECT * FROM buying.placed_orders ORDER BY number;
-- what the view forbids Buying
RESET ROLE;
ALTER TABLE buying.orders ALTER COLUMN gross_cents TYPE bigint;
-- a view that asks for the rights of its reader
ALTER VIEW buying.placed_orders SET (security_invoker = true);
SET ROLE books_app;
SELECT * FROM buying.placed_orders;
```

What this wall doesn't stop: a program that connects with the owner's role, a foreign key from one drawer into another, and a view that hands out all the columns. And both contexts still share one machine. A slow report of Books can take the disk away from Buying.

<a id="mb-16"></a>
## `MB-16` Out of the Big Class
<!-- Moving the Border | One group of fields at a time | How a context leaves a running program without a stop -->
Emil's farm changed to cards in one evening. A shop with a million orders a day can't stop for that, and it doesn't have to. A context leaves the big class one group of fields at a time. Maré starts with Goods, whose rule stopped the gift cards.

| Step | What's done | Way back |
|---:|---|---|
| 1 | a class `Parcel` with the 14 fields as a front. Behind it still lies the old table | delete the class |
| 2 | all callers use `Parcel`, nobody touches `order.weight_g` directly | give the calls back |
| 3 | a new table `goods.parcels`. Each change is written to both, in one transaction | stop writing the new one |
| 4 | copy the old rows, and lock each while it's copied, so that a change in between isn't overwritten | empty the new table |
| 5 | compare both, until no row differs for a week | |
| 6 | read from the new one, still write both | read the old one again |
| 7 | stop writing the old columns, later drop them | none, so wait with it |

Step 3 works in one transaction only while both tables lie in the *same* database. So the order is: first a border in the code, then in the tables, and a database of its own last, if at all. Going through old and new at the same time is the subject of [Strangler Fig](../../system-evolution/strangler-fig/README.md).

**How much is moved?** The class shrinks from 58 to 44 fields. More important is that of the 14 only `reserved_at`, `tracking_code` and `left_at` are still visible to others.

**When a line was wrong.** You notice it in daily work, and it can be counted over the last three months:

| Sign | Probably |
|---|---|
| most changes touch both contexts and have to be released together | they're one context, merge them |
| the note between them gets a new field each week | the line cuts through a rule |
| the translator only copies, field by field | one meaning, two names |
| one class is full of `if` for the kind of order | it's two contexts, cut there |

Merging is no defeat. In one program it's moving files back, and that's why the thin wall comes first.

<a id="mb-17"></a>
## `MB-17` Deleting Across a Border
<!-- Moving the Border |  | Why the customer may vanish in one context and has to stay in another -->
Ana closes her account and asks that her data be erased. In Buying that's right. But Mr. Adeyemi would never tear a page out of the book.

If the shop has one record of Ana for both purposes, the same name can't be erased for one and kept for the other. A `DELETE` either runs through to everything that hangs on the record (`ON DELETE CASCADE`), and the invoices are gone, or the invoices block it. The way out is a copy: the invoice has its own `bill_to`, and Buying erases or blanks its record. That's possible in one database as well. Contexts make it the normal case, because Books never relied on Buying's record.

Between contexts the delete becomes a message, `CustomerErased 88213`, and each one applies its own rule. These are the rules that Maré has set for itself, as an example. Only the one of Books leans on a law that's named below:

| Context | What it does | Why |
|---|---|---|
| Buying | erases account, baskets, addresses | Maré has no more use for them |
| Goods | erases the address when the parcel has arrived and Maré's time for returns is over | needs it until then |
| Payments | keeps the reference and the amount until Maré no longer expects a dispute | a customer can object to a payment |
| Books | keeps the invoice and the entry in the ledger, and erases each when its own time is up | the law |

European data protection law gives people a [right to erasure](../../../security/privacy/right-to-erasure/README.md), and names an exception where a legal obligation requires the data. [[7]](#r7) German tax law is one such obligation, and its period depends on the document: a company keeps its invoices for eight years [[15]](#r15), the books themselves for ten, and business letters for six. The time starts at the end of the calendar year, and it doesn't run out while the tax that the document matters for can still be assessed. [[8]](#r8) Other countries have their own periods, and which rule applies to which field is a question for a lawyer. The *structure* is what software has to provide: two contexts that can give two answers.

The trap lies in the message. A reader that was switched off for a week, or a table that somebody copied without telling anyone, still has the address. So each context confirms the erasure, and a list shows who hasn't.

<a id="rc-18"></a>
## `RC-18` Mars Climate Orbiter, 1999
<!-- Real Cases |  | A number that crossed a border without translation -->
**What people saw.** On September 23, 1999 a spacecraft of NASA fired its engine to go into orbit around Mars. It disappeared behind the planet 49 seconds earlier than predicted and was never heard from again. [[1]](#r1)

![The Mars Climate Orbiter in a test room. Two people in white suits reach up to it, a third stands above, and its round antenna is larger than any of them](./figures/orbiter-test.jpg)
*Figure 14: The Mars Climate Orbiter during sound tests before its launch. Photo: NASA, [Public domain](https://creativecommons.org/publicdomain/mark/1.0/), [source](https://commons.wikimedia.org/wiki/File:Mars_Climate_Orbiter_during_tests.jpg). Scaled down.*

**What happened inside.** On the way the craft regularly fired small thrusters to get rid of the spin that had built up in its wheels. After each firing, a program on the ground computed how hard the thrusters had pushed, and wrote it into a file. The navigation team read that file to compute the path.

```mermaid
flowchart LR
  A["Ground software<br/>SM_FORCES"] --> B["File AMD<br/>pound-force seconds"]
  B --> C["Navigation software<br/>expects newton seconds"]
  C --> D["Effect too small<br/>by a factor of 4.45"]
```
*Figure 15: Two contexts, one file, and one word, "impulse", in two units.*

**The cause.** One pound of force is 4.45 newtons. The file held pound-force seconds, and the readers took them for newton seconds. A push of 44.5 newton seconds stood there as 10, and was believed. Each error was small. But the firings came 10 to 14 times as often as the navigators had expected, and nine months of small errors add up.

| When | Event |
|---|---|
| December 1998 to April 1999 | after the launch the file isn't used yet because of format errors. The navigators work with emails about the firings |
| April | the files can be read. Within a week it's apparent that something in them is wrong |
| Spring and summer | doubts about the differences exist, and are only reported informally |
| September 8 to 15 | last correction of the course, computed for a lowest point of 226 km |
| The week before arrival | new estimates: 150 to 170 km |
| One hour before | as low as 110 km. 80 km is the lowest that the craft is considered to survive. An emergency maneuver to raise the path is talked about shortly before the arrival, and not carried out |
| September 23 | the signal is lost |
| September 27 to 29 | the navigators ask the engineers of the spacecraft about the differences, and on the 29th the factor 4.45 is found. Computed again, the lowest point was 57 km, 169 lower than planned |

![Bars of the lowest point above Mars. Planned 226 kilometers, a week before at least 150, one hour before 110, computed afterwards 57. A dashed line at 80 marks the lowest height that the craft could survive](./figures/orbiter.svg)
*Figure 16: Each new estimate was lower than the last, and only the final one lies below the line. Values from the investigation report. [[1]](#r1)*

**What makes this case so useful**: there *was* a contract. An interface document prescribed newton seconds. The program didn't follow it, and the report names that as the root cause. It also lists eight contributing causes, among them navigators who didn't know the craft well, poor communication between the teams, and the emergency maneuver that wasn't flown.

**What was recommended.** For the next craft, already on its way to Mars, the board recommended a check of the units everywhere and an audit of all data that passes between the two teams.

One rule of this page fits: an example with its result, run against the program that writes the file, would have been wrong by 4.45 on the first day ([Loud and Silent Changes](#dd-13)). A unit in the *name* of the value helps whoever writes it to notice. But it converts nothing, and here the right unit was already written down, in a document. On the farm it would be this: the two agree that the note gives the weight without the crate, Kjell writes 19.4 all the same, and Lupe trusts the agreement.

<a id="rc-19"></a>
## `RC-19` Shopify's Shop, 2020
<!-- Real Cases |  | How one setting left a class of more than 3,000 lines -->
**What people saw.** Shopify runs online stores for merchants. In March 2020 it described its class `Shop`: well over 3,000 lines, with a purpose that had become unclear. That made it an easy place to put new functions into. [[9]](#r9)

**What had happened.** When the company was small, `Shop` had a clearer meaning, a store on the platform. Then the company and its program grew. A measurement of the code pointed to the settings of the store as an especially disordered part. One example: Shopify also gives merchants cash advances and loans. While a merchant has one, certain functions of the store are locked. That was stored as a yes-or-no field, `locked_settings`, on the store itself. It's a rule of the *lender* on a card that belongs to everybody.

**What was changed.** The report walks through it in seven steps:

1. a class `SettingsToLock` in the component `Capital`, where the loans live
2. all callers use it and no longer `Shop`
3. a table of its own, `capital_shop_settings_locks`
4. write to both, inside a transaction
5. copy the old values, with a lock on each shop while it's copied
6. read from the new table
7. stop writing the old field and delete it

The report gives two reasons for small steps. The team expected to make some wrong assumptions about where a setting belongs, so each step had to be easy to take back. And Shopify had to keep running without a stop. How long the move took isn't said in the report.

| | Before | After |
|---|---|---|
| Where the yes or no lies | table `shops`, column `locked_settings` | table `capital_shop_settings_locks` |
| Whom a caller asks | `Shop` | `Capital::SettingsToLock` |
| Whose rule it is | everybody's, on the card of the store | that of the component for loans |

Loans and stores stayed in one program. The border is a line in the code, a thin wall as in [Module, Schema or Service](#bc-10). On the farm: a box on the form that only the bank ever filled in has moved to the bank's own card.

<a id="rc-20"></a>
## `RC-20` GitLab's List of Contexts, 2024
<!-- Real Cases |  | What it takes to write 71 borders into one file, and to have a program guard them -->
**What people saw.** GitLab is one large program for storing, testing and delivering code. By its own account the code had no clear domain structure until May 2024. Ideas that overlap lay under several names, `Abuse` and `Spam` for example, and code of one domain was scattered over many folders. [[10]](#r10)

**What was changed.** In May 2024 it defined its bounded contexts and began to enforce them. The list is a file in the repository. This is one entry, from version 19.5.1 [[11]](#r11):

```yaml
domains:
  Ci:
    description: Create and run CI/CD pipelines
    feature_categories:
      - continuous_integration
      - pipeline_composition
      - fleet_visibility
      - job_artifacts
      - pipeline_reports
      - code_testing
```

In that version the list has 71 domains, and two more names for technical code. A new class has to live under one of them. RuboCop, a program that checks code against rules, reports every other name at the top. The code that answers web requests and draws pages is exempt. Old workers in the wrong place stand on a list of exceptions until somebody moves them. [[12]](#r12) A word alone, `JobArtifact`, is called bad style in the guide, and `Ci::JobArtifact` good. So `MergeRequests::Diff` and `Notes::Diff` can both exist: the word "diff" has two meanings, and its first name says which one is meant. [[12]](#r12)

**The decision worth copying** is what they did *not* cut along. The written decision says that the code is organized around the structure of the product and not of the organization. [[13]](#r13) The guide forbids the names of teams and stages for contexts, because a feature can move to another team. It also lets one context have more than one group of experts, which is looser than the rule of one owner in [What Belongs to a Context](#bc-06). [[12]](#r12)

The file names the borders. It doesn't by itself stop one context from reading the tables of another, that's further work. On the farm: the four cards now have names on them, and a card without a name is handed back.

# Build your own
A shop with two contexts, then three, in about 115 lines. You need Python 3.9 or later and nothing else. Put all files into one folder, each under the name in the command below it: `step1.py`, `step2.py` and so on. The later steps import from `step2.py`.

<a id="by-21"></a>
## `BY-21` Four Steps to a Tested Border
<!-- Build Your Own |  | From the class that refuses a gift card to a border that stops a bad release -->
### Step 1: one class for everybody
Emil's form in 20 lines. Goods has asked for a rule, and it stands in the class that everybody uses.

```python
"""Step 1: one Order for everybody."""


class Order:
    def __init__(self, number, total_cents, weight_g):
        if not weight_g:                       # Goods asked for this rule
            raise ValueError("weight_g is empty")
        self.number = number
        self.total_cents = total_cents
        self.weight_g = weight_g


if __name__ == "__main__":
    for number, what, cents, grams in ((8412907, "shoe and 2 pairs of socks", 7900, 1600),
                                       (8412908, "gift card by mail", 5000, None)):
        try:
            Order(number, cents, grams)
            print(number, what + ": sold")
        except ValueError as error:
            print(number, what + ": NOT sold,", error)
```

```text
$ python3 step1.py
8412907 shoe and 2 pairs of socks: sold
8412908 gift card by mail: NOT sold, weight_g is empty
```

A correct sale is refused, by a rule that's correct as well. It's only in the wrong place.

### Step 2: two contexts and a note
Buying and Goods each get their own class. `placed` writes the note, `parcel_from` translates it.

```python
"""Step 2: each context has its own class, and a note goes from one to the other."""
from collections import namedtuple

# ---- Buying: an order is a promise to a customer
Order = namedtuple("Order", "number lines total_cents deliver_to")   # line = (product, quantity, cents each)


def placed(order):                             # the note that Buying hands out
    return {"order": order.number, "total_cents": order.total_cents, "deliver_to": order.deliver_to,
            "lines": [{"product": p, "quantity": q, "each_cents": c} for p, q, c in order.lines]}


# ---- Goods: an order is a box with a weight and an address
Parcel = namedtuple("Parcel", "number pieces grams address")
GRAMS = {31007: 900, 88: 290, 500: 0}          # shoe, socks, gift card: Goods weighs its own products
CARTON = 120


def parcel_from(note):                         # the translator, and it belongs to Goods
    grams = sum(GRAMS[line["product"]] * line["quantity"] for line in note["lines"])
    if grams == 0:
        return None                            # nothing to pack
    pieces = sum(line["quantity"] for line in note["lines"])
    return Parcel(note["order"], pieces, grams + CARTON, note["deliver_to"])


SHOE = Order(8412907, [(31007, 1, 4900), (88, 2, 1500)], 7900, "Lindenstr. 12, Bremen")
CARD = Order(8412908, [(500, 1, 5000)], 5000, None)

if __name__ == "__main__":
    for order in (SHOE, CARD):
        print("Buying:", order.number, "sold for", order.total_cents, "cents")
        print("Goods: ", parcel_from(placed(order)) or "nothing to pack")
```

```text
$ python3 step2.py
Buying: 8412907 sold for 7900 cents
Goods:  Parcel(number=8412907, pieces=3, grams=1600, address='Lindenstr. 12, Bremen')
Buying: 8412908 sold for 5000 cents
Goods:  nothing to pack
```

The rule about the weight now lives in Goods, and there "no weight" simply means "nothing to pack". An *unknown* product still stops with an error, because `GRAMS[...]` has no entry for it. That's on purpose: "weighs nothing" and "I don't know" are two different answers.

### Step 3: a test that belongs to the reader
Goods writes down one note and what has to come out of it. A test like this is called *green* if the result is the expected one, and *red* if not. A red test stops the release. Now Buying renames a field.

```python
"""Step 3: Goods writes down what it needs from the note, as a test that Buying runs before each release."""
import sys
from step2 import SHOE, Parcel, parcel_from, placed


def placed_new(order):                         # Buying tidies up its words
    note = placed(order)
    for line in note["lines"]:
        line["qty"] = line.pop("quantity")
    return note


def goods_test(make_note):
    want = Parcel(8412907, 3, 1600, "Lindenstr. 12, Bremen")
    try:
        got = parcel_from(make_note(SHOE))
    except KeyError as missing:
        return f"RED: Goods needs the field {missing}"
    return "green" if got == want else f"RED: wanted {want}, got {got}"


if __name__ == "__main__":
    print("note of today:  ", goods_test(placed))
    if "rename" in sys.argv:
        print("note after rename:", goods_test(placed_new))
        print("The release is stopped.")
```

```text
$ python3 step3.py rename
note of today:   green
note after rename: RED: Goods needs the field 'quantity'
The release is stopped.
```

`Order` and `Parcel` are made with `namedtuple`, Python's short way to write a class that has only fields.

Without the test Buying would have released, and Goods would have found out with the first real order.

### Step 4: a third context that doesn't translate
Books is in a hurry and reads `order.total_cents` straight out of Buying's class. Then Buying decides that this field is now without tax.

```python
"""Step 4: a third context. Books first reads Buying's class directly, then through a translator with a test."""
from collections import namedtuple
from step2 import SHOE, Order, placed

Entry = namedtuple("Entry", "number net_cents vat_cents")


def split(number, gross):                      # 19 % tax is inside the price
    net = round(gross / 1.19)
    return Entry(number, net, gross - net)


def entry_shortcut(order):                     # no border: Books trusts a word of Buying
    return split(order.number, order.total_cents)


def entry_from(note):                          # the translator, and it belongs to Books
    return split(note["order"], note["total_cents"])


def books_test(make_note):
    want, got = Entry(8412907, 6639, 1261), entry_from(make_note(SHOE))
    return "green" if got == want else f"RED: wanted {want.vat_cents} cents of tax, got {got.vat_cents}"


NewOrder = namedtuple("NewOrder", Order._fields + ("gross_cents",))      # Buying keeps the price that Ana agreed to


def placed_kept(order):                        # new inside, but the note says what it always said
    return {**placed(order), "total_cents": order.gross_cents, "net_cents": order.total_cents}


if __name__ == "__main__":
    print("before:            ", entry_shortcut(SHOE))
    SHOE = NewOrder(*SHOE._replace(total_cents=6639), 7900)     # from today total_cents is without tax
    print("after, shortcut:   ", entry_shortcut(SHOE), "<- wrong, and no error")
    print("after, old note:   ", books_test(placed))
    print("after, honest note:", books_test(placed_kept))
```

```text
$ python3 step4.py
before:             Entry(number=8412907, net_cents=6639, vat_cents=1261)
after, shortcut:    Entry(number=8412907, net_cents=5579, vat_cents=1060) <- wrong, and no error
after, old note:    RED: wanted 1261 cents of tax, got 1060
after, honest note: green
```

- **"after, shortcut"** is the silent failure. No exception, no missing field, and 2.01 euros too little tax on one order.
- **"after, old note"**: with a border but an unchanged note, the reader's test turns red *before* the release.
- **"after, honest note"**: Buying keeps its new inside, and its note still says what it always said. For that it has stored the old gross price, `gross_cents`. The new fact stands beside it under its own name.

<a id="by-22"></a>
## `BY-22` Break It
<!-- Build Your Own |  | Cause the error of the Mars Climate Orbiter with a parcel scale -->
Goods buys a new scale. It sends the weight, and nobody says in which unit.

```python
"""Break it: a number crosses the border without its unit. python3 break.py, and with the cure: python3 break.py unit"""
import sys
from step2 import GRAMS, SHOE, parcel_from, placed

TRUCK_KG = 1000
real_kg = parcel_from(placed(SHOE)).grams / 1000
note = {"order": 8412907, "weight": round(real_kg / 0.45359237, 2)}     # the scale's note. In what?

believed = note["weight"]                                                # Goods: "kilograms, of course"
if "unit" in sys.argv:
    note = {"order": 8412907, "weight_lb": note["weight"]}               # the name says it
    believed = round(note["weight_lb"] * 0.45359237, 2)                  # so the translator can turn it
parcels = int(TRUCK_KG / believed)
print(f"Goods believes {believed} kg, the parcel weighs {real_kg} kg")
print(f"truck 'full' after {parcels} parcels, and really carries {parcels * real_kg:.0f} of {TRUCK_KG} kg")


def doubt(kg, expected_kg):                                               # the translator doubts
    if not 0.8 < kg / expected_kg < 1.25:
        return f"refused: {kg} is {kg / expected_kg:.2f} times what our own list says"
    return f"accepted: {kg} kg"


print(doubt(believed, real_kg))
```

```text
$ python3 break.py
Goods believes 3.53 kg, the parcel weighs 1.6 kg
truck 'full' after 283 parcels, and really carries 453 of 1000 kg
refused: 3.53 is 2.21 times what our own list says
```

A parcel of 3.53 kilograms is nothing strange, so no single parcel raises an alarm. What's strange is the truck: it's full on paper and more than half empty on the road. On paper 1,000 / 3.53 = 283 whole parcels fit, and they really weigh 283 × 1.6 = 453 kg.

The last line shows a check that helps here. Goods knows from its own list what the parcel should weigh, compares, and refuses what's far away. It lets up to a quarter more or a fifth less pass, because cardboard and wrapping vary. It isn't perfect: the list knows only the products, and a scale that's wrong by 10 % passes.

**Now cure it.** With the word `unit` the note calls its field `weight_lb`, and the translator multiplies by 0.4536:

```text
$ python3 break.py unit
Goods believes 1.6 kg, the parcel weighs 1.6 kg
truck 'full' after 625 parcels, and really carries 1000 of 1000 kg
accepted: 1.6 kg
```

The check stays in place. It costs one line, and it also catches a scale that's broken.

<a id="by-23"></a>
## `BY-23` Exercises
<!-- Build Your Own |  | Four exercises, from a sum to a delete in two contexts -->
All answers are functions of one file, `answers.py`. It begins and ends with these lines, and the functions stand between them:

```python
"""Answers to the exercises: python3 answers.py 1 | 2 | 3 | 4"""
import re
import sys
from collections import defaultdict
from pathlib import Path

```

```python
if __name__ == "__main__":
    globals()["answer" + sys.argv[1]]()
```

**1. (easy)** A hospital has ten departments that all use the word "patient", and one common record. Each department brings three changes a week. How many questions a week, and how many pairs of departments are there?

<details><summary>Answer</summary>

```python
def answer1():
    for groups in (4, 6, 8, 10):
        print(groups, "groups:", groups * (groups - 1) // 2, "pairs,", 3 * groups * (groups - 1), "questions a week")
```

```text
$ python3 answers.py 1
4 groups: 6 pairs, 36 questions a week
6 groups: 15 pairs, 90 questions a week
8 groups: 28 pairs, 168 questions a week
10 groups: 45 pairs, 270 questions a week
```

Ten departments have 10 × 9 / 2 = 45 pairs. Each of the 30 changes needs nine answers: 270 questions a week. From four groups to ten the groups grow 2.5 times, and the questions 7.5 times.

</details>

**2. (medium)** Add a context Messages, which sends the mail "Order 8412907: 3 things for 79.00 EUR". Write its translator and its test. Which fields of the note does it need?

<details><summary>Answer</summary>

```python
def answer2():
    from step2 import SHOE, placed

    def mail_from(note):                       # Messages: an order is a sentence to a person
        pieces = sum(line["quantity"] for line in note["lines"])
        return f"Order {note['order']}: {pieces} things for {note['total_cents'] / 100:.2f} EUR"

    def messages_test(make_note):
        return "green" if mail_from(make_note(SHOE)) == "Order 8412907: 3 things for 79.00 EUR" else "RED"
    print(mail_from(placed(SHOE)))
    print("test:", messages_test(placed))
```

```text
$ python3 answers.py 2
Order 8412907: 3 things for 79.00 EUR
test: green
```

It needs `order`, `total_cents` and `quantity`. For a mail an order is a sentence, so the "model" is a string. Now `quantity` has two readers, and Buying learns that from the tests and not from a phone call.

</details>

**3. (medium)** These are 40 invented sentences from four departments. Read them and find words with more than one meaning. Then save them as `sentences.txt`, with a tab after the name of the department, and let a program list which other words stand near "order", "customer", "card" and "address" in each department.

<details><summary>The 40 sentences</summary>

```text
Buying	A customer changes the order until she clicks buy
Buying	An order without a customer is a basket
Buying	The order expires after 30 minutes without a click
Buying	A voucher lowers the price of the order
Buying	The customer gives the order a delivery address
Buying	The customer cancels the order with one click
Buying	A customer is somebody with a password
Buying	The price holds until the customer pays
Buying	We count orders per customer and campaign
Buying	An order can hold a gift card and a shoe
Payments	An order is an amount and a reference
Payments	The bank approves the amount for seven days
Payments	We take the amount when the parcel leaves
Payments	A customer is a card and a risk score
Payments	A canceled order releases the amount
Payments	The bank refuses one card in twenty
Payments	A refund never exceeds the amount
Payments	We ask the bank twice before we give up
Payments	The risk score decides if we ask for a code
Payments	An order can be paid with two cards
Goods	An order is a box with a weight
Goods	Two orders for one address share a box
Goods	The picker takes the order to the shelf
Goods	A heavy box goes to another carrier
Goods	A customer is an address with a doorbell
Goods	The order is finished when the carrier has the box
Goods	The shelf is empty although the screen says three
Goods	An order that comes back goes to the shelf
Goods	A gift card has no weight and no box
Goods	The carrier scans the box at the gate
Books	An order becomes an invoice when the parcel leaves
Books	An invoice is never deleted, only corrected
Books	The tax depends on the country of the address
Books	A customer is a debtor until the invoice is paid
Books	The order is finished when the invoice is paid
Books	The month is closed on the third working day
Books	An invoice keeps its address when the customer moves
Books	A gift card is a debt and not a sale
Books	The invoice number has no gaps
Books	We keep each invoice for eight years
```

</details>

<details><summary>Answer</summary>

```python
def answer3():
    skip = set("a an the is of and or no not with for when until never only each we to by at in per one two "
               "that it its she be can has goes after before without somebody if although between".split())
    near = defaultdict(lambda: defaultdict(set))
    for row in Path(__file__).with_name("sentences.txt").read_text().splitlines():
        team, sentence = row.split("\t")
        words = re.findall(r"[a-z]+", sentence.lower().replace("orders", "order"))
        for word in ("order", "customer", "card", "address"):
            if word in words:
                near[word][team] |= {w for w in words if w not in skip and w != word}
    for word, teams in near.items():
        print(f"{word}:")
        for team, others in teams.items():
            rest = set().union(*(o for t, o in teams.items() if t != team))
            print(f"  {team:9}{len(others & rest):2} of {len(others):2} companions shared, own: "
                  + ", ".join(sorted(others - rest)[:6]))
```

```text
$ python3 answers.py 3
order:
  Buying    1 of 21 companions shared, own: basket, buy, campaign, cancels, card, changes
  Payments  1 of  6 companions shared, own: amount, canceled, cards, reference, releases
  Goods     2 of 11 companions shared, own: back, box, carrier, comes, picker, share
  Books     2 of  6 companions shared, own: becomes, invoice, leaves, parcel
customer:
  Buying    1 of 16 companions shared, own: basket, buy, campaign, cancels, changes, click
  Payments  0 of  3 companions shared, own: card, risk, score
  Goods     1 of  2 companions shared, own: doorbell
  Books     1 of  6 companions shared, own: debtor, invoice, keeps, moves, paid
address:
  Buying    2 of  4 companions shared, own: delivery, gives
  Goods     2 of  5 companions shared, own: box, doorbell, share
  Books     1 of  8 companions shared, own: country, depends, invoice, keeps, moves, on
card:
  Buying    1 of  4 companions shared, own: hold, order, shoe
  Payments  0 of  6 companions shared, own: bank, customer, refuses, risk, score, twenty
  Goods     1 of  3 companions shared, own: box, weight
  Books     1 of  3 companions shared, own: debt, sale
```

"Order" is a promise, an amount, a box and an invoice. "Customer" is a login, a card with a risk score, an address with a doorbell and a debtor. "Card" is even two different things, a gift card and a bank card. And two sentences begin with "The order is finished when" and end differently.

**You found that by reading, not by the program.** It was told which words to look at, and few shared companions prove nothing: "address" means nearly the same everywhere, and in Books it shares only 1 of 8 as well. With forty sentences the list is a help for comparing them side by side, and no more.

</details>

**4. (hard)** Ana asks for the erasure of her data in 2026. Buying forgets her, and Books keeps invoice 5512 of the same year until the end of 2034, by the German rule of eight years. Write it so that the *same* message, sent again in 2035, removes the invoice.

<details><summary>Answer</summary>

```python
def answer4():
    customers = {88213: "Ana Reis"}                                          # Buying
    invoices = {5512: {"customer": 88213, "bill_to": "Ana Reis", "keep_until": 2034}}   # Books
    todo = [("CustomerErased", 88213, 2026), ("CustomerErased", 88213, 2035)]
    customers.pop(88213)
    for _, who, year in todo:                  # Books hears the same message and applies its own rule
        for number, row in list(invoices.items()):
            if row["customer"] == who and year > row["keep_until"]:
                del invoices[number]
        print(year, "Buying:", customers, " Books:", invoices)
```

```text
$ python3 answers.py 4
2026 Buying: {}  Books: {5512: {'customer': 88213, 'bill_to': 'Ana Reis', 'keep_until': 2034}}
2035 Buying: {}  Books: {}
```

Buying doesn't know Books's rule, and Books doesn't ask Buying. In real life nobody sends the message again after nine years. Books writes it down, and a small program that starts by itself each night looks for invoices whose time is up.

</details>

The other programs of this page: `python3 fields.py mare`, `questions` and `odoo` print the tables of Levels 2 and 3, `python3 payload.py` prints the note (it looks for the steps in a folder `build` next to it), and `python3 pg.py` builds the walls in a PostgreSQL 17 on your computer.

# Reference
The mistakes, the sums, the words and the sources, for looking things up.

<a id="rf-24"></a>
## `RF-24` What People Get Wrong
<!-- Reference |  | Seven sentences that sound right and lead to the wrong line -->
- **"A bounded context is a microservice."** It's an area of meaning. A service is one way to build its wall, and a module is another. Shopify and GitLab draw their borders inside one program.
- **"Duplicated data is always a mistake."** The address of the order and the address on the invoice are two facts. A mistake is a copy that should follow and has no message for it.
- **"We only need to agree on one definition of customer."** The definitions differ because the work differs. An agreement hides that, and the numbers show it later.
- **"One context per table."** A table is a noun. Meanings and rules draw the line, and most contexts have several tables.
- **"Contexts save communication."** They save questions about everything that doesn't cross. What does cross needs *more* care than before, as an explicit note with a test.
- **"The schema is checked, so the border is safe."** From April 1999 on the file of the Mars Climate Orbiter had the right format and could be read. The unit in it was wrong all the same.
- **"The contexts follow from the organization chart."** Often they look alike, but charts change more often than meanings. GitLab forbids team names for that reason.

<a id="rf-25"></a>
## `RF-25` Formulas
<!-- Reference |  | The sums of this page in one table -->
| Question | Formula | At Maré, with its set values |
|---|---|---|
| Pairs of groups | n × (n - 1) / 2 | 4 × 3 / 2 = 6 |
| Questions a week, one class | changes × (n - 1) | 12 × 3 = 36 |
| Questions a week, contexts | changes × readings across borders / fields | 12 × 16 / 58 = 3.3 |
| Share that a context needs | (own + read + number) / all | Goods: 17 / 58 = 29 % |
| Net from gross at 19 % | gross / 1.19 | 79.00 / 1.19 = 66.39 |

<a id="rf-26"></a>
## `RF-26` Glossary
<!-- Reference |  | Terms with an everyday image -->
| Term | Means | Image |
|---|---|---|
| **Bounded context** | the area in which each word of a model has one meaning | Kjell's work with Kjell's words |
| **Model** | the chosen facts and rules about a thing for one purpose | a card |
| **Ubiquitous language** | the words that everybody inside one context uses, in talk and in code | the slang of one workshop |
| **Polyseme** | one word with several related meanings | "weight", with or without the crate |
| **God class** | a class that knows and does too much | the form with 58 fields |
| **Published language** | a documented form in which a context hands out facts | the delivery note with its printed lines |
| **Anti-corruption layer** | a translator that keeps foreign words out of a model | Lupe taking off the wood |
| **Conformist** | a context that takes over the words of another | using the supplier's form because they won't change it |
| **Shared kernel** | a small model that two contexts own together | one scale for two stalls |
| **Consumer-driven contract** | examples from the reader that the sender has to meet | "for 19.4 with crate I expect 18.0" |

<a id="rf-27"></a>
## `RF-27` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | NASA, "Mars Climate Orbiter Mishap Investigation Board, Phase I Report", November 10, 1999 [link](https://llis.nasa.gov/llis_lib/pdf/1009464main1_0641-mr.pdf) | `read` |
| <a id="r2"></a>2 | Martin Fowler, "BoundedContext", 2014, with the quote of Eric Evans [link](https://martinfowler.com/bliki/BoundedContext.html) | `read` |
| <a id="r3"></a>3 | Eric Evans, "Domain-Driven Design Reference", 2015 [link](https://www.domainlanguage.com/wp-content/uploads/2016/05/DDD_Reference_2015-03.pdf) | `read` |
| <a id="r4"></a>4 | Ian Robinson, "Consumer-Driven Contracts: A Service Evolution Pattern", 2006 [link](https://martinfowler.com/articles/consumerDrivenContracts.html) | `read` |
| <a id="r5"></a>5 | Odoo 18.0, source code, `addons/*/models/sale_order.py` at commit 8712e3c, here the module sale_stock [link](https://raw.githubusercontent.com/odoo/odoo/8712e3cf59399722af026240e7c474eb2e36b629/addons/sale_stock/models/sale_order.py) | `read` |
| <a id="r6"></a>6 | PostgreSQL 17 documentation, "Schemas" [link](https://www.postgresql.org/docs/17/ddl-schemas.html) | `read` |
| <a id="r7"></a>7 | Regulation (EU) 2016/679 (GDPR), article 17 [link](https://gdpr-info.eu/art-17-gdpr/) | `read` |
| <a id="r8"></a>8 | Abgabenordnung (German tax code), § 147 [link](https://www.gesetze-im-internet.de/ao_1977/__147.html) | `read` |
| <a id="r9"></a>9 | Shopify Engineering, "Refactoring Legacy Code with the Strangler Fig Pattern", March 11, 2020 [link](https://shopify.engineering/refactoring-legacy-code-strangler-fig-pattern) | `read` |
| <a id="r10"></a>10 | GitLab Handbook, "Defining bounded contexts", version of June 12, 2026 [link](https://handbook.gitlab.com/handbook/engineering/architecture/design-documents/modular_monolith/bounded_contexts/) | `read` |
| <a id="r11"></a>11 | GitLab 19.5.1, `config/bounded_contexts.yml` [link](https://gitlab.com/gitlab-org/gitlab/-/raw/v19.5.1-ee/config/bounded_contexts.yml) | `read` |
| <a id="r12"></a>12 | GitLab Docs, "Software design guides" [link](https://docs.gitlab.com/development/software_design/) | `read` |
| <a id="r13"></a>13 | GitLab Handbook, "Modular Monolith ADR 002: Define bounded contexts" [link](https://handbook.gitlab.com/handbook/engineering/architecture/design-documents/modular_monolith/decisions/002_bounded_contexts_definition/) | `read` |
| <a id="r14"></a>14 | PostgreSQL 17 documentation, "CREATE VIEW" [link](https://www.postgresql.org/docs/17/sql-createview.html) | `read` |
| <a id="r15"></a>15 | Umsatzsteuergesetz (German VAT act), § 14b, how long invoices are kept [link](https://www.gesetze-im-internet.de/ustg_1980/__14b.html) | `read` |
