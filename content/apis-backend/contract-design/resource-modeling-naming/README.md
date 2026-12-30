<!-- ENG-14.31 | deep | M -->
# Resource Modeling & Naming
`ENG-14.31` [Backend & APIs](../../README.md) › API Contracts › Contract Design · about 64 minutes

Resource modeling decides which things a program shows to the programs of others, and naming decides what they're called. Both sound small. But a name that other people have copied into their own programs can't be taken back, and neither can a number or a "there's only ever one of these". After this page you can cut a model that survives its first ten years, choose ids that give nothing away, find the field that will break first, and add a second payment to an order without breaking the programs of 2016.

**Needs**: [REST](../../request-response-styles/rest/README.md). **Leads to**: [Pagination](../pagination/README.md), [Backward Compatibility](../backward-compatibility/README.md), [Money & Precision](../../correctness-patterns/money-precision/README.md), [Ubiquitous Language](../../../system-design/domain-driven-design/ubiquitous-language/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <tr><td colspan="4" align="left"><b>Level 1: The idea</b> · You've never heard of it · about 11 minutes</td></tr>
    <!-- The Idea -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>The Idea</h3>
    <h8>A scene</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Plan for a New Quarter</a></td><td>Why three people argue for a whole evening about the name of a street</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Bakery Lane Without a Bakery</a></td><td>How a friendly name sends the ambulance to the wrong end of the village</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Numbers That Tell Too Much</a></td><td>What a stranger learns from the number on the newest house</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">One Bell for Each House</a></td><td>How a form with one line loses a whole family, and nobody notices</td></tr>
    <tr><td nowrap><code>ID-05</code></td><td><a href="#id-05">From the Village to a Web Shop</a></td><td>Which part of a program is the street, the house number, the bell and the address book</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 16 minutes</td></tr>
    <!-- Resource Structure -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Resource Structure</h3>
    <h8>Which things</h8></td>
    <td nowrap><code>RS-06</code></td><td><a href="#rs-06">Tables vs Resources</a></td><td>Why a public order isn't the orders table</td></tr>
    <tr><td nowrap><code>RS-07</code></td><td><a href="#rs-07">Hidden Nouns in Actions</a></td><td>How to find the missing thing behind /doPayment</td></tr>
    <tr><td nowrap><code>RS-08</code></td><td><a href="#rs-08">Nested vs Flat Resources</a></td><td>When /orders/{id}/items is right, and when it should have been /items</td></tr>
    <tr><td nowrap><code>RS-09</code></td><td><a href="#rs-09">Status & Life Cycle</a></td><td>How a status, its allowed steps and its times fit together</td></tr>
    <!-- Naming -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Naming</h3>
    <h8>What they're called</h8></td>
    <td nowrap><code>NA-10</code></td><td><a href="#na-10">Public Identifiers</a></td><td>What goes into an id, and what must stay out</td></tr>
    <tr><td nowrap><code>NA-11</code></td><td><a href="#na-11">Field Names</a></td><td>Units, times, yes-or-no and money that nobody can misread</td></tr>
    <tr><td nowrap><code>NA-12</code></td><td><a href="#na-12">One or Many</a></td><td>The one question that would have saved payment_id</td></tr>
    <tr><td nowrap><code>NA-13</code></td><td><a href="#na-13">Style Guides & Design Review</a></td><td>What Google, Zalando and Microsoft decided, and 12 questions before you publish</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 25 minutes</td></tr>
    <!-- Changes in Slow Motion -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Changes in Slow Motion</h3>
    <h8>The second bell</h8></td>
    <td nowrap><code>SM-14</code></td><td><a href="#sm-14">One Payment Becomes Two</a></td><td>What a program from 2016 sees when an order gets a second payment</td></tr>
    <tr><td nowrap><code>SM-15</code></td><td><a href="#sm-15">Meaning of the Old Field</a></td><td>First, last, null or removed: which one does the least harm</td></tr>
    <tr><td nowrap><code>SM-16</code></td><td><a href="#sm-16">Field Renaming</a></td><td>How to add the right name without removing the wrong one</td></tr>
    <!-- Ids at Work -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Ids at Work</h3>
    <h8>What real ones look like</h8></td>
    <td nowrap><code>WP-17</code></td><td><a href="#wp-17">Real Objects on the Wire</a></td><td>What the names and ids of Stripe and GitHub tell, and one id taken apart</td></tr>
    <tr><td nowrap><code>CT-18</code></td><td><a href="#ct-18">Id Collisions</a></td><td>How long a random id has to be, computed and tried out</td></tr>
    <tr><td nowrap><code>CT-19</code></td><td><a href="#ct-19">Counting Ids from Outside</a></td><td>What two orders a week apart give away, and what five photos of parcels do</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>It happened</h8></td>
    <td nowrap><code>RC-20</code></td><td><a href="#rc-20">Stripe Invoices, March 2025</a></td><td>How a company with careful names met its own payment_id</td></tr>
    <tr><td nowrap><code>RC-21</code></td><td><a href="#rc-21">Stripe Payments, 2011 to 2020</a></td><td>Why a noun that fits credit cards doesn't fit the rest of the world</td></tr>
    <tr><td nowrap><code>RC-22</code></td><td><a href="#rc-22">Tank Production, 1940 to 1945</a></td><td>How numbers on gearboxes and wheels told more than spies</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 9 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>A shop that keeps its promises</h8></td>
    <td nowrap><code>BY-23</code></td><td><a href="#by-23">Row, Resource & Status</a></td><td>An order inside, an order outside, and a status that can't go back</td></tr>
    <tr><td nowrap><code>BY-24</code></td><td><a href="#by-24">Payments Beside payment_id</a></td><td>The second bell, with a sum that can't be exceeded</td></tr>
    <tr><td nowrap><code>BY-25</code></td><td><a href="#by-25">Name Checker</a></td><td>A program that finds five bad names in an example answer</td></tr>
    <tr><td nowrap><code>BY-26</code></td><td><a href="#by-26">Break It: Orders Numbered From 1</a></td><td>Count the neighbors' orders, then read them</td></tr>
    <tr><td nowrap><code>BY-27</code></td><td><a href="#by-27">Exercises</a></td><td>Four tasks from easy to hard, with answers</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 3 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>To look up</h8></td>
    <td nowrap><code>RF-28</code></td><td><a href="#rf-28">Common Mistakes</a></td><td>What people believe about names and ids, and why it isn't so</td></tr>
    <tr><td nowrap><code>RF-29</code></td><td><a href="#rf-29">Formulas & Glossary</a></td><td>Collisions, guesses, counters, and each term with its picture from the village</td></tr>
    <tr><td nowrap><code>RF-30</code></td><td><a href="#rf-30">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A new quarter at the edge of a village. No computer needed.

<a id="id-01"></a>
## `ID-01` Plan for a New Quarter
<!-- The Idea | A scene | Why three people argue for a whole evening about the name of a street -->
Twelve houses are being built at the edge of a village, and the new street has no name yet. One evening three people sit over the plan.

![A row of letterboxes on posts beside a desert road, next to a stop sign](./figures/letterboxes.jpg)
*Figure 1: Letterboxes at Ocotillo Wells in California. A household is found by what stands on its box. Photo: Tuxyso, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0), [source](https://commons.wikimedia.org/wiki/File:Letterboxes_Ocotillo_Wells_2013_Crop.jpg). Scaled down.*

- **Mr. Haugen**, from the village council, wants *Bakery Lane*. The bakery is there, and everybody knows it.
- **Tove** carries the mail. She asks what happens when the bakery moves.
- **Nuria** measured the land. She would simply take the numbers from her own files. The first plot is 0417-B.

![Mr. Haugen, Tove and Nuria around a table with the plan. He says Bakery Lane, because the bakery is there. Tove asks what happens when it moves. Nuria offers her plot number 0417-B](./figures/plan.svg)
*Figure 2: Three ideas, and each is good for the person who has it.*

Nuria's number has a problem that only she can see. When two plots are joined, or one is split, her office gives out new numbers. That's right for her files. For the people who live there it would mean a new address because of a line on a map.

Tonight they can still choose anything. A month later the street's name stands on 400 letterheads, on the ambulance's map, and in the address book of Aunt Olga in Canada. Nobody has a list of all these places. So the evening is worth it: **a name is free until the first person writes it down.**

<a id="id-02"></a>
## `ID-02` Bakery Lane Without a Bakery
<!-- The Idea |  | How a friendly name sends the ambulance to the wrong end of the village -->
Mr. Haugen wins. The street is called Bakery Lane, and for two years everybody is happy with it.

![Four pictures. The street plan says Bakery Lane in all four. In spring 2016 Mr. Haugen is pleased. Two years later the baker says that the bakery is in Mill Street now. On a winter night a new ambulance driver goes to the bakery. The next day Tove asks about the 400 letterheads](./figures/bakery.svg)
*Figure 3: The name was true when it was given. Nobody lied, and still it leads to the wrong place.*

The name did two jobs. It told this street from all others, and it also *claimed* something: here's the bakery. The first job lasts forever. The claim ended with the bakery.

So Tove's rule for the next street is this: **a name only has to be different, and what it says must stay true.** Larch Lane claims nothing that can move away.

![Three pictures. Tove suggests Larch Lane to Mr. Haugen for the next street. If the bakery moves, a driver still finds Larch Lane on the map. In the old street two signs hang, Birch Lane and formerly Bakery Lane](./figures/larch.svg)
*Figure 4: For a new street, a name that can't become false. For the old one, a second sign, and the first one stays.*

The second cure matters too, because Bakery Lane exists already. It may get a better name, Birch Lane. But taking the old sign down would help nobody: every letter with the old name would come back. So both signs hang there, for as long as such letters arrive.

<a id="id-03"></a>
## `ID-03` Numbers That Tell Too Much
<!-- The Idea |  | What a stranger learns from the number on the newest house -->
Now the house numbers. The simplest way is to count: the first house that's finished gets number 1, the next one number 2.

![One street with its twelve houses, three times. Above, the numbers follow the order of building: 1, 8, 3, 11, 5, 12 and so on. In the middle they run from 1 to 12 along the street. Below, each house has a random number such as 583, 207 or 914](./figures/numbers.svg)
*Figure 5: The same twelve houses. The first two ways give away how many there are. Only the third keeps it secret, and it makes Tove's work harder.*

Two things go wrong. Tove finds number 3 between 8 and 11. And there's a man from another building company, who walks through the street on the first day of each month. On the first of May the newest house has the number 5, on the first of June 12. Now he knows that seven houses were finished in May. Nobody told him. He only read two doors.

**A number that counts tells everybody how many there are.** For houses that's no secret, and Tove needs numbers in a row. For the orders of a shop it is one. So a shop pulls its numbers out of a hat, like the last row of the picture.

<a id="id-04"></a>
## `ID-04` One Bell for Each House
<!-- The Idea |  | How a form with one line loses a whole family, and nobody notices -->
The village keeps a list of bells: for each house, the family that lives there. In 2016 that's one line for each house, and it's true for all twelve.

![Four pictures. In 2016 the list has one line for number 7, Sand. Ten years later the Okoros move in upstairs, and the line is taken. Mr. Haugen collects 10 euros from each family, goes by the list and ticks off number 7. In the evening he has 120 euros from 12 families, and 13 live there](./figures/bell.svg)
*Figure 6: Nobody made a mistake that day. The form can't hold a second family, so nobody misses it.*

Look at the last picture. Mr. Haugen has 12 × 10 = 120 euros, and the list agrees with him. The missing 10 euros don't show up as a mistake, because the list has no place where they could be missing.

What can the village do? Writing "Okoro" over "Sand" only moves the problem to the Sands. Taking the bells away would confuse everybody who has used them for ten years. Tove does something else:

![The door of number 7. The old bell stays and still says Sand. Beside it hangs a list with two lines, Sand and Okoro. Mr. Haugen now counts 13 families and 130 euros](./figures/list.svg)
*Figure 7: The old bell keeps its old meaning. The whole truth stands beside it, in a list that can grow.*

The old bell helps those who came for the Sands. But whoever has to reach *everybody* in the house must learn to read the list. Until somebody has told Mr. Haugen, the next round goes wrong again, second list or not.

<a id="id-05"></a>
## `ID-05` From the Village to a Web Shop
<!-- The Idea |  | Which part of a program is the street, the house number, the bell and the address book -->
Many web shops don't build everything themselves. The part that keeps orders and payments often belongs to another company, and the shop's own programs talk to it. A bookkeeping program asks for each order: what was sold, and how was it paid? To ask, it has to use the names that the other company chose. Those names now stand in the text of the bookkeeping program, just as the street stands in Olga's address book.

The story of number 7 happens there too. The answer to "how was it paid?" has one line, *payment*, because in 2016 each order was paid once. Today a customer pays 129.90 euros with a gift card, 50.00, and a bank card, 79.90. The other company has added a list. But the old bookkeeping program knows only the one line, and writes down 50.00.

![One order has a line called payment with the gift card, 50.00, and a list called all payments with 50.00 and 79.90. The bookkeeping program from 2016 reads the one line and writes down 50.00. The one from 2026 reads the list and writes down 129.90](./figures/copies.svg)
*Figure 8: The bell and the list beside it. The company can change what stands on the left. It can't change the programs on the right.*

| Word | In the village | In plain words |
|---|---|---|
| **API** | the street plan with its rules | the part of a program that's meant for the programs of others |
| **Resource** | a house | a thing that has an address of its own, such as one order |
| **Collection** | the street | all things of one kind, such as all orders |
| **Public id** | the house number | the name of one single thing. It never changes and is never given out twice |
| **Internal key** | Nuria's plot number 0417-B | the number that a company uses in its own files |
| **Field** | one line of the form | a named place for one piece of information |
| **Field for one** | the bell with one name | a field that holds exactly one thing, such as *the* payment |
| **List** | the list beside the bell | a field with room for none, one or many |
| **Client** | Olga, the ambulance, Mr. Haugen with his list | a program of somebody else that uses your names |

**Where the picture stops being true.** Tove needs numbers in a row, because she walks along the street. A computer finds any number at once, so its ids don't have to be in order. They can be drawn at random, like the numbers of a lottery, and then nobody can count them. The driver can stop and ask somebody. A program can't: it does what its author wrote years ago, a thousand times a day. And a village has one street plan, while a program can show an old plan to old clients and a new one to new ones, for as long as somebody looks after both.

**Where you've met it.** An invoice with the number 000012 tells you that the company is young. A form that insists on exactly one phone number, or one family name, was made by somebody who thought "there's only ever one". And the little picture of a floppy disk still means "save" to people who have never held one.

**In one breath**: a name that you give to others is copied into places that you can't reach, so you can add to it later but not take it back. That's why a good name claims nothing that can change, a good number gives nothing away, and wherever a second one could come some day, there's a list from the start. If you got it wrong, put the right one beside it, leave the old one hanging, and tell those who count by the old one *before* the second case arrives.

How does a team find the right things and names before anybody has copied them?

# Level 2: How it works
The village grows: instead of Olga and the ambulance, 12,000 programs of other companies have copied the names.

A program sends a question over the internet and gets an answer. The one that asks is the **client**, the one that answers is the **server**. The answer is text in a fixed form:

```text
GET /v1/orders/ord_7Q2M9KX4               the question: show me this order
200 OK                                    the answer: here it is
{"id": "ord_7Q2M9KX4", "status": "paid", "currency": "EUR", "total": 12990}
```

![Three client programs, bookkeeping, a parcel program and 11,998 others, send a GET to Orchard's server. The server reads rows from a database and makes a resource of them](./figures/parts.svg)
*Figure 9: The bookkeeping program is Mr. Haugen with his list. It never sees the database, only what the server makes of it.*

1. The client sends `GET` with the address of the order.
2. The server checks who asks, and reads the rows of this order from its database, the program that keeps all data for good.
3. It makes a **resource** of them: the names that are meant for others, and nothing else.
4. The answer goes back: 200, and the resource as text. The client looks for the names that its author copied years ago.

| Word | Meaning |
|---|---|
| **JSON** | the form of the answer: names in quotation marks, a colon, and the value |
| **Request** | one question. `GET` reads, `POST` hands something in |
| **Status code** | a number that sums up the answer: 200 done, 201 created, 404 not found, 409 doesn't fit the present state, 422 the content makes no sense |
| **URL, path** | the address of a resource, such as `/v1/orders/ord_7Q2M9KX4` |
| **Table, row, column** | how a database keeps things: a table for all orders, a row for one order, a column for one piece of information |
| **Enum** | a field that takes only values from a fixed list, such as `paid` or `canceled` |
| **`null`** | "there's a field, and it has no value" |
| **Random id** | an id made of characters drawn at random, so that nobody can count or guess the next one. It isn't a permission: who may read is asked separately |
| **UUID** | a random id in a form that all the world shares: 36 characters such as `7f3c1e52-9a4b-4d0e-8c71-2b6f5e90a1d3` |
| **snake_case, camelCase** | two ways to write a name of two words without a space: `created_at` or `createdAt` |
| **UTC** | the world's common clock. A `Z` at the end of a time means UTC |
| **Integration** | a client that another company has built and runs |
| **Breaking change** | a change after which a client that worked no longer does |

## Reference model
Orchard, a fictional API for online shops, host `api.orchard.example`. The same shop system carries the pages [REST](../../request-response-styles/rest/README.md) and [Idempotency](../../correctness-patterns/idempotency/README.md).

| Parameter | Value | Origin |
|---|---|---|
| First published | March 2016, and a client from that month still calls | set |
| Integrations | 12,000 | set |
| New orders | 2,000,000 a day over all shops | set |
| Ids | a prefix and 8 random characters out of 32, such as `ord_7Q2M9KX4` | set |
| The example order | 129.90 EUR: two mugs, a teapot and a tin of tea | set |
| The order in Level 3 | also 129.90 EUR, paid with 50.00 and 79.90 | set, 50.00 + 79.90 = 129.90 calc |
| Quantity at which it fails | the second payment of one order | set |
| Orders paid in parts | 2 of 100 = 40,000 a day | set, calc |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude. Amounts are whole cents: `12990` means 129.90 ([Money & Precision](../../correctness-patterns/money-precision/README.md)).

```mermaid
erDiagram
  CUSTOMER ||--o{ ORDER : places
  ORDER ||--|{ ITEM : contains
  PRODUCT ||--o{ ITEM : "is in"
  ORDER ||--o{ PAYMENT : "is paid by"
  PAYMENT ||--o{ REFUND : "is returned by"
```
*Figure 10: The six nouns of Orchard. The fork at the end of a line means "many". The one between order and payment was missing in 2016.*

From the wish to the published name, a model takes this way:

1. Write down in plain sentences what the business does.
2. Find the nouns, also those that hide in verbs.
3. For each noun: does it have an address of its own, or is it part of something?
4. For each pair: can there ever be two?
5. For each noun: which states does it have, and which steps between them?
6. Only now the names, the ids and the paths.
7. A review by somebody who has to write a client.

<a id="rs-06"></a>
## `RS-06` Tables vs Resources
<!-- Resource Structure | Which things | Why a public order isn't the orders table -->
The village's files and the sign at the street serve different people, and so do a table and a resource. A table is cut for the program that stores: small pieces, no repetition, columns for its own needs. A resource is cut for the program that asks: everything that belongs together, in one answer, and nothing that isn't its business.

![On the left a row of the table orders with row_id, public_id, status, total_cents, fraud_score and shelf. On the right the resource with id, status, total, currency, items and payments. Only three columns have an arrow to the resource](./figures/row-resource.svg)
*Figure 11: Three columns go out, three stay inside. Currency, items and payments come from other places.*

| Difference | Row | Resource |
|---|---|---|
| Key | `row_id` 4118, counts up | `ord_7Q2M9KX4`, random |
| Items | rows of another table | inside the order, because nobody asks for them alone |
| `fraud_score`, `shelf` | needed | left out. Once published they'd have to be explained and kept |
| Change | any day, with one's own programs | only by adding |

The shortcut is to send each row as it is, and many tools offer it. Then a colleague adds the column `margin_cents`, and from that evening each shop's margin is on the internet. So the translation between the two is written by hand, field by field, as in [step 1](#by-23). It costs one line for each field and is the only place where inside and outside are allowed to differ.

What a noun means, and where one meaning ends and the next begins, is a subject of its own: [Bounded Contexts](../../../system-design/domain-driven-design/bounded-contexts/README.md).

Values are **set**.

<a id="rs-07"></a>
## `RS-07` Hidden Nouns in Actions
<!-- Resource Structure |  | How to find the missing thing behind /doPayment -->
People describe a business with verbs: a customer pays, a shop gives money back, a parcel goes out. The first draft of an API then has `/doPayment` and `/giveMoneyBack`. Often a noun hides in the verb. You find it with four questions.

| Ask about "give money back" | Answer | So |
|---|---|---|
| Can it happen twice for the same thing? | yes, first the cup, a week later the teapot | it needs an id for each time |
| Does it take time, or can it fail? | yes, the bank can refuse | it needs a status |
| Will somebody ask about it later? | yes, the tax office | it needs an address |
| Does it have values of its own? | yes, an amount and a reason | it needs fields |

One "yes" is enough. The noun is **refund**, and `POST /v1/refunds` creates one. In the same way "sends" becomes a shipment, "cancels a subscription at the end of the month" becomes a cancellation with a date, and "allows" becomes a permission.

If all four answers are "no", let it be an action. `POST /v1/payments/pay_3K8D2WQ7/capture` tells the bank to really take money that it had only set aside for the shop. This step is called *capture*. It happens at most once, and the payment itself knows about it. How both forms look on the wire is in [REST](../../request-response-styles/rest/README.md).

Zalando, a fashion shop with a public rule book for its teams, puts it like this: keep URLs free of verbs, and avoid actions, "think about resources". [[13]](#r13)

<a id="rs-08"></a>
## `RS-08` Nested vs Flat Resources
<!-- Resource Structure |  | When /orders/{id}/items is right, and when it should have been /items -->
An address can contain another one, as "flat 2, house 7, Larch Lane" does. That's good as long as flat 2 can't move to another house.

| Path | Good if | Trouble when |
|---|---|---|
| `/v1/orders/ord_7Q2M9KX4/items` | an item never exists without its order | somebody wants all items of a product over all orders |
| `/v1/payments/pay_3K8D2WQ7` | a payment is asked for alone, by its own id | a client wants the payments of one order. Then a filter helps, a condition after a question mark: `/v1/payments?order=ord_7Q2M9KX4` |
| `/v1/customers/cus_51/orders/ord_7Q2M9KX4` | never, for an order | two customer accounts are joined, and each stored address is wrong |

**The rule**: nest only what lives and dies with its parent, and only one level deep if you can. Everything else is flat, has its own id and names its parent in a field. Zalando's rules allow at most three levels, and they give the same reason for nesting: sub-resources are for things whose life is tied to the main one. [[13]](#r13)

**What it costs when you nest too much**: a client that knows only `pay_3K8D2WQ7`, from a bank statement for example, can't build the address. It would need the order first.

**Plural or singular, dash or underscore?** These debates take the longest and matter the least. Google, Zalando and Microsoft all write collections in the plural [[10]](#r10)[[13]](#r13)[[14]](#r14). Take that, write it down, and spend the hour on the next two topics.

<a id="rs-09"></a>
## `RS-09` Status & Life Cycle
<!-- Resource Structure |  | How a status, its allowed steps and its times fit together -->
A house is planned, built, lived in, torn down. An order has such a life too, and one field says where it stands. The names of the states are read by programs that make decisions with them: ship the parcel or wait?

```mermaid
stateDiagram-v2
  direction LR
  [*] --> open
  open --> partially_paid: first part
  open --> paid: whole amount
  partially_paid --> paid: last part
  open --> canceled
  partially_paid --> canceled: after a refund
```
*Figure 12: The life of an order. `partially_paid` came in 2026. A step that has no arrow is refused with 409.*

In [REST](../../request-response-styles/rest/README.md) the same shop's orders begin with `authorized`. Both are right. There the card is checked together with the order, so the money is already set aside when the order appears. Here the order comes first and the money later, in parts, and `authorized` would claim something that hasn't happened. An API that allows both needs both words.

- **One field, not five.** With `is_paid`, `is_canceled` and `is_open` a client can meet an order that's paid, canceled and open at once: three yes-or-no fields have 2 × 2 × 2 = 8 combinations (**calc**), and most of them mean nothing.
- **Times beside it.** `status` says what's true now, `paid_at` and `canceled_at` say since when.
- **Only the server moves it.** A client asks for a payment or a cancellation. It never writes `"status": "paid"`.
- **Say from the first day that values will be added.** Google's rules don't count a new state as a breaking change, and in the same paragraph they warn that it can break clients: whoever writes "if ACTIVE, else deleted" is wrong as soon as a third state comes [[12]](#r12). Microsoft calls such a field an extensible enum: its list is only partial, and clients should treat the values as plain text [[14]](#r14). What clients do with a value that they've never seen is the subject of [Backward Compatibility](../backward-compatibility/README.md).

<a id="na-10"></a>
## `NA-10` Public Identifiers
<!-- Naming | What they're called | What goes into an id, and what must stay out -->
An id is the house number of a thing. It will stand in databases, e-mails and on paper, so it has to stay right when everything around the thing changes.

| Kind | Example | What's good | What goes wrong |
|---|---|---|---|
| Counted | `4118` | short, easy to read out | everybody can count your sales, and try 4117 |
| Speaking | `ana.sand@example.com` | needs no table | people change their name and address |
| UUID, version 4 | `7f3c1e52-9a4b-4d0e-...`, nearly all of it random | so long that any server can draw one alone | long, and nobody sees what it's an id of |
| UUID, version 7 | the same length, begins with the time | new ones land side by side in the database | tells everybody when the thing was created, to the millisecond [[15]](#r15) |
| Prefix and random | `ord_7Q2M9KX4` | a person and a program see at once that it's an order | the length has to be chosen: [Id Collisions](#ct-18) |

- **The prefix finds mistakes.** Whoever puts `cus_51` where an order belongs gets a clear message instead of "not found". GitHub gave its secret tokens prefixes such as `ghp_` in 2021, so that they can be recognized when somebody publishes one by accident. [[19]](#r19)
- **Leave out what looks alike.** Orchard's 32 characters are the digits and the capital letters without I, L, O and U. Nobody has to ask on the phone whether it's a zero.
- **It's text, also if it looks like a number.** Google's rules demand it for every id field [[10]](#r10). There's a hard reason: JavaScript, the programming language of web pages, keeps whole numbers exact only up to about 16 digits (2⁵³). The id 9007199254740993 arrives as 9007199254740992, somebody else's, and no error appears. And clients get told: don't take it apart, don't rely on its length.
- **An id isn't a key to the door.** Whoever knows an id mustn't get in just because of that. The standard for UUIDs says it too, and forbids using them as something "whose mere possession grants access" [[15]](#r15). Each request still asks whether this client may see this order: [Broken Access Control](../../../security/web-vulnerabilities/broken-access-control/README.md).

How many servers draw ids without asking each other is in [Unique ID Generation](../../../distributed-systems/coordination-services/unique-id-generation/README.md).

<a id="na-11"></a>
## `NA-11` Field Names
<!-- Naming |  | Units, times, yes-or-no and money that nobody can misread -->
A field name is a question on a form, and nobody stands beside the reader to explain it. The test: would somebody who sees only this one line do the right thing?

| Instead of | Better | What went wrong |
|---|---|---|
| `"delivery_time": 3` | `"delivery_days": 3` | three hours? three days? |
| `"weight": 950` | `"weight_g": 950` | grams in Oslo, ounces in Ohio |
| `"created": 1457947613` | `"created_at": "2016-03-14T09:26:53Z"` | the first counts the seconds since the start of 1970. Computers like that, and no person can read it |
| `"no_tax": false` | `"tax_included": true` | two times no. The reader has to turn it around |
| `"fee": 490` | `"fee": 490, "currency": "EUR"` | in Japan 490 is a hundred times as much: the yen has no cents |
| `"fk_customer"`, `"address_v2"` | `"customer"`, `"address"` | words from the workshop |

Two rules go beyond the single name. **The same thing has the same name everywhere**: if it's `customer` in an order, it isn't `buyer` in a refund. And **different things have different names**: if `total` contains the tax in one place and not in another, someone will add up the two.

The examples are **set**. [Step 4](#by-25) builds a program that finds some of them by itself: a missing unit, a "no" in the name, money without a currency. The workshop words are [exercise 1](#by-27).

<a id="na-12"></a>
## `NA-12` One or Many
<!-- Naming |  | The one question that would have saved payment_id -->
For the family at number 7 the village needed ten years to learn that there can be two. For your model, ask it on the first day, for each field that points to something: **can there ever be two of these?**

| Field of 2016 | Can there be two? | Name it |
|---|---|---|
| the payment of an order | yes: a gift card and a card, a deposit and the rest | `payments`, a list |
| the parcel of an order | yes: the teapot comes from another warehouse | `shipments`, a list |
| the customer's e-mail | yes, but one is always the main one | `email`, and later `other_emails` beside it |
| the currency of an order | no. Two currencies are two orders | `currency` |
| the order of a payment | today no. One transfer for three invoices? Ask the bookkeeper | `order`, and a doubt noted in the review |

A list with one entry costs the client three more characters, `[0]`, and an honest question: what do I do with a second one? A field for exactly one costs nothing for ten years, and then [the subject of Level 3](#sm-14).

**When a list is wrong**: if there truly is only one, a list makes each client ask what a second one would mean. So don't turn everything into lists. Ask the person who knows the business, and ask for the strangest case of the last year.

The examples are **set**.

<a id="na-13"></a>
## `NA-13` Style Guides & Design Review
<!-- Naming |  | What Google, Zalando and Microsoft decided, and 12 questions before you publish -->
A village needs one person who looks at all the signs. Where 40 teams publish names, a written rule book does that, and a program checks the part that a program can check.

| Question | Google | Zalando | Microsoft Azure |
|---|---|---|---|
| Two words in a field name | `create_time` where the API is described. For JSON, tools translate it [[11]](#r11) | `created_at`, "never camelCase" [[13]](#r13) | `createdAt`: camel case for all JSON fields [[14]](#r14) |
| A point in time | ends in `_time` [[23]](#r23) | ends in `_at`, or contains a word such as `date` or `time` [[13]](#r13) | any name, but the value is a text such as `2016-03-14T09:26:53Z` [[14]](#r14) |
| Yes or no | `disabled`, without `is_` [[11]](#r11) | never `null` [[13]](#r13) | not in the parts we read |
| A list that will grow | new states may come, warn the clients [[12]](#r12) | open-ended list of values [[13]](#r13) | extensible enum [[14]](#r14) |

They differ in the spelling and agree on what matters. So the choice between `createdAt` and `created_at` isn't worth a meeting, but having *both* in one API is a mistake, because each client then has to look up every single name.

**Twelve questions for the review**, while everything is still free:

1. Can somebody outside explain each noun in one sentence?
2. Does any name come from a table, a team or a product name? ([What that did to tweets](#sm-16))
3. Can there ever be two?
4. Does a name claim something that can end?
5. Which unit, which currency, which clock?
6. Can a stranger count the ids?
7. What happens to the ids when two accounts are joined?
8. Which steps of the status are refused, and with which code?
9. Which list of values will grow, and does the documentation say so?
10. What's missing if a field is `null`, and how does that differ from no field at all?
11. Would you be glad to find this field in your own bookkeeping in ten years?
12. Has somebody written a client against it, before it was finished?

Number 12 finds the most. When Stripe designed its payments anew, a case of [Level 3](#rc-21), writing imagined instructions for clients was one of the main tools of the team there [[1]](#r1).

**The question for Level 3**: suppose you got number 3 wrong, ten years ago, and 12,000 programs have copied it. What exactly happens on the day of the second payment?

# Level 3: Under the hood
The same bell and the same list, now with fields, programs and seconds.

<a id="sm-14"></a>
## `SM-14` One Payment Becomes Two
<!-- Changes in Slow Motion | The second bell | What a program from 2016 sees when an order gets a second payment -->
In 2016 Orchard answered the question "who paid?" with one field, `payment_id`. That's the bell with one line. In 2026 customers want to pay with a gift card and a credit card, and Orchard does what Tove did: the old field stays, and a list called `payments` hangs beside it.

Two programs of the same shop read the same order. One was written in 2016 and is Mr. Haugen with his ticks: it follows `payment_id` and books what it finds. The other is new and adds up the list.

![Eight steps. In 2016 an order has one payment, and the old program books 129.90. In 2026 an order gets 50.00 from a gift card and 79.90 from a card. The field payment_id keeps the first payment. The old program books 50.00, the new one 129.90](./figures/slow.svg)
*Figure 13: In slow motion. No step is a mistake for the one who does it, and still 79.90 EUR are missing from the books. Times are set.*

| Time | At Orchard | Program of 2016 | Program of 2026 | In the village, where it took ten years |
|---|---|---|---|---|
| March 2016 | an order, `payment_id` is `pay_2C7M4XHD`, 129.90. No list yet | books 129.90, right | doesn't exist yet | any other house: one family, and the bell is enough |
| 14 March 2026, 09:26:53 | a new order over 129.90, status `open`, `payment_id` is `null`, `payments` is empty | | | number 7, before anybody lived there |
| 09:26:55 | gift card: 50.00. `payment_id` takes the first payment, status `partially_paid` | | | the Sands move in, the bell says Sand |
| 09:26:56 | | status isn't `paid`: waits, right | waits, right | |
| 17 March, 11:40:00 | card: 79.90. The list has two lines, status `paid`, `payment_id` stays | | | the Okoros move in upstairs |
| 11:40:01 | | status is `paid`, follows `payment_id`: books 50.00 | | Mr. Haugen ticks off number 7 |
| 11:40:02 | | | 50.00 + 79.90 = 129.90, right | the list beside the bell |
| 31 March | | the bank shows 129.90, the books 50.00 | | 13 families, 12 have paid |

This is the answer that both programs got at 11:40:01. The other pages of this area show an order without its payment fields, here they are the point:

```json
{"id": "ord_4H6T8RB2",
 "status": "paid",
 "currency": "EUR",
 "total": 12990,
 "payment_id": "pay_6F1K9TZ4",
 "payments": [
   {"id": "pay_6F1K9TZ4", "status": "paid", "amount": 5000, "method": "gift_card", "paid_at": "2026-03-14T09:26:55Z"},
   {"id": "pay_W3N8H5QD", "status": "paid", "amount": 7990, "method": "card", "paid_at": "2026-03-17T11:40:00Z"}],
 "created_at": "2026-03-14T09:26:53Z"}
```

| Line | What a client can rely on |
|---|---|
| `id` | never changes. `ord_` says what it is, the rest says nothing |
| `status` | one of a list that will grow |
| `total` | whole cents with tax, in the currency of the line above |
| `payment_id` | the *first* payment that succeeded, or `null` before it. It stays, even if this payment is given back later: refunds hang on the payment. This sentence stood in no documentation in 2016, because nobody saw a need for it |
| `payments` | all that succeeded, in the order in which they came. A card that was refused isn't in the list, otherwise the sum would be wrong. The amounts add up to `total` as soon as `status` is `paid`: 5000 + 7990 = 12990 (**calc**) |
| `method` | a word from a list that will grow too |
| `created_at`, `paid_at` | moments, in UTC (`Z`) |

**The cause isn't the list, it's the promise that nobody wrote down.** `payment_id` was documented as "the payment of the order". In 2016 that meant three things at once: the first payment, the only one, and the one that covers everything. A second payment pulls the three apart, and the field can keep only one of them.

Values are **set**.

<a id="sm-15"></a>
## `SM-15` Meaning of the Old Field
<!-- Changes in Slow Motion |  | First, last, null or removed: which one does the least harm -->
What should the old bell say from now on? There are four possible answers. Four small programs of 2016 try each of them: one books the income, one gives the money back, one reminds customers who haven't paid, and one looks up a line of the bank statement.

```text
$ python3 clients.py
payment_id first
    bookkeeping  SILENT: books 50.00, 79.90 missing
    refund       stops: Orchard answers 422, more than was paid
    reminder     right
    statement    stops: P2 unknown, a person looks
payment_id last
    bookkeeping  SILENT: books 79.90, 50.00 missing
    refund       stops: Orchard answers 422, more than was paid
    reminder     right
    statement    right
payment_id null
    bookkeeping  stops: error in the program
    refund       stops: error in the program
    reminder     SILENT: reminds a customer who paid
    statement    stops: P2 unknown, a person looks
payment_id removed
    bookkeeping  stops: error in the program
    refund       stops: error in the program
    reminder     stops: error in the program
    statement    stops: error in the program
payment_id removed, lenient reader
    bookkeeping  stops: error in the program
    refund       stops: error in the program
    reminder     SILENT: reminds a customer who paid
    statement    stops: P2 unknown, a person looks
orders a day on which an old program can go wrong: 40,000 (first, last, null), 2,000,000 (removed)
```

Read it by the word **SILENT**. The last block is the surprise: a field that's gone is loud only if the program checks that it exists.

A program that stops costs a morning: somebody gets an error, looks and repairs it. A program that goes on with a wrong value costs money until someone compares two lists.

| `payment_id` says | What's good | What it breaks |
|---|---|---|
| **first** | once set, its value never changes, so what others have stored stays true | income, silently: 79.90 missing. Refunds of the whole price stop |
| **last** | the bank's newest line finds its order | income, silently: 50.00 missing. And the value changes under the hands of everybody who stored it |
| **`null`** | income and refunds stop loudly | reminders go to customers who have paid. And it only becomes `null` with the second payment, after some programs have read the first |
| **removed** | a program that insists on the field stops at once | all orders, also the 98 of 100 with one payment. And a program that reads leniently (`.get()` in Python, any missing field in JavaScript or Go) sees "no value" and behaves as with `null`: it reminds customers who have paid, now for *all* orders |

No row is free of harm. So the best answer lies one step earlier: **an old program shouldn't meet such an order before somebody has decided it.**

1. The list `payments` appears in *all* orders at once, also in those with one payment. New programs read only the list.
2. Payment in parts is switched off, and each shop switches it on for itself. The switch says what it does: "Programs that read `payment_id` see only the first part."
3. With the switch on, the old field says **first**, and the documentation says so.
4. The field is marked as old. It stays as long as somebody calls with a version that has it.

**When this cure loses**: a program that serves 300 shops, a tax adviser's for example, meets the first split order when *one* of the shops flips its switch, and its author was never asked. For such programs the switch belongs to the program, not to the shop. If a program without the switch asks for a split order, a clear error is better than half of the truth.

How long an old form has to live is in [Backward Compatibility](../backward-compatibility/README.md), and how a server speaks many versions at once in [API Versioning](../api-versioning/README.md). The four programs are **set**, their results are **calc**.

<a id="sm-16"></a>
## `SM-16` Field Renaming
<!-- Changes in Slow Motion |  | How to add the right name without removing the wrong one -->
Bakery Lane got a second sign. A field gets one too: `delivery_time: 3` becomes `delivery_days: 3`, and the old name stays.

1. **Answers carry both**, always with the same value: `{"delivery_time": 3, "delivery_days": 3}`.
2. **Requests may use either.** What happens if both come is decided now, not when it happens.
3. **The documentation shows only the new one**, and one line on the old one: "same value as `delivery_days`".
4. **The old name goes only with a new version**, for those who ask for that version.

**The trap is in step 2.** A program of 2016 reads the order, gets both names, changes the one that it knows to 5, and sends everything back:

```text
GET  answer    {"delivery_time": 3, "delivery_days": 3}
PUT  request   {"delivery_time": 5, "delivery_days": 3}      5 is what the client wants, 3 came along
```

If the server simply prefers the new name, the change is lost, and the answer still says 200. So the server compares both with what it has stored. The one that differs is the one that the client changed. If both differ, and from each other too, the answer is 422.

That holds only if nobody else changed the order since the client read it. Otherwise an old copy looks like a wish. So the version comes first: the client sends the one that it has read (`If-Match`), and if it's no longer the present one, the answer is 412 and nothing is compared. A program of 2016 may never have sent a version, and to demand one now would break it. For such a program the server compares without it, and an old copy can still overwrite something, as it could before. How the version check works is in [REST](../../request-response-styles/rest/README.md). [Exercise 3](#by-27) runs it.

**What you can't see.** A server knows who calls, but not which fields they read. "Nobody uses `delivery_time` any more" can't be read from a log. You learn it only if clients name the fields that they want, or the version that they were written for.

**Half a renaming, at a real company.** Twitter has been called X since July 2023 [[18]](#r18), and a tweet is called a post. On 23 December 2026 we counted in the machine-readable description of its API, version 2.175: 35 of its 222 paths still contain the word `tweet`. `POST /2/tweets` needs the permission `tweet.write`, and the text beside it says "Create or Edit Post" [[16]](#r16). A field announced in November 2026 is called `tweet_count`, and the note explains it as "the number of posts" [[17]](#r17). We found neither a date for new names in the API nor a reason for the mix. The lesson is Bakery Lane's: *order* and *payment* belong to the business, *tweet* belonged to a brand.

**What it costs.** `"delivery_time":3,` is 18 bytes. With 1,500 reads of an order in a second, that's 18 × 1,500 × 86,400 = 2.3 GB a day (**calc**), which is nothing. The real price is a sentence that each new reader of the documentation has to understand, for as long as the API lives. That's why the evening over the plan is worth it.

<a id="wp-17"></a>
## `WP-17` Real Objects on the Wire
<!-- Ids at Work | What real ones look like | What the names and ids of Stripe and GitHub tell, and one id taken apart -->
Now three real house numbers. First, a payment at Stripe, from its documentation, shortened: [[4]](#r4)

```json
{"id": "pi_3MtwBwLkdIwHu7ix28a3tqPa",
 "object": "payment_intent",
 "amount": 2000,
 "amount_received": 0,
 "canceled_at": null,
 "created": 1680800504,
 "currency": "usd",
 "latest_charge": null,
 "payment_method_types": ["card", "link"],
 "status": "requires_payment_method"}
```

- `pi_` and `object` say the same thing twice: one for people who see the id alone, one for programs that have to choose what to do with an unknown object.
- `latest_charge` keeps the promise that `payment_id` didn't: its *name* says which one of several it is.
- `created` and `canceled_at` are both seconds since 1970, but only one of the names ends in `_at`. Even careful houses have both signs hanging.

Second, a proposed change at GitHub, asked for as an "issue". The answer is shortened and was read on 23 December 2026: [[6]](#r6)

```json
{"url": "https://api.github.com/repos/octocat/Hello-World/issues/12041",
 "html_url": "https://github.com/octocat/Hello-World/pull/12041",
 "id": 7233601749,
 "node_id": "PR_kwDOABPHjc8AAAABZqJVaw",
 "number": 12041,
 "title": "Create test.txt"}
```

The address says *issues*, the page for people says *pull*, and `node_id` begins with `PR`. GitHub's documentation explains it: the API considers every pull request an issue, and the `id` that comes from an issue address is the id of the issue, not of the pull request [[5]](#r5). One thing with two nouns therefore has two ids, and whoever mixes them up asks for something else.

Third, that `node_id`. It looks random and isn't. We took this one apart ourselves, and GitHub doesn't promise what we found: the part behind `PR_` is bytes written as text (Base64), and the bytes fit MessagePack, a compact relative of JSON:

```text
$ python3 node_id.py
bytes: 93 00 ce 00 13 c7 8d cf 00 00 00 01 66 a2 55 6b
93       a list with three entries follows
00       the first entry: 0
ce ...   a number of 4 bytes: 1296269, the id of the repository
cf ...   a number of 8 bytes: 6016882027, not the id 7233601749 of the same thing as an issue
```

So this `node_id` contains the number of the repository. And it's text, which keeps it safe from the rounding in [Public Identifiers](#na-10). The plain `id` still has room: ten digits of about sixteen. A program that relies on this form stands in Bakery Lane, because GitHub may change it any day. **For your own ids**: what's inside will be taken apart. Put nothing into an id that you wouldn't put on the door.

<a id="ct-18"></a>
## `CT-18` Id Collisions
<!-- Ids at Work |  | How long a random id has to be, computed and tried out -->
If ids are drawn at random, two orders can draw the same one. How likely is that? It's the birthday question: in a room of 23 people two probably share a birthday, although there are 365 days, because it's the *pairs* that count.

With *n* ids there are *n* × (*n* − 1) / 2 pairs, and each pair collides with a chance of 1 in *S*, if *S* ids are possible. Orchard's first day, by hand: *n* = 2,000,000 gives 2 × 10¹² pairs. Eight characters out of 32 give *S* = 32⁸ = 1.0995 × 10¹². So 2 / 1.0995 = 1.8 collisions are expected **on the first day** (**calc**).

![Expected collisions against the number of random characters, on a scale where each line is ten times the one below. After 10 years 24 million collisions are expected with 8 characters, 23 with 12, and 0.000022 with 16. After one day it's 1.8 with 8 characters](./figures/collide.svg)
*Figure 14: Two more characters make collisions 1,024 times rarer. With 2,000,000 new ids a day, 14 characters are enough for ten years. Computed by collide.py.*

```text
$ python3 collide.py
4 characters, tried out 4,000 times: first collision after 1,284 ids, formula 1,283
8 characters: 1,099,511,627,776 ids, after one day the chance of a collision is 84%
length   ids there are   expected collisions: 1 day    1 year   10 years   a guess hits an order after 10 years
     8        1.10e+12                      1.8e+00   2.4e+05    2.4e+07   1 in 151
    10        1.13e+15                      1.8e-03   2.4e+02    2.4e+04   1 in 154,233
    12        1.15e+18                      1.7e-06   2.3e-01    2.3e+01   1 in 157,934,453
    14        1.18e+21                      1.7e-09   2.3e-04    2.3e-02   1 in 161,724,879,550
    16        1.21e+24                      1.7e-12   2.2e-07    2.2e-05   1 in 165,606,276,659,538
    20        1.27e+30                      1.6e-18   2.1e-13    2.1e-11   1 in 173,650,767,154,551,980,032
UUIDv4        5.32e+36                      3.8e-25   5.0e-20    5.0e-18   1 in 7.3e+26
8 characters after 10 years: 0.66% of the new ids are taken = 13,279 second draws a day
```

Look at the line for 8 characters, Orchard's choice:

- **It works, because the database checks.** The column has the rule `UNIQUE`. If an id is taken, the database refuses, and the program draws again. After ten years that's 13,279 second draws a day, one in 150 orders. Nobody notices.
- **Without the rule it would be a disaster**, and a quiet one: two shops with the same order number.
- **The last column is the reason to take more anyway.** After ten years one guess in 151 hits a real order. If a single address forgets to ask whose order it is, 151 guesses are enough on average.

**The rule for your own API**: 16 characters from 32, *and* `UNIQUE`, *and* the question whose it is. Only the third is a protection. The first makes guessing hopeless and counting impossible, but an id that was forwarded in an e-mail needs no guessing. The second catches a broken random generator.

The formula holds only if each id is equally likely. A generator that starts with the same number on two servers draws the same ids on both.

<a id="ct-19"></a>
## `CT-19` Counting Ids from Outside
<!-- Ids at Work |  | What two orders a week apart give away, and what five photos of parcels do -->
The man who read two house numbers can do the same with a shop that numbers its orders. He buys a mug each Monday. Between two of his numbers lie the orders of everybody else.

```text
$ python3 count.py
week   my order   my next one   sold in between
   1       4118          4388               269
   2       4388          4692               303
   3       4692          5010               317
   4       5010          5310               299
   5       5310          5765               454
   6       5765          6309               543
   7       6309          6578               268
   8       6578          6875               296
...
```

That's exact, not estimated: 4388 − 4118 − 1 = 269 (**calc**). Week 6 was the week before a holiday. He has drawn eight weeks of the shop's sales for the price of nine mugs.

He doesn't even have to buy. Suppose the numbers start at 1 each month, and he sees five of them on photos of parcels: 212, 388, 701, 954, 1310. The highest is surely too low as an answer, because he hardly caught the last order. How much too low? About as much as the usual distance between his numbers. That distance is 1310 / 5 − 1 = 261, so his estimate is 1310 + 261 = 1,571 (**calc**). The shop had sold 1,500.

![Two curves close in on the true value 1,500 from above and below as more numbers are seen. With 5 numbers, 9 of 10 estimates lie between 989 and 1,782. With 20 numbers they lie between 1,358 and 1,571](./figures/estimate.svg)
*Figure 15: Between the curves lie 9 of 10 estimates. Five numbers give the size of the shop, twenty give a good figure. Simulated by count.py, 20,000 times for each point.*

```text
$ python3 count.py
...
5 numbers seen, the highest is 1310: estimate 1,571
numbers seen   9 of 10 estimates lie between   mean    typical error   formula   (true: 1,500)
           2              503 and 2,194         1,503             530       530
           5              989 and 1,782         1,501             254       253
          10            1,228 and 1,640         1,500             135       137
          20            1,358 and 1,571         1,500              71        71
          50            1,441 and 1,528         1,500              29        29

GitHub's ids of new repositories, read on 23 December 2026
2016-01-01 to 2017-01-01     28,894,560 ids       78,947 a day
2017-01-01 to 2018-01-01     38,131,081 ids      104,469 a day
2018-01-01 to 2019-01-01     47,812,886 ids      130,994 a day
2019-01-01 to 2020-01-01     67,454,434 ids      184,807 a day
2020-01-01 to 2021-01-01     94,733,008 ids      258,833 a day
2021-01-01 to 2022-01-01    117,552,217 ids      322,061 a day
2022-01-01 to 2023-01-01    140,575,995 ids      385,140 a day
2023-01-01 to 2024-01-01    153,635,136 ids      420,918 a day
2024-01-01 to 2025-01-01    172,998,116 ids      472,672 a day
2025-01-01 to 2026-01-01    215,387,303 ids      590,102 a day
2026-01-01 to 2026-12-01    352,550,394 ids    1,055,540 a day
1 Sep 2024 to 1 Sep 2025: 197,616,227 ids. GitHub's report says 121 million new repositories: 1.63 ids for each
```

The first table checks the picture against the known formula for the typical error: for 5 numbers √(1495 × 1501 / (5 × 7)) = 253, and the simulation has 254. The method is known as the *German tank problem*, and [its case](#rc-22) is below. [[20]](#r20)

**The second table is real.** GitHub's repositories have ids that count up, and each public repository shows its id and the second of its birth. So anybody can read the counter at two dates:

![New repository ids a day for each year: 79 thousand in 2016, rising to 590 thousand in 2025 and 1,056 thousand in 2026](./figures/github.svg)
*Figure 16: Read from outside, without a password. The counter runs about 13 times as fast in 2026 as in 2016. Computed by count.py from GitHub's public search. [[9]](#r9)*

**But what does the number count?** Between 1 September 2024 and 1 September 2025 the counter moved by 197.6 million. GitHub's own report speaks of 121 million new repositories in the same twelve months [[8]](#r8). The counter moved 1.63 times as far.

Private repositories aren't the reason, because the report counts them: 58 million more than a year before. Of its 630 million repositories 63 % are public, and those grew by 19 %: 630 × 0.63 = 397, and 397 − 397 / 1.19 = 63 million more. 58 + 63 = 121 (**calc**). So the report's number fits the difference between two totals. In such a difference a repository is missing that was created and deleted within the year, while its id is used up. Whether that fills the gap we don't know: the report gives no number of deleted ones, and doesn't say how it counts copies of other repositories (forks). **The reason isn't public.** Whoever counts ids gets an upper bound for "things created", and no more.

**What helps**: random ids, for everything where the count is nobody's business. **What helps less than it seems**: starting at 10,000 instead of 1. It fools the man with the photos for a moment, and not at all the man with the two mugs ([exercise 2](#by-27)). And look for other places where the count leaks, such as invoice numbers, or the time inside a UUID of version 7.

<a id="rc-20"></a>
## `RC-20` Stripe Invoices, March 2025
<!-- Real Cases | It happened | How a company with careful names met its own payment_id -->
The second payment isn't a tale for beginners. In Stripe's API an invoice had the fields `payment_intent` and `charge`: one invoice, one payment.

**What people saw.** With the version of 31 March 2025, called *basil*, invoices can be paid in several parts. Stripe lists the change as a breaking one. The fields `payment_intent`, `charge`, `paid` and `paid_out_of_band` were removed from the invoice, and the field `invoice` was removed from the payment objects, PaymentIntent and Charge. [[2]](#r2)

**What happened inside.** The connection between the two became a thing of its own, the *Invoice Payment*, with an id beginning with `inpay_`. This is the hidden noun of [Hidden Nouns in Actions](#rs-07), found late. The invoice now has a list, `payments`. An example from the documentation, shortened: [[22]](#r22)

```json
{"id": "inpay_1M3USa2eZvKYlo2CBjuwbq0N",
 "object": "invoice_payment",
 "amount_paid": 2000,
 "amount_requested": 2000,
 "invoice": "in_103Q0w2eZvKYlo2C5PYwf6Wf",
 "payment": {"type": "payment_intent", "payment_intent": "pi_103Q0w2eZvKYlo2C364X582Z"},
 "status": "paid"}
```

**The cause** stands in Stripe's own advice: make sure that your program no longer assumes "that a single invoice must be paid by a single payment". That assumption was built into the shape of the old answer.

**What was changed.** Stripe chose the row "removed" of [our table](#sm-15), with a new version of the API. **Our reading**: the danger of that row stays, because a program that reads leniently finds no `paid` and takes it for "no". The same page also names a field that kept its name and got a wider meaning: `amount_paid` now includes money that didn't come through Stripe. **Our reading**: that line is the more dangerous one, because no program stops there.

How many clients had to change isn't in the note.

**In the village**: number 7 got a list, and those who asked for the new street plan no longer found the old bell on it.

<a id="rc-21"></a>
## `RC-21` Stripe Payments, 2011 to 2020
<!-- Real Cases |  | Why a noun that fits credit cards doesn't fit the rest of the world -->
A model can be right for its first customer and wrong for all others.

**What people saw.** In 2011 a payment at Stripe was a *Charge*, and creating one took a few lines. Then came other ways to pay. A bank debit is final only days later. With iDEAL, the usual way in the Netherlands, the customer first has to go to their bank's site. By 2018 the Charge had grown from 11 properties to 36, and the request that creates it from 5 parameters to 14. [[1]](#r1)

```mermaid
flowchart LR
  A["2011<br/>Token, Charge<br/>for cards"] --> B["2015<br/>+ pending state<br/>+ BitcoinReceiver"]
  B --> C["until 2017<br/>Source, Charge<br/>one pair for all"]
  C --> D["2018<br/>PaymentMethod<br/>PaymentIntent"]
```
*Figure 17: Four models of the same business. Each earlier one was built around the card. Dates from Stripe's own account. [[1]](#r1)*

**What happened inside.** With Sources, a shop had to follow two things with a life cycle each, the Source and the Charge. If the customer's browser lost its connection after they had paid at their bank, the request for the Charge could fail to arrive. Then nobody had created one, and Stripe returned the money after a few hours, although the customer believed they had paid. Stripe advised a second way: the shop's server creates the Charge as soon as it hears from Stripe that the Source is ready. Each shop had to build that itself, and if its server was down at that moment, the money went back all the same. [[1]](#r1)

**The cause, in Stripe's words**: Charges and Tokens were at the base "because they were the first APIs we had, not because they were the right abstraction for global payments". The card was the exception: final at once, and nothing for the customer to do.

**What was changed.** Five people spent three months in a room and began again. The result has two nouns. The *PaymentMethod* says how somebody pays. The *PaymentIntent* says what is to be paid, and it lives through several attempts. A failed attempt isn't an end, it leads back to the state `requires_payment_method`. Bringing it to the customers took almost two years. The old Charge wasn't thrown away: each attempt still creates one, so bookkeeping and reports went on working. [[1]](#r1)

One more idea from this work solves a common question, how a card and a bank transfer share one field. Stripe calls it a polymorphic, typed hash:

```json
"payment_method_details": {
  "type": "card",
  "card": {"brand": "visa", "last4": "4242"}
}
```

`type` names the kind, and the details stand under a key with the same name. A client that doesn't know a kind sees its name and can pass over the rest, and no field of the card has to be `null` in a bank transfer. The shape is Stripe's [[1]](#r1), the values here are **set**.

**How long an old name lives**: in December 2026 the documentation says that new integrations can't create payments with Charges any more, and that support is planned to be removed. That's announced, and not done. The Charge as the record of one attempt is still there. [[3]](#r3)

**In the village**: they had named the whole quarter after the first house.

<a id="rc-22"></a>
## `RC-22` Tank Production, 1940 to 1945
<!-- Real Cases |  | How numbers on gearboxes and wheels told more than spies -->
What the man in Larch Lane does with house numbers was once the work of a whole group. From early 1943 a group at the American embassy in London collected serial numbers from captured German equipment, to find out how much was being produced. Two of its people, Richard Ruggles and Henry Brodie, described it in 1947. [[7]](#r7)

![The wreck of a Panther tank in a museum hall, seen from the side. Four large road wheels stand inside the track](./figures/panther.jpg)
*Figure 18: A Panther in the museum of Sinsheim. On two captured ones, the tires of these wheels gave the numbers of the molds in which they were made. Photo: Ank Kumar, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:Panzerkampfwagen_V_Panther_Tank_wreck_%28Ank_Kumar,_Infosys_Limited%29_03.jpg). Cropped and scaled down.*

**What people saw.** The table on page 89 of the paper compares three sources for the average number of tanks a month:

| Month | From serial numbers | What the Allied agencies believed in August 1942 | Records of the German ministry, found after the war | Serial numbers against the records |
|---|---:|---:|---:|---|
| June 1940 | 169 | 1,000 | 122 | 39 % too high |
| June 1941 | 244 | 1,550 | 271 | 10 % too low |
| August 1942 | 327 | 1,550 (our copy prints 1560) | 342 | 4 % too low |

The last column is **calc**. The copy that we read was turned into text by a machine, and it prints 1560 for August 1942. We take 1,550, because a later paper quotes the table with that number [[20]](#r20). The agencies were too high by a factor of 8.2, 5.7 and 4.5, and with 1,560 the last one would be 4.6. On page 80 stand two other figures that count something else: all tanks built up to then, where 40,000 were believed and the numbers said at most 14,000. And the rate for the whole year 1942: 18,000 believed, 3,400 estimated.

**What happened inside.** It wasn't one formula on one row of numbers. About 1,200 chassis numbers were collected, many of them from captured logbooks and repair lists. The numbers had gaps, because each model began with a new block of a hundred. So the group first measured how full the blocks were: in all four columns of their table, more numbers ended in 00 to 25 than in 76 to 100. Gearboxes were better, since they were numbered in one or two unbroken rows. For the Panther, two captured tanks were enough. The tires on their wheels carried the numbers of the molds in which they were made. On one tank the highest number of one tire maker was 77 and the usual gap was 3, so this maker had about 80 molds. From the molds and from what one mold can press, the group concluded that 270 Panthers a month were built by February 1944. The German records said 276. The step from 77 to 80 is the estimate from [Counting Ids from Outside](#ct-19), highest number plus the usual gap.

**Where counting failed** is as useful, because it's always the same question, *what does the number count?*

| What was estimated | Estimate | True | Why |
|---|---:|---:|---|
| Assault guns 1942 and 1943 | 71 and 62 % too low | not in the text | hardly anybody had collected their numbers |
| V-1 flying bombs, June and July 1944 | 18,000 | probably not over 6,000 | the numbers were on parts, and sheet metal for the final assembly was missing |
| V-2 rockets up to 15 September 1944 | at least 670 | 1,900 | the test rockets had numbers of their own |

**The cause** of the leak: every maker needs serial numbers, for spare parts and repairs. The paper reports that makers' names were replaced by codes of three letters after 1940. The numbers went on counting.

**What was changed**: nothing that the paper mentions. The rule for an API is the one from [Public Identifiers](#na-10): count inside, and give random ids to the outside.

You'll often read "246 estimated, 245 true, 1,400 believed" for the months from June 1940 to September 1942, for example in a newspaper [[21]](#r21). The paper of 1947 doesn't say that: 246 and 245 don't occur in its text, and 1,400 only as the size of a sample of tires. We leave them out.

**In the village**: somebody read twelve doors and knew how fast the builders were.

# Build your own
Four files, one idea each. You need Python 3.9 or later and nothing else. Put them into one folder, under the names `step1.py` to `step4.py`, because each one borrows from the one before.

<a id="by-23"></a>
## `BY-23` Row, Resource & Status
<!-- Build Your Own | A shop that keeps its promises | An order inside, an order outside, and a status that can't go back -->
The smallest model that works: a table with everything the shop needs, and a function that says what goes outside.

```python
"""Step 1: an order inside (a row) and outside (a resource). Run: python3 step1.py"""
import json, random, secrets, sqlite3

ALPHABET = "0123456789ABCDEFGHJKMNPQRSTVWXYZ"        # 32 characters: no I, L, O, U

def new_id(prefix, draw=secrets.choice, length=16):  # secrets: nobody can predict the next one
    return prefix + "_" + "".join(draw(ALPHABET) for _ in range(length))

def open_shop():
    db = sqlite3.connect(":memory:", isolation_level=None)
    db.row_factory = sqlite3.Row
    db.executescript("""
      CREATE TABLE orders (row_id INTEGER PRIMARY KEY, public_id TEXT NOT NULL UNIQUE, status TEXT NOT NULL,
        total_cents INTEGER NOT NULL, currency TEXT NOT NULL, created_at TEXT NOT NULL, fraud_score REAL, shelf TEXT);""")
    return db

def place_order(db, total_cents, draw=secrets.choice, now="2026-03-14T09:26:53Z"):
    while True:                                      # taken already? The UNIQUE column says so, draw again
        try:
            public_id = new_id("ord", draw)
            db.execute("INSERT INTO orders (public_id, status, total_cents, currency, created_at, fraud_score, shelf)"
                       " VALUES (?, 'open', ?, 'EUR', ?, 0.03, 'B-17')", (public_id, total_cents, now))
            return public_id
        except sqlite3.IntegrityError:
            continue

def resource(row):                                   # each public field is named here, none leaks by itself
    return {"id": row["public_id"], "status": row["status"], "currency": row["currency"],
            "total": row["total_cents"], "created_at": row["created_at"]}

def get(db, public_id):
    return db.execute("SELECT * FROM orders WHERE public_id = ?", (public_id,)).fetchone()

if __name__ == "__main__":
    db, dice = open_shop(), random.Random(31)        # dice only so that this page shows the same id every time
    order = place_order(db, 12990, dice.choice)
    print("row:     ", dict(get(db, order)))
    print("resource:", json.dumps(resource(get(db, order))))
    db.execute("ALTER TABLE orders RENAME COLUMN total_cents TO gross_cents")
    db.execute("ALTER TABLE orders ADD COLUMN margin_cents INTEGER DEFAULT 4100")
    public = {"public_id", "status", "currency", "created_at"}
    print("table changed. A program that sends rows as they are now also publishes:", sorted(set(get(db, order).keys()) - public))
    try:
        resource(get(db, order))
    except IndexError as problem:
        print("ours stops in the test, before anybody outside notices:", problem)
```

```text
$ python3 step1.py
row:      {'row_id': 1, 'public_id': 'ord_0Y7S9287E89238EW', 'status': 'open', 'total_cents': 12990, 'currency': 'EUR', 'created_at': '2026-03-14T09:26:53Z', 'fraud_score': 0.03, 'shelf': 'B-17'}
resource: {"id": "ord_0Y7S9287E89238EW", "status": "open", "currency": "EUR", "total": 12990, "created_at": "2026-03-14T09:26:53Z"}
table changed. A program that sends rows as they are now also publishes: ['fraud_score', 'gross_cents', 'margin_cents', 'row_id', 'shelf']
ours stops in the test, before anybody outside notices: No item with that key
```

Three things to look at. The row has an id for inside (`row_id`) and one for outside. The resource leaves out `fraud_score` and `shelf`, because nobody wrote them into `resource()`. And when a colleague changes the table, a program that sends rows as they are publishes the margin, while ours stops with an error at the first test.

`secrets` draws numbers that nobody can predict. The page hands in dice with a fixed start, only so that you see the same id as here. Never do that in a real shop.

**Step 2, a status that only takes allowed steps.** The picture of the order's life becomes a table in the program. What isn't in it is refused.

```python
"""Step 2: a status that only takes allowed steps. Run: python3 step2.py"""
import random
from step1 import get, open_shop, place_order

STEPS = {"open":           {"partially_paid", "paid", "canceled"},
         "partially_paid": {"paid", "canceled"},
         "paid":           set(),
         "canceled":       set()}

def move(db, public_id, to):
    """(HTTP status, order status). The WHERE makes sure that nobody moved the order in between."""
    now = get(db, public_id)["status"]
    if to not in STEPS[now]:
        return 409, now
    moved = db.execute("UPDATE orders SET status = ? WHERE public_id = ? AND status = ?", (to, public_id, now)).rowcount
    return (200, to) if moved else (409, get(db, public_id)["status"])

if __name__ == "__main__":
    db = open_shop()
    order = place_order(db, 12990, random.Random(31).choice)
    for wish in ("paid", "canceled", "open"):
        code, status = move(db, order, wish)
        print(f"to {wish:<11} -> {code}, the order is {status}")
```

```text
$ python3 step2.py
to paid        -> 200, the order is paid
to canceled    -> 409, the order is paid
to open        -> 409, the order is paid
```

The words `AND status = ?` do quiet work. Between reading the status and writing the new one, another server may have moved the order. Then no row fits any more, `rowcount` is 0, and the answer is 409 instead of a canceled order that was just paid.

<a id="by-24"></a>
## `BY-24` Payments Beside payment_id
<!-- Build Your Own |  | The second bell, with a sum that can't be exceeded -->
Now the list, with the old field beside it. It's the order of [the slow motion](#sm-14), with a customer who also tries to pay too much.

```python
"""Step 3: a list of payments, and the old field beside it. Run: python3 step3.py"""
import contextlib, json, random, secrets
import step1, step2
from step1 import get, new_id

def open_shop():
    db = step1.open_shop()
    db.execute("CREATE TABLE payments (row_id INTEGER PRIMARY KEY, public_id TEXT NOT NULL UNIQUE,"
               " order_row INTEGER NOT NULL REFERENCES orders, amount_cents INTEGER NOT NULL CHECK (amount_cents > 0))")
    return db

def payments(db, row):
    found = db.execute("SELECT * FROM payments WHERE order_row = ? ORDER BY row_id", (row["row_id"],))
    return [{"id": p["public_id"], "amount": p["amount_cents"]} for p in found]

@contextlib.contextmanager
def one_piece(db):                                   # all of it or nothing, and nobody else in between
    db.execute("BEGIN IMMEDIATE")
    try:
        yield
    except BaseException:
        db.execute("ROLLBACK")
        raise
    db.execute("COMMIT")

def pay(db, order, cents, draw=secrets.choice):      # called once the bank has said yes: refused cards never get here
    with one_piece(db):
        row = get(db, order)
        open_cents = row["total_cents"] - sum(p["amount"] for p in payments(db, row))
        if not 0 < cents <= open_cents or row["status"] == "canceled":
            return 422, f"open are {open_cents / 100:.2f}"
        payment = new_id("pay", draw)
        db.execute("INSERT INTO payments (public_id, order_row, amount_cents) VALUES (?, ?, ?)", (payment, row["row_id"], cents))
        to = "paid" if cents == open_cents else "partially_paid"
        if to != row["status"]:
            code, _ = step2.move(db, order, to)
            assert code == 200
        return 201, payment

def resource(db, order):
    row = get(db, order)
    paid = payments(db, row)
    return {**step1.resource(row), "payment_id": paid[0]["id"] if paid else None,   # 2016: the first one, forever
            "payments": paid}                                                       # 2026: all of them

if __name__ == "__main__":
    db, dice = open_shop(), random.Random(31)
    order = step1.place_order(db, 12990, dice.choice)
    for cents in (5000, 9000, 7990):
        code, answer = pay(db, order, cents, dice.choice)
        print(f"pay {cents / 100:.2f} -> {code} {answer}")
        seen = resource(db, order)
        print("   ", json.dumps({k: seen[k] for k in ("status", "payment_id", "payments")}))
```

```text
$ python3 step3.py
pay 50.00 -> 201 pay_TD571SNCDNSQFDDT
    {"status": "partially_paid", "payment_id": "pay_TD571SNCDNSQFDDT", "payments": [{"id": "pay_TD571SNCDNSQFDDT", "amount": 5000}]}
pay 90.00 -> 422 open are 79.90
    {"status": "partially_paid", "payment_id": "pay_TD571SNCDNSQFDDT", "payments": [{"id": "pay_TD571SNCDNSQFDDT", "amount": 5000}]}
pay 79.90 -> 201 pay_33BP8D9R15WDDVQC
    {"status": "paid", "payment_id": "pay_TD571SNCDNSQFDDT", "payments": [{"id": "pay_TD571SNCDNSQFDDT", "amount": 5000}, {"id": "pay_33BP8D9R15WDDVQC", "amount": 7990}]}
```

`payment_id` stays at the first payment, whatever comes later. And 90.00 are refused, because only 79.90 are open. The check and the entry happen in one piece, a **transaction**, between `BEGIN IMMEDIATE` and `COMMIT`: if two servers take the last 79.90 at the same moment, the second one has to wait, and then finds nothing open.

Two things are missing for a real shop:

- **The same request twice.** If the answer gets lost, a client sends "pay 50.00" again, and this program takes 50.00 twice: the sum still fits. A key that names the wish stops that: [Idempotency](../../correctness-patterns/idempotency/README.md).
- **Refunds.** `STEPS` allows a partly paid order to be canceled, but the 50.00 have to go back first.

<a id="by-25"></a>
## `BY-25` Name Checker
<!-- Build Your Own |  | A program that finds five bad names in an example answer -->
What a review finds every time, a program can find before the review.

```python
"""Step 4: a program that reads an example answer and finds bad names. Run: python3 step4.py"""
import re

UNITS = r"_(g|kg|mm|cm|ms|seconds|minutes|days|bytes|percent)$"
NEEDS_UNIT = r"(weight|size|length|delay|timeout|duration|delivery_time)$"
MONEY = r"(^|_)(total|amount|price|fee)$"

def lint(thing, path=""):
    for name, value in thing.items():
        here, number = path + name, isinstance(value, (int, float)) and not isinstance(value, bool)
        if name == "id" and number:
            yield here, "a number as id: anybody can count and guess"
        if re.search(NEEDS_UNIT, name) and number and not re.search(UNITS, name):
            yield here, f"{value} what? Put the unit into the name"
        if re.search(MONEY, name) and "currency" not in thing:
            yield here, "money without a currency beside it"
        if re.match(r"(not|no|disable|hide)_", name) and isinstance(value, bool):
            yield here, "a no in the name: false then means yes"
        if re.search(r"[A-Z]", name):
            yield here, "written unlike its neighbors, which use small_letters"
        for child in value if isinstance(value, list) else [value]:
            if isinstance(child, dict):
                yield from lint(child, here + ".")

BAD = {"id": 4118, "createdAt": "2016-03-14T09:26:53Z", "no_tax": False,
       "delivery_time": 3, "shipping": {"fee": 490}}
GOOD = {"id": "ord_7Q2M9KX4", "created_at": "2016-03-14T09:26:53Z", "tax_included": True,
        "delivery_days": 3, "shipping": {"fee": 490, "currency": "EUR"}}

if __name__ == "__main__":
    for name, complaint in lint(BAD):
        print(f"{name:<14} {complaint}")
    assert len(list(lint(BAD))) == 5 and not list(lint(GOOD))
    print("the repaired order:", len(list(lint(GOOD))), "complaints")
```

```text
$ python3 step4.py
id             a number as id: anybody can count and guess
createdAt      written unlike its neighbors, which use small_letters
no_tax         a no in the name: false then means yes
delivery_time  3 what? Put the unit into the name
shipping.fee   money without a currency beside it
the repaired order: 0 complaints
```

Large teams run such a program with each change of an API. Look at what it can't see: that `payment_id` will need a second one, and that "bakery" will move. It checks spelling, not meaning.

<a id="by-26"></a>
## `BY-26` Break It: Orders Numbered From 1
<!-- Build Your Own |  | Count the neighbors' orders, then read them -->
Take away the random ids and let a stranger order twice.

```python
"""Break it: number the orders from 1, and let a stranger count and read. Run: python3 break.py"""
import random, secrets
from step1 import new_id

dice = random.Random(31)
shops = {"teapots": {}, "stranger": {}}              # who owns which order

def order_all(number_of):                            # 269 orders of the teapot shop between two of the stranger
    orders, mine = {}, []
    for n in range(4118, 4389):
        owner = "stranger" if n in (4118, 4388) else "teapots"
        public = number_of(n)
        orders[public] = {"owner": owner, "total": 100 * dice.randint(15, 200)}
        mine += [public] if owner == "stranger" else []
    return orders, mine

def get(orders, public, who, check_owner):
    order = orders.get(public)
    if order is None or (check_owner and order["owner"] != who):
        return 404                                   # the same answer for "not yours" and "doesn't exist"
    return 200

orders, (first, last) = order_all(lambda n: n)
print(f"numbers: my orders are {first} and {last}, so others ordered {last - first - 1} times in between")
print("numbers, nobody checks the owner:", sum(get(orders, n, "stranger", False) == 200 for n in range(first + 1, last)), "foreign orders read")
print("numbers, the owner is checked:   ", sum(get(orders, n, "stranger", True) == 200 for n in range(first + 1, last)), "read, but still counted")

orders, mine = order_all(lambda n: new_id("ord", dice.choice))
tries = sum(get(orders, new_id("ord", dice.choice), "stranger", False) == 200 for _ in range(100_000))
print("random ids, 100,000 guesses:     ", tries, "foreign orders read")
leaked = next(p for p, o in orders.items() if o["owner"] == "teapots")          # from a forwarded e-mail
print("random id, seen in an e-mail:    ", get(orders, leaked, "stranger", False), "without the check,", get(orders, leaked, "stranger", True), "with it")
```

```text
$ python3 break.py
numbers: my orders are 4118 and 4388, so others ordered 269 times in between
numbers, nobody checks the owner: 269 foreign orders read
numbers, the owner is checked:    0 read, but still counted
random ids, 100,000 guesses:      0 foreign orders read
random id, seen in an e-mail:     200 without the check, 404 with it
```

Line by line:

1. Two orders of his own, and the stranger knows the shop's sales, 269.
2. Nobody asks whose order it is, so he reads all 269.
3. With the question he reads none. **But he still counts them.**
4. With random ids, 100,000 guesses find nothing.
5. An id that he saw in a forwarded e-mail opens the order at once, unless somebody asks whose it is.

So random ids hide how many orders there are, and only the check for the owner decides who may read one. You need both.

<a id="by-27"></a>
## `BY-27` Exercises
<!-- Build Your Own |  | Four tasks from easy to hard, with answers -->
**1. Workshop words.** Teach the name checker a sixth rule: words that only the builders know, such as `fk_customer`, `gift_flag` and `address_v2`.

<details><summary>Answer</summary>

```python
"""Exercise 1: a sixth rule, for words that only the builders know. Run: python3 ex1.py"""
import re, step4

INSIDE = r"^(tbl|fk|is_del|tmp)_|_(flag|fk|v\d+)$"

def lint(thing, path=""):
    yield from step4.lint(thing, path)
    for name in thing:
        if re.search(INSIDE, name):
            yield path + name, "a word from your own workshop"

for name, complaint in lint({"id": "ord_7Q2M9KX4", "fk_customer": "cus_51", "gift_flag": True, "address_v2": "Larch Lane 7"}):
    print(f"{name:<12} {complaint}")
```

```text
$ python3 ex1.py
fk_customer  a word from your own workshop
gift_flag    a word from your own workshop
address_v2   a word from your own workshop
```

</details>

**2. A false start.** The shop wants to go on counting, but begins at 10,000 so that it looks bigger. Whom does that fool: the man with five photos, or the man who buys a mug each Monday?

<details><summary>Answer</summary>

```python
"""Exercise 2: does it help to start at 10,000 instead of 1? Run: python3 ex2.py"""
start, sold = 10_000, 1500                           # orders 10,000 to 11,499
photos = [start + n - 1 for n in (212, 388, 701, 954, 1310)]
print("estimate from the highest number:", round(max(photos) * (1 + 1 / len(photos)) - 1), "- far off")
gap = (max(photos) - min(photos)) / (len(photos) - 1)
print("estimate from the distances:     ", round(max(photos) - min(photos) + 2 * gap - 1), "- the true number is", sold)
monday, next_monday = start + 118, start + 388
print("two orders of the stranger:      ", next_monday - monday - 1, "sold in between, exact as before")
```

```text
$ python3 ex2.py
estimate from the highest number: 13570 - far off
estimate from the distances:      1646 - the true number is 1500
two orders of the stranger:       269 sold in between, exact as before
```

Only the first one, and only until he uses the distances between his numbers instead of the highest. The second one never looked at the numbers themselves, only at their difference.

</details>

**3. Both names at once.** `delivery_time` got the better name `delivery_days`. The stored value is 3. Write the function that decides what a request with one or both of them means. Think of a client whose copy is old.

<details><summary>Answer</summary>

```python
"""Exercise 3: the old name and the new one arrive together. Run: python3 ex3.py"""
def merge(stored_days, stored_version, sent, if_match):
    """delivery_time is the old name, delivery_days the new one. Which of them did the client change?"""
    if if_match not in (None, stored_version):       # somebody else was faster: a difference proves nothing now
        return 412, stored_days
    changed = {sent[name] for name in ("delivery_time", "delivery_days") if name in sent and sent[name] != stored_days}
    if len(changed) > 1:
        return 422, stored_days                      # both changed, to different values: ask, don't guess
    return 200, changed.pop() if changed else stored_days

print("stored: 3 days, version 7")
for sent, version in (({"delivery_time": 5, "delivery_days": 3}, 7),     # a program of 2016 changed the name it knows
                      ({"delivery_time": 3, "delivery_days": 5}, 7),     # a new program did the same
                      ({"delivery_days": 5}, 7),                         # only the new name
                      ({"delivery_time": 4, "delivery_days": 5}, 7),     # both, and they disagree
                      ({"delivery_time": 4, "delivery_days": 4}, 6),     # a copy from before the last change
                      ({"delivery_time": 5, "delivery_days": 3}, None)):  # a program of 2016 that never sent a version
    print(sent, "from version", version, "->", *merge(3, 7, sent, version))
assert merge(3, 7, {"delivery_time": 5, "delivery_days": 3}, 7) == (200, 5)
assert merge(3, 7, {"delivery_time": 4, "delivery_days": 4}, 6) == (412, 3)
```

```text
$ python3 ex3.py
stored: 3 days, version 7
{'delivery_time': 5, 'delivery_days': 3} from version 7 -> 200 5
{'delivery_time': 3, 'delivery_days': 5} from version 7 -> 200 5
{'delivery_days': 5} from version 7 -> 200 5
{'delivery_time': 4, 'delivery_days': 5} from version 7 -> 422 3
{'delivery_time': 4, 'delivery_days': 4} from version 6 -> 412 3
{'delivery_time': 5, 'delivery_days': 3} from version None -> 200 5
```

The first line is the program of 2016. A server that always prefers the new name would have thrown its change away. The fifth line is a copy from before the last change, and its version gives it away. The last one never learned to send a version. It's served as in 2016, and an old copy from it would look like a wish.

</details>

**4. Find the nouns.** "A customer sends the teapot back, takes a second mug instead, and gets the difference." Which resources do you need, and which field would you make a list?

<details><summary>Answer</summary>

- **Return**: `POST /v1/returns`. It has a status (announced, arrived, checked), can fail, and can happen twice for one order. Its `items` are a list, because next time two things come back.
- **The second mug** is a new order, or a *replacement* that names the return in a field. An order that was paid isn't rewritten: its bill exists.
- **Refund**: 65.00 for the teapot minus 24.95 for the mug = 40.05 EUR go back (calc). The refund belongs to a payment. If the order was paid in two parts, the money may have to go back in two parts too, so a return has `refunds`, a list.
- `exchange_id` in the order is the mistake to avoid. It's `payment_id` again.

</details>

The programs behind the tables and graphs of Level 3 are `clients.py`, `collide.py`, `count.py` and `node_id.py`, beside this page.

# Reference
Everything to look up in one place: wrong beliefs, formulas, terms and sources.

<a id="rf-28"></a>
## `RF-28` Common Mistakes
<!-- Reference | To look up | What people believe about names and ids, and why it isn't so -->
| Belief | What's true |
|---|---|
| "We can rename it later" | You can add a better name later. The old one stays as long as somebody uses it, and you can't see who reads it |
| "Our API is our database with a door" | Then each new column is published on the evening it's added |
| "Random ids make orders secret" | They stop counting and guessing. A forwarded id still opens the order if nobody asks whose it is |
| "We start at 10,000, so nobody can count" | Two numbers a week apart give the sales of the week, wherever you start |
| "UUIDs are safer than short ids" | They collide less. Version 7 tells when something was created |
| "Just make everything a list" | If there's truly only one, every client has to ask what a second one means |
| "Setting the old field to `null`, or removing it, is the honest way" | A program that reads `null` or a missing field as "not paid yet" sends reminders to customers who have paid |
| "Snake case or camel case is an important decision" | Only having both is a mistake |
| "A new value in an enum breaks nobody" | It breaks each client that wrote "otherwise it must be the other one" |

Each row comes from a topic above, with its numbers and sources.

<a id="rf-29"></a>
## `RF-29` Formulas & Glossary
<!-- Reference |  | Collisions, guesses, counters, and each term with its picture from the village -->
| What | Formula | Example |
|---|---|---|
| Possible ids | *S* = characters^length | 32⁸ = 1.0995 × 10¹² |
| Expected collisions | *n* × (*n* − 1) / (2 × *S*) | *n* = 2,000,000: 1.8 |
| Chance of at least one | 1 − e^(−expected) | 84 % |
| Ids until the first collision, on average | √(π × *S* / 2) | *S* = 32⁴: 1,283 |
| Guesses until a hit | *S* / *n* | *n* = 7.3 × 10⁹: 151 |
| Things between two of your own numbers | *b* − *a* − 1 | 4388 − 4118 − 1 = 269 |
| Estimate from *k* numbers, highest *m*, counted from 1 | *m* + *m* / *k* − 1 | 1310 + 262 − 1 = 1,571 |
| Its typical error, for the true number *N* | √((*N* − *k*)(*N* + 1) / (*k*(*k* + 2))) | *N* = 1,500, *k* = 5: 253 |

All examples are **calc**, by collide.py and count.py. The estimate is from the literature on the German tank problem. [[20]](#r20)

The terms of the page, each with its picture from the village:

| Term | Meaning | In the village |
|---|---|---|
| **Resource** | a thing with an address of its own | a house |
| **Collection** | all things of one kind | the street |
| **Representation** | what an answer says about a resource at this moment | a photo of the house |
| **Public id** | the unchanging name of one thing, for others | house number |
| **Internal key** | the number for one's own files | plot 0417-B |
| **Opaque** | not meant to be taken apart | a number that says nothing about the house |
| **Cardinality** | how many can there be: none, one, many | families in a house |
| **Reify** | make a thing of an action, with an id and a status | "moving in" becomes a contract |
| **Polymorphic field** | a field whose content depends on its `type` | a form with a different back for shops and homes |
| **Extensible enum** | a list of values that's announced to grow | "other" on a form |
| **Breaking change** | after it, a client that worked no longer does | taking the old sign down |
| **Collision** | two things drew the same id | two houses with the number 7 |

<a id="rf-30"></a>
## `RF-30` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Michelle Bu, "Stripe's payments APIs: The first 10 years", Stripe [link](https://stripe.com/blog/payment-api-design) | `read` |
| <a id="r2"></a>2 | Stripe, changelog 2025-03-31.basil, "Adds support for multiple (partial) payments on invoices" [link](https://docs.stripe.com/changelog/basil/2025-03-31/add-support-for-multiple-partial-payments-on-invoices.md?locale=en-US) | `read` |
| <a id="r3"></a>3 | Stripe, "Card payments on the Charges API", marked as deprecated, opened 23 December 2026 [link](https://docs.stripe.com/payments/charges-api.md?locale=en-US) | `read` |
| <a id="r4"></a>4 | Stripe, API reference, "The PaymentIntent object" [link](https://docs.stripe.com/api/payment_intents/object.md?locale=en-US) | `read` |
| <a id="r5"></a>5 | GitHub, "REST API endpoints for issues", version 2022-11-28 [link](https://docs.github.com/en/rest/issues/issues.md?apiVersion=2022-11-28) | `read` |
| <a id="r6"></a>6 | GitHub, answer of the public API for issues of octocat/Hello-World, 23 December 2026 [link](https://api.github.com/repos/octocat/Hello-World/issues?per_page=1&state=all) | `read` |
| <a id="r7"></a>7 | Richard Ruggles, Henry Brodie, "An Empirical Approach to Economic Intelligence in World War II", Journal of the American Statistical Association 42 (237), 1947, pages 72 to 91. The copy of the CIA's reading room, as machine-read text: it prints 1,560 for August 1942 where source 21 has 1,550 [link](https://archive.org/stream/cia-readingroom-document-cia-rdp79r01001a001300010013-3/CIA-RDP79R01001A001300010013-3_djvu.txt) | `read` |
| <a id="r8"></a>8 | GitHub, "Octoverse 2025", for 1 September 2024 to 31 August 2025 [link](https://github.blog/news-insights/octoverse/octoverse-a-new-developer-joins-github-every-second-as-ai-leads-typescript-to-1/) | `read` |
| <a id="r9"></a>9 | GitHub, public search for repositories by the second of their creation. 23 dates, here the first: 1 January 2016 [link](https://api.github.com/search/repositories?q=created:2016-01-01T00:00:00Z..2016-01-01T00:03:00Z&per_page=3) | `read` |
| <a id="r10"></a>10 | Google, AIP-122, "Resource names" [link](https://google.aip.dev/122) | `read` |
| <a id="r11"></a>11 | Google, AIP-140, "Field names" [link](https://google.aip.dev/140) | `read` |
| <a id="r12"></a>12 | Google, AIP-216, "States" [link](https://google.aip.dev/216) | `read` |
| <a id="r13"></a>13 | Zalando, "RESTful API and Event Guidelines", opened 23 December 2026 [link](https://opensource.zalando.com/restful-api-guidelines/) | `read` |
| <a id="r14"></a>14 | Microsoft, "Azure REST API Guidelines" [link](https://raw.githubusercontent.com/microsoft/api-guidelines/vNext/azure/Guidelines.md) | `read` |
| <a id="r15"></a>15 | RFC 9562, "Universally Unique IDentifiers (UUIDs)", May 2024, sections 5.7 and 8 [link](https://www.rfc-editor.org/rfc/rfc9562.txt) | `read` |
| <a id="r16"></a>16 | X, OpenAPI description of the X API v2, version 2.175, opened 23 December 2026 [link](https://api.x.com/2/openapi.json) | `read` |
| <a id="r17"></a>17 | X, changelog, entry of 19 November 2026 [link](https://docs.x.com/changelog.md) | `read` |
| <a id="r18"></a>18 | Wikipedia, "X (social network)", for the date of the new name [link](https://en.wikipedia.org/wiki/Twitter) | `read` |
| <a id="r19"></a>19 | GitHub, "Behind GitHub's new authentication token formats", 5 April 2021 [link](https://github.blog/engineering/platform-security/behind-githubs-new-authentication-token-formats/) | `read` |
| <a id="r20"></a>20 | "A Bayesian treatment of the German tank problem", arXiv 2301.00046 [link](https://arxiv.org/pdf/2301.00046) | `read` |
| <a id="r21"></a>21 | The Guardian, "Gavyn Davies does the maths", 20 July 2006 [link](https://www.theguardian.com/world/2006/jul/20/secondworldwar.tvandradio) | `read` |
| <a id="r22"></a>22 | Stripe, API reference, "The Invoice Payment object" [link](https://docs.stripe.com/api/invoice-payment/object.md?locale=en-US) | `read` |
| <a id="r23"></a>23 | Google, AIP-142, "Time and duration" [link](https://google.aip.dev/142) | `read` |
