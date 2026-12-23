<!-- NW-13.34 | deep | M -->
# Savings Plans & Reserved Capacity
`NW-13.34` [Cloud](../../README.md) › Cloud Cost › FinOps · about 63 minutes

A cloud rents out computers by the hour. Promise to rent for a whole year, and each hour gets about a quarter cheaper, but you pay for the hours you don't need as well. Nearly every company with a cloud bill has to decide how much to promise. After this page you can find that amount from a list of hours, read the bill that comes out of it, and say what happens to the promise when the business shrinks.

**Needs**: [Virtual Machines (EC2, Compute Engine)](../../compute/virtual-machines/README.md), [Cost Allocation & Showback](../cost-allocation-showback/README.md). **Leads to**: [Spot Instances](../spot-instances/README.md), [Rightsizing](../rightsizing/README.md), [Capacity Planning](../../../reliability-performance/performance-practice/capacity-planning/README.md).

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
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Margit's Standing Order</a></td><td>Why a cheaper roll can cost more</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Thirty Days in a Row</a></td><td>How to read the right number off a row of days</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Bela's Bill on a Sunday</a></td><td>What a promise in money buys on a quiet day, and what's lost in the evening</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">The Ward That Moved Away</a></td><td>What a promise does when the guests are gone, and how four small ones help</td></tr>
    <tr><td nowrap><code>ID-05</code></td><td><a href="#id-05">From Rolls to Computers</a></td><td>Which part of a cloud bill is the roll, the baker and the order</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 17 minutes</td></tr>
    <!-- Commitment Types -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Commitment Types</h3>
    <h8>What you sign</h8></td>
    <td nowrap><code>CT-06</code></td><td><a href="#ct-06">Spend, Machine & Resource Commitments</a></td><td>What stays valid when the machine, its type or its country changes</td></tr>
    <tr><td nowrap><code>CT-07</code></td><td><a href="#ct-07">On-Demand Capacity Reservations</a></td><td>Why "reserved" can mean a cheaper price or a free machine, and rarely both</td></tr>
    <!-- Commitment Sizing -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Commitment Sizing</h3>
    <h8>How much to promise</h8></td>
    <td nowrap><code>CS-08</code></td><td><a href="#cs-08">Break-Even Utilization</a></td><td>From a discount to the hours that a machine must run</td></tr>
    <tr><td nowrap><code>CS-09</code></td><td><a href="#cs-09">Load Duration Curve</a></td><td>How to find the level for a whole fleet in one step</td></tr>
    <tr><td nowrap><code>CS-10</code></td><td><a href="#cs-10">Utilization vs Coverage</a></td><td>Two percentages that pull apart, and which one to give up</td></tr>
    <!-- Commitment Portfolio -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Commitment Portfolio</h3>
    <h8>How long, and in how many parts</h8></td>
    <td nowrap><code>CP-11</code></td><td><a href="#cp-11">One-Year vs Three-Year Terms</a></td><td>How many months the need must last before three years pay</td></tr>
    <tr><td nowrap><code>CP-12</code></td><td><a href="#cp-12">Commitment Laddering</a></td><td>Four promises that end in turn, and what the slow start costs</td></tr>
    <tr><td nowrap><code>CP-13</code></td><td><a href="#cp-13">Rightsizing Before Commitment</a></td><td>What happens if you promise first and tidy up later</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 25 minutes</td></tr>
    <!-- Matched Hour -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Matched Hour</h3>
    <h8>One hour in slow motion</h8></td>
    <td nowrap><code>MH-14</code></td><td><a href="#mh-14">Discount Application Order</a></td><td>In which order the promise is used up, and what happens at the full hour</td></tr>
    <tr><td nowrap><code>MH-15</code></td><td><a href="#mh-15">Price Entry & Purchase Request</a></td><td>What the price list says about one machine, and what you send to sign</td></tr>
    <tr><td nowrap><code>MH-16</code></td><td><a href="#mh-16">Commitment Rows in the Cost Report</a></td><td>Four kinds of rows that together make one hour</td></tr>
    <!-- Cost Curve -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Cost Curve</h3>
    <h8>How wrong one may be</h8></td>
    <td nowrap><code>CC-17</code></td><td><a href="#cc-17">Cost Around the Best Level</a></td><td>Why ten percent off the best level costs almost nothing, and the average a lot</td></tr>
    <tr><td nowrap><code>CC-18</code></td><td><a href="#cc-18">Load Drop During the Term</a></td><td>What three kinds of signature are worth if the load falls in month five</td></tr>
    <tr><td nowrap><code>CC-19</code></td><td><a href="#cc-19">Upfront Payment & Implied Interest</a></td><td>Which interest rate hides in the price for paying everything today</td></tr>
    <!-- Exits & Agreements -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Exits & Agreements</h3>
    <h8>When the promise no longer fits</h8></td>
    <td nowrap><code>EX-20</code></td><td><a href="#ex-20">Ways Out of a Commitment</a></td><td>What can be returned, sold, exchanged, or only waited out</td></tr>
    <tr><td nowrap><code>EX-21</code></td><td><a href="#ex-21">Committed Spend Contracts</a></td><td>A yearly minimum for the whole company, and who pays if it isn't reached</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>Three signatures</h8></td>
    <td nowrap><code>RC-22</code></td><td><a href="#rc-22">Lyft & Its AWS Minimum, 2020</a></td><td>A floor for three years, and a business that stops in the second</td></tr>
    <tr><td nowrap><code>RC-23</code></td><td><a href="#rc-23">Kaltura's Unused Commitment, 2024</a></td><td>What an empty promise looks like in a yearly report</td></tr>
    <tr><td nowrap><code>RC-24</code></td><td><a href="#rc-24">Atlassian's Savings Plan Button</a></td><td>How one company buys in small steps, and why its target isn't yours</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 9 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>A calculator</h8></td>
    <td nowrap><code>BY-25</code></td><td><a href="#by-25">Commitment Calculator in Five Steps</a></td><td>From thirty numbers to a ladder, in five small programs</td></tr>
    <tr><td nowrap><code>BY-26</code></td><td><a href="#by-26">Exercises</a></td><td>Four questions from easy to hard, with answers that ran</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Looking things up</h8></td>
    <td nowrap><code>RF-27</code></td><td><a href="#rf-27">What People Get Wrong</a></td><td>Eight sentences that sound right</td></tr>
    <tr><td nowrap><code>RF-28</code></td><td><a href="#rf-28">Formulas & Glossary</a></td><td>Seven sums and the words of the page</td></tr>
    <tr><td nowrap><code>RF-29</code></td><td><a href="#rf-29">Sources</a></td><td>Price files, contracts and filings, with their dates</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A canteen, a baker and thirty days. No computer needed.

<a id="id-01"></a>
## `ID-01` Margit's Standing Order
<!-- The Idea | A scene | Why a cheaper roll can cost more -->
Margit runs the canteen of a small hospital. Every morning Bela, the baker, brings cheese rolls. She calls him at six, says how many she needs, and pays 1 dollar for each.

![Bread rolls lying in rows on wooden racks](./figures/bread-rolls.jpg)
*Figure 1: Rolls on their racks. They're baked in the night, before anybody knows how many guests will come. Photo: Kerstin Riemer, [CC0](https://creativecommons.org/publicdomain/zero/1.0/), [source](https://commons.wikimedia.org/wiki/File:Bread-rolls.jpg). Scaled down.*

One day Bela makes an offer. If Margit signs a standing order for a year, he can plan his night and buy his flour early. So a roll from the standing order costs 72 cents. That's 28 % less. The other side of the deal: the order comes every single day, also on a Sunday when hardly anybody eats in the canteen, and Margit pays for every roll in it. A roll that's left in the evening goes into the bin. If a day needs more rolls than the order brings, she buys the extra ones as before, for 1 dollar each.

![Margit stands behind the counter of her canteen. Bela the baker offers her a standing order: 72 cents a roll instead of a dollar, but every day, for a year. A paper on the counter has one empty line: how many?](./figures/offer.svg)
*Figure 2: The price is on the paper. The only number that Margit has to find herself is how many.*

Ten rolls would be easy to promise. A thousand would be madness. The right number lies between them, and most people guess the average day. It's the wrong guess.

<a id="id-02"></a>
## `ID-02` Thirty Days in a Row
<!-- The Idea |  | How to read the right number off a row of days -->
Margit has a notebook with the last thirty days. On a weekend about 100 people come, on a weekday 200 or more, and on five days the nursing school eats there too and she needs 480 to 560 rolls. She cuts the pages out and lays them in a row, the busiest day first.

![Thirty columns in a row, from 560 rolls on the left down to 100 on the right. A line lies at 200 rolls. The 22 columns on the left reach it, the 8 weekend days on the right stay below it, and the gap up to the line is marked as rolls thrown away](./figures/row.svg)
*Figure 3: Margit's thirty days, the busiest first. The line can rise as long as enough days still reach it. At 200 rolls, 22 of 30 do. Computed by step1.py.*

Now she doesn't ask about the whole order. She asks about **one roll at a time**.

- **Roll number 100** is eaten on all 30 days. Bought each morning it costs 30 dollars a month. In the order it costs 30 times 72 cents, which is $21.60. Into the order.
- **Roll number 200** is eaten on 22 days. That's 22 dollars against $21.60. Just worth it.
- **Roll number 201** is eaten on 21 days. 21 dollars against $21.60. It stays out.
- **Roll number 300** is eaten on 5 days. Five dollars against $21.60. Far out.

So Margit orders 200. A roll belongs in the order if it's eaten on more than 72 of 100 days, **because it costs 72 of 100 cents**. That's the whole rule.

With 200 rolls in the order her month costs $6,615 instead of $7,600. With the average day, 253 rolls, it would cost $6,902. The average is pulled up by five busy days, and the order has to be paid on all thirty.

Look at the weekends, too. On those 8 days, 695 rolls go into the bin in all, and the order is still right. **When days differ this much, an order that never leaves anything over is too small.**

<a id="id-03"></a>
## `ID-03` Bela's Bill on a Sunday
<!-- The Idea |  | What a promise in money buys on a quiet day, and what's lost in the evening -->
After a while Bela makes the deal softer. Margit no longer has to promise rolls. She promises **money**: 144 dollars a day, the price of her 200 rolls. For that she may take what she likes from his list, at the lower prices of the order: rolls with 28 % off, pretzels with 20 % off, cake with 15 % off. In the evening Bela writes the bill, and he does it in Margit's favor: what has the largest discount is counted first.

On a weekday that changes nothing. The rolls alone use up the 144 dollars. But look at a Sunday.

![Four pictures. On Sunday morning Bela notes 144 dollars, due whatever happens. In the evening he first counts 100 rolls, 72 dollars, and 72 are left. Then 40 pretzels for 32 dollars and 10 pieces of cake for 17. At midnight 23 dollars are left, and he crosses them out](./figures/bill.svg)
*Figure 4: The promise is used from the largest discount to the smallest. What's left at midnight is gone, and Monday starts with 144 dollars again.*

| What Margit took on Sunday | Normal price | In the order | Left of the 144 |
|---|---:|---:|---:|
| 100 cheese rolls | $100 | $72 | $72 |
| 40 pretzels | $40 | $32 | $40 |
| 10 pieces of cake at $2 | $20 | $17 | $23 |
| nothing more | | | **$23 lost** |

"Can I have the 23 dollars on Monday?" asks Margit. No. Bela baked on Sunday, and his oven was hot on Sunday. **Each day has its own 144 dollars, and nothing can be carried over.** Still, the day wasn't a disaster. At normal prices it would have cost 160 dollars.

<a id="id-04"></a>
## `ID-04` The Ward That Moved Away
<!-- The Idea |  | What a promise does when the guests are gone, and how four small ones help -->
Margit signed on January 1. In May a ward of the hospital moves to another town, and with it three of ten guests. A quiet weekday now needs 140 rolls instead of 200.

![Three pictures. In January Margit signs an order of 200 rolls a day until December. In May the ward moves out. In June Bela still brings 200 rolls every morning, 140 are eaten and 60 are thrown away](./figures/ward.svg)
*Figure 5: The guests can leave in May. The order stays until December.*

Bela isn't being mean. He gave the discount because he could count on the year. The order still beats no order, by 178 dollars a month. But an order of 150 rolls would now save $675 instead, and Margit has to watch the difference go into the bin until New Year.

How could she have been safer? Not by promising nothing. She could have had **four small orders of 50 rolls**, each for a year, signed one season after another. If she had begun in the spring of the year before, all four would hang on her wall in January and bring the same 200 rolls. But every three months one of them ends, and Margit looks at her notebook before she signs it again. The price of this: while she collects the four papers, she pays the normal price for the rest.

![Three pictures. Four papers of 50 rolls hang on the wall, and each ends in another season. In May the ward moves out. At the end of June the paper that ends is not signed again, and 150 rolls come](./figures/quarters.svg)
*Figure 6: The same promise, cut into four. The question "still so many?" comes back every three months instead of once a year.*

<a id="id-05"></a>
## `ID-05` From Rolls to Computers
<!-- The Idea |  | Which part of a cloud bill is the roll, the baker and the order -->
A shop on the internet needs many computers in the afternoon and few at night. It rents them from a cloud, and the cloud has two prices, like Bela: one for whoever comes today, and a lower one for whoever promises for a year.

![Two rows of boxes, each pair joined by an arrow: cheese roll and one hour of computing, Bela and the cloud, the call at six and the normal price, the standing order and the commitment, thirty pages in a row and the hours of a year, the 23 dollars and the unused hour](./figures/cloud.svg)
*Figure 7: Each thing in the canteen has its counterpart. Only the clock is faster: the cloud closes its bill every hour, not every day.*

| Word | In the canteen | In plain words |
|---|---|---|
| **On demand** | the call at six in the morning, 1 dollar | rent now, stop when you like, pay the normal price |
| **Commitment** | the standing order | a promise to pay for a fixed amount, every hour, for a long time |
| **Term** | "for a year" | how long the promise lasts. Clouds offer one year or three |
| **Discount** | 28 cents | how much cheaper an hour is inside the promise |
| **Break-even** | 72 of 100 days | the point from which the promise is the cheaper way |
| **Utilization** | how much of the order was eaten | which part of the promise you really used |
| **Coverage** | how many of all eaten rolls came from the order | which part of what you used had the lower price |

**Where the picture stops being true.** A roll from Sunday can be eaten on Monday if you aren't picky. An hour of computing can't: when it's over, it's gone. A canteen has 30 days in a month, a cloud counts about 8,760 hours in a year. And there's one difference that surprises people. Bela's order puts 200 real rolls on the counter. Most promises to a cloud are about the **price only**. They don't keep a computer free for you. For that there's a separate thing, and Level 2 shows it.

**Where you've met it.** A yearly ticket for the bus, a gym membership, a phone contract. With each of them you ask Margit's question: how often do I have to go before the membership is cheaper than single tickets?

**In one breath**: a promise makes each roll cheaper, but you pay for every one, eaten or not. At 72 cents instead of a dollar, promise only what is eaten on more than 72 of 100 days. And cut the promise into parts that end one after another, because next year is a guess. With computers it's the same, only by the hour.

How does a cloud decide in each hour which computers get the lower price? And what do you sign when you have 3,000 of them?

# Level 2: How it works
The canteen becomes a ticket shop called Marola. It sells tickets for concerts, and its computers are busy in the afternoon and quiet at night. Bela's list has turned into a price list with thousands of rows, and nobody writes the bill by hand. Margit's roll becomes one small unit of computing for one hour. Her 200 rolls become 7,500 such units, her 144 dollars a day become $259.20 an hour, and her thirty days become the hours of a year.

You need these words. A **vCPU** is the unit in which clouds sell computing: one processor thread, a share of a real processor. A **machine** here is a rented computer with 4 vCPUs. There are smaller things to rent, too: a **container** is a packed program for which the cloud finds a computer, and a **function** is a piece of program that runs only when it's called. Marola uses mostly machines, and a few of the other two. **List price** is the normal, public price, the one for renting on demand. A **commitment** is any promise with a discount. The three large clouds, AWS (Amazon), Azure (Microsoft) and Google Cloud, sell it under several names: **savings plan** (AWS, Azure), **reserved instance** or **reservation** (AWS, Azure), **committed use discount** (Google).

![A diagram from left to right: machines, containers and functions send their hours to the meter. The meter gives them to the matcher, which holds the commitments and the price list. The matcher writes rows at the lower price, rows at list price and the unused rest into the bill](./figures/parts.svg)
*Figure 8: A commitment never touches a machine. It's a line in the billing system that turns some hours into cheaper ones afterwards.*

1. Marola's machines run. No machine knows whether it's "reserved".
2. The **meter**, a program of the cloud, writes down who ran for how long in each hour.
3. For each hour that's over, the **matcher** takes over. That's our name here for the part of the billing program that lays the promise of that hour over the usage, the largest discount first.
4. What the promise pays for gets the lower price. The rest gets list price.
5. If the promise is larger than the usage, the rest of it is paid and lost.
6. Everything lands on one bill. The next hour starts again with the full promise.

## Reference shop
| Parameter | Value | Origin |
|---|---|---|
| Computers at night (03:00 to 04:00) | 6,009 vCPU | calc |
| on average | 12,000 vCPU, that's 3,000 machines | set |
| at the peak (15:00 to 16:00) | 19,883 vCPU | calc |
| List price | $0.048 per vCPU and hour, $0.192 per machine | set, AWS's price for the type it calls m6i.xlarge: a general-purpose machine (m) of the 6th generation with an Intel processor (i), size xlarge [[6]](#r6) |
| Discount for one year | 28 %, so $0.03456 per vCPU and hour | set, Google's flexible commitment for most machine types [[15]](#r15) |
| Discount for three years | 46 %, so $0.02592 | set, the same source |
| Marola's promise | 7,500 vCPU × $0.03456 = **$259.20 an hour**, one year | set |
| Computing at list price | $420,451 a month of 730 hours | calc, from the 24 hourly values of step3.py. With a round 12,000 vCPU it's $420,480 |
| Whole cloud bill at list price | $12 M a year. About $5.4 M of it is computing, the rest is storage, databases, network and other services | set |
| A contract for the whole bill | at least $10 M a year, for 6 % off | set, used in [Committed Spend Contracts](#ex-21) |
| Smaller services, in each hour | containers $30 and functions $10 at list price, 20 % and 15 % off | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude. The daily curve is the same every day, and it's written down in [step3.py](./build/step3.py). All sums about the level of the promise count the machines alone. The containers and functions come back in Level 3, where the promise looks for something to pay for at night.

<a id="ct-06"></a>
## `CT-06` Spend, Machine & Resource Commitments
<!-- Commitment Types | What you sign | What stays valid when the machine, its type or its country changes -->
Margit's first deal named rolls, the second one named dollars. Clouds sell both, and the difference shows on the day on which you want something else.

| | You promise | It follows when you change | Discount for one year, nothing paid in advance |
|---|---|---|---|
| **Spend, for all computing**: AWS Compute Savings Plan | dollars per hour | size, type, region, also to containers and functions [[2]](#r2) | 26.5 % for the reference machine [[6]](#r6) |
| **Spend, for one machine family**: AWS EC2 Instance Savings Plan | dollars per hour for one family in one region | size and operating system, such as Windows or Linux [[2]](#r2) | 33.8 % [[10]](#r10) |
| **Spend**: Google flexible commitment | dollars per hour | machine type and region, also to its container services | 28 % for most types [[15]](#r15) |
| **Resources**: Google resource commitment | an amount of vCPUs and memory of one machine series in one region | size within the series | not compared here. Up to 55 % over the terms [[15]](#r15) |
| **Machines**: AWS Reserved Instance, Azure reservation | a number of machines of a type | size within the family, if it's a regional one and the type allows it [[18]](#r18) | Azure 38.3 % for a machine of the same size [[14]](#r14) |

A **region** is a group of data centers in one part of the world, such as Virginia or Ireland. It consists of several **zones**, which are data centers that fail separately. And a **family** is a line of machines with the same processor and different sizes.

The rule behind the table: **the more exactly you say what you'll use, the cheaper it gets.** In AWS's price files the family plan of the reference machine costs $0.12701 an hour, the free one $0.14106 [[6]](#r6)[[10]](#r10). Over a year that's 0.01405 × 8,760 = $123.08 per machine for the freedom to change. But if you leave the family, the family plan stays behind and has to be paid, and the new machine pays list price. With the free plan it would have been covered. So each month that's left costs you 0.192 × 730 = $140.16 more, if the new machine has the same price. Less than one month eats the advantage of a whole year:

```text
$ python3 plans.py flex
freedom costs 123.08 a year, a month at list price 140.16: 0.9 months
```

If you might move to a newer processor within the year, take the plan that comes along. The narrow one is for machines that nobody will touch, and for a family that you'd buy again tomorrow.

Sources: [[2]](#r2)[[6]](#r6)[[10]](#r10)[[14]](#r14)[[15]](#r15)[[18]](#r18)

<a id="ct-07"></a>
## `CT-07` On-Demand Capacity Reservations
<!-- Commitment Types |  | Why "reserved" can mean a cheaper price or a free machine, and rarely both -->
Bela's order brings real rolls. A savings plan brings none. If the data center is full, your promise doesn't get you a machine, and AWS says so in one sentence: savings plans don't provide capacity reservations [[3]](#r3).

Whoever needs the certainty buys something else, a **capacity reservation**: so many machines of one type, in one zone, kept free for you.

| | Commitment | Capacity reservation |
|---|---|---|
| What it changes | the price | whether a machine is there |
| What it costs | the promise, at a discount | list price, from the first second, used or empty [[21]](#r21) |
| How long | one or three years | as long as you like, if it starts at once. One that's ordered for a later date has a duration of its own, and leaving early can cost a fee [[20]](#r20) |
| When you take it | always, for what runs anyway | for the night of the big sale, or the rebuild after a disaster |

They fit together. The reservation has no discount of its own. But if a savings plan has something left in an hour, it lowers the price of the reservation, too, first of the machines that run in it, then of the empty places [[21]](#r21). One old product does both: a **zonal** Reserved Instance, bound to one zone, gives a discount and holds the place there. The **regional** one is valid in the whole region and gives only the discount [[18]](#r18)[[20]](#r20).

How a full data center feels from the outside, and what else helps, is told in [Virtual Machines](../../compute/virtual-machines/README.md).

Sources: [[3]](#r3)[[18]](#r18)[[20]](#r20)[[21]](#r21)

<a id="cs-08"></a>
## `CS-08` Break-Even Utilization
<!-- Commitment Sizing | How much to promise | From a discount to the hours that a machine must run -->
One machine, one question: does it run in enough hours of the year? Margit's rule needs one line.

**break-even = price with the promise / list price = 1 − discount**

At 28 % off that's 0.03456 / 0.048 = 0.72. A vCPU that runs more than 72 % of the hours belongs in the promise. In a day that's 17.3 hours, in a month of 730 hours 525.6. The larger the discount, the less it has to run:

| Discount | Must run | Hours a day | Who gets there |
|---:|---:|---:|---|
| 15 % | 85 % | 20.4 | only what never stops |
| 28 % | 72 % | 17.3 | a service that rests at night, but not for long |
| 46 % | 54 % | 13.0 | something that runs from morning to evening, every day of the week |
| 60 % | 40 % | 9.6 | an office machine, but only if it runs on Saturday and Sunday, too |

A machine for developers that runs from 8 to 18 o'clock on five days has 50 of 168 hours, or 30 %. No discount in this table is enough. Turning it off in all the other hours, nights and weekends, saves 70 % and needs no signature.

It doesn't have to be the **same** machine that runs. A hundred machines may come and go. What counts is whether in that hour at least so many were there.

<a id="cs-09"></a>
## `CS-09` Load Duration Curve
<!-- Commitment Sizing |  | How to find the level for a whole fleet in one step -->
Marola doesn't have thirty pages but thousands of hours, and the trick stays the same: sort them from the busiest to the quietest. The result is called a **load duration curve**. It says for each amount of computing in how many hours at least so much was needed.

![A staircase that falls from 19,883 vCPU on the left to 6,009 on the right, over the share of the hours. A vertical line at 72 percent meets the step at 7,299 vCPU. What lies above that level is bought at list price](./figures/duration.svg)
*Figure 9: Go to 72 % on the lower axis, up to the curve, and left to the level: 7,299 vCPU. Each step is two hours of the day, one on the way up and one on the way down. Computed by step3.py.*

Read it for four single vCPUs, like Margit's rolls:

```text
$ python3 plans.py hand
vCPU no.   runs in   promised   bought by the hour
   6,000  24 of 24 h    0.8294       1.1520
   7,299  18 of 24 h    0.8294       0.8640
   8,000  16 of 24 h    0.8294       0.7680
  12,000  12 of 24 h    0.8294       0.5760
```

The vCPU with the number 7,299 runs in 18 of 24 hours. Bought by the hour it costs 18 × 0.048 = $0.8640 a day, and in the promise 24 × 0.03456 = $0.8294. Number 8,000 runs in 16 hours and is cheaper by the hour. The border lies between them.

Three mistakes happen here in practice:

- **Sorting days or months instead of hours.** The average of a day hides the night. The clouds settle every single hour.
- **Sorting a month that isn't typical.** Take at least four full weeks without holidays, and look at the year if your business has a season.
- **Sorting everything.** Hours that already run on [spot machines](../spot-instances/README.md), don't get this discount [[3]](#r3). Those are the cloud's leftover machines: very cheap, and the cloud may take them back at short notice. Hours under an older promise are taken. Leave both out.

Sources: [[3]](#r3)

<a id="cs-10"></a>
## `CS-10` Utilization vs Coverage
<!-- Commitment Sizing |  | Two percentages that pull apart, and which one to give up -->
Two numbers stand on every dashboard, and each of them alone can be driven to 100 % by a bad decision.

- **Utilization** = the part of the promise that was used. A tiny promise has 100 %.
- **Coverage** = the part of the usage that got the lower price. A huge promise has 100 %.

```text
$ python3 step3.py
night 6009, average 11999, peak 19883, best level 7299
 level   $ a month    saved   used  covered
     0     420,451        0  100.0%   0.0%
  3000     391,017   29,434  100.0%  25.0%
  6000     361,584   58,867  100.0%  50.0%
  7299     358,303   62,148  96.3%  58.6%
  7500     358,678   61,773  95.5%  59.7%
  9000     362,895   57,556  90.3%  67.7%
 12000     382,689   37,761  81.0%  81.0%
 15000     416,856    3,595  72.7%  90.9%
 18000     463,121  -42,670  65.2%  97.9%
```

Go through the rows. Up to 6,000 vCPU everything is used, day and night, and the saving grows evenly. At 7,299 it's largest: $62,148 a month. Marola took the round number 7,500, uses 95.5 % of it, and saves $61,773, which is 14.7 % of the bill. At the average, 12,000, both percentages say 81 %, which looks tidy on a dashboard, and the saving has shrunk to $37,761. At 18,000 almost everything is covered, and the promise costs $42,670 a month more than having none.

So don't make 100 % utilization a goal, and don't make 100 % coverage one. The goal is the third column, **dollars saved**. For this curve the best point has 96 % utilization and 59 % coverage. A flatter curve has more of both.

<a id="cp-11"></a>
## `CP-11` One-Year vs Three-Year Terms
<!-- Commitment Portfolio | How long, and in how many parts | How many months the need must last before three years pay -->
Three years are much cheaper per hour: 46 % off instead of 28 %. But the third year is the one about which you know least. Compare the ways for one machine, with the list price of one month as the unit.

- **Three years**: 36 × 0.54 = 19.44, whatever happens.
- **One year, signed again each time**: 12 × 0.72 = 8.64 on the first day of each year.
- **On demand**: 1 for each month.

![Three lines over the month in which the need ends. On demand rises evenly. The promise that is signed again each year is a staircase: 8.64, 17.28 and 25.92. The three-year promise is flat at 19.44. It crosses on demand after 19.4 months and the staircase at month 24](./figures/term.svg)
*Figure 10: Three years beat on demand after 19.4 months. They beat the promise that you sign again each year only when a third one is due, after 24 months. Computed by plans.py.*

```text
$ python3 plans.py terms
need ends after   on demand   signed again each year   the same, end known   three years
       12 months       12.00                     8.64                   8.64         19.44
       18 months       18.00                    17.28                  14.64         19.44
       20 months       20.00                    17.28                  16.64         19.44
       24 months       24.00                    17.28                  17.28         19.44
       25 months       25.00                    25.92                  18.28         19.44
       27 months       27.00                    25.92                  20.28         19.44
       36 months       36.00                    25.92                  25.92         19.44
```

By hand: two one-year promises cost 17.28, three cost 25.92, and three years at once cost 19.44, which lies between them. So the three-year promise wins **only if the need lasts longer than two years**. If you know after two years that the end is near, you don't sign a third time but rent the last weeks on demand. The difference, 19.44 − 17.28 = 2.16, pays for 2.16 months, and the border moves to 26.2 months. The usual comparison, 46 % off against no promise at all, says 19 months.

What usually passes that test is the floor of a load that has existed for years: databases, the night level of the main product. What doesn't: a new product, a system that is being rebuilt, and the special processors for AI whose next generation is already announced.

<a id="cp-12"></a>
## `CP-12` Commitment Laddering
<!-- Commitment Portfolio |  | Four promises that end in turn, and what the slow start costs -->
Margit's four papers have a name in finance: a **ladder**. Marola doesn't hold $259.20 an hour in one piece. It holds four parts of $64.80, signed three months apart, and each quarter one of them ends. AWS describes the same thing as "rolling" savings plans, because one after another ends and is replaced: all running plans add up, and with four parts you can take back about a quarter of the promise every three months [[30]](#r30).

![Four bars over two years, one above the other, each a promise of 1,875 vCPU for one year. They end after month 3, 6, 9 and 12 and are signed again. A line marks month 5, in which the load falls, and the next end at month 6](./figures/ladder.svg)
*Figure 11: After any bad day, the next exit is at most three months away.*

The ladder has a price, and it's paid at the start. There's no plan of three months, so whoever has nothing yet and builds it slowly buys a quarter now and stays at list price with the rest:

```text
$ python3 plans.py ladder
saved per month with 1, 2, 3 and 4 parts: 18,396 36,792 55,188 61,773
first year: all at once 741,271, a quarter every three months 516,446, price of the slow start 224,825
```

By hand: 3 × (18,396 + 36,792 + 55,188 + 61,773) = $516,447, and the exact values give $516,446. That's $224,825 less than with everything on the first day. Nearly a third of the year's saving is a lot for a feeling of safety. Two ways to make it smaller:

- **Buy the part that's certain at once.** Marola's night level of 6,000 vCPU has been there for years. Only what lies above it is worth the wait.
- **Build it in three weeks and not in nine months**, if you only want protection from a typing error or a wrong forecast. All parts then end in nearly the same month, so this isn't a ladder.

If you already have promises that end in different months, you have a ladder. Keep it: don't let them all be "tidied up" to the same date.

**The day on which a part ends is quiet.** No machine stops and no error appears. Only the bill rises: with three parts instead of four, Marola saves $55,188 a month instead of $61,773. Azure can buy a successor by itself, but this setting is turned off by default [[36]](#r36). AWS's request for a purchase has no field for it, but it can carry a start in the future [[32]](#r32). So order the successor weeks before, or set an alarm on the end date. Both also mean that somebody has looked at the notebook first.

Sources: [[30]](#r30)[[32]](#r32)[[36]](#r36)

<a id="cp-13"></a>
## `CP-13` Rightsizing Before Commitment
<!-- Commitment Portfolio |  | What happens if you promise first and tidy up later -->
Suppose half of Margit's rolls are only ordered because nobody asked the kitchen. If she first signs for them and then asks, she has a year of rolls that nobody eats. In a cloud it's the same: many machines are larger than their work. Making them fit is called [rightsizing](../rightsizing/README.md).

Say Marola can shrink its fleet by 20 %. The order of the steps decides what that's worth:

| | First shrink, then promise | First promise, then shrink |
|---|---:|---:|
| Load | 80 % | 80 % |
| Promise | 5,839 vCPU | 7,500 vCPU |
| Bill per month | $286,645 | $291,755 |

Both bills are far below today's $358,678. The difference, $5,110 a month, is the promise that's now too large. It's small here because Marola's promise lies low on the curve. With a promise at the level of the average it would be $46,840.

So the order is: turn off what nobody needs, make the rest fit, move what's planned to move, **then** promise. But don't wait for perfection. Each month without a promise costs Marola $61,773 of savings. If the tidying takes a year, promise the part that will remain in any case today.

```mermaid
flowchart TB
    A["Does it run in more than<br/>72 % of the hours?"] -->|no| B["on demand, spot,<br/>or turn it off"]
    A -->|yes| C["Will it be needed for<br/>9 months or more?"]
    C -->|no| B
    C -->|yes| D["Sure for more<br/>than 2 years?"]
    D -->|no| E["term: 1 year,<br/>in several parts"]
    D -->|yes| F["term: 3 years"]
    E --> G["Will the machine family<br/>or region change?"]
    F --> G
    G -->|maybe| H["spend commitment for<br/>all computing"]
    G -->|no| I["family plan<br/>or reservation"]
```
*Figure 12: Four questions for each part of the load, in this order. The 72 % and the 2 years belong to discounts of 28 % and 46 %. Put in your own. The 9 months are 0.72 × 12 = 8.64, rounded up.*

At the end of Level 2 you can read a load, find a level and pick a kind of promise. What you can't do yet is check the bill. In which order did the cloud really use up the $259.20, what does that look like in the export, and what did it cost companies that were wrong by millions?

# Level 3: Under the hood
Now the bill itself: what is settled when, what the rows look like, and what a wrong promise costs. The prices here are the public ones, read on December 23, 2026, for one machine with 4 vCPUs and 16 GiB of memory, type m6i.xlarge at AWS and D4s v5 at Azure, with Linux, in the eastern United States.

```text
$ python3 plans.py prices
AWS m6i.xlarge, list 0.192
  compute plan, 1 year, nothing upfront          0.14106  26.5% off  used in 73.5% of the hours
  compute plan, 1 year, all upfront              0.13166  31.4% off  used in 68.6% of the hours
  machine family plan, 1 year, nothing upfront   0.12701  33.8% off  used in 66.2% of the hours
  machine family plan, 1 year, all upfront       0.11854  38.3% off  used in 61.7% of the hours
  compute plan, 3 years, nothing upfront         0.09737  49.3% off  used in 50.7% of the hours
  compute plan, 3 years, all upfront             0.08836  54.0% off  used in 46.0% of the hours
  machine family plan, 3 years, nothing upfront  0.08709  54.6% off  used in 45.4% of the hours
  machine family plan, 3 years, all upfront      0.07580  60.5% off  used in 39.5% of the hours
Azure D4s v5, list 0.192
  savings plan, 1 year                           0.13167  31.4% off  used in 68.6% of the hours
  reservation, 1 year ($1,038)                   0.11849  38.3% off  used in 61.7% of the hours
  savings plan, 3 years                          0.08836  54.0% off  used in 46.0% of the hours
  reservation, 3 years ($1,993)                  0.07584  60.5% off  used in 39.5% of the hours
```

The last column is the break-even from Level 2. Two things stand out. The wider the choice (compute plan against machine family), the smaller the discount. And Azure's four prices are AWS's four prices **for paying everything in advance**, equal to the fourth digit after the point. Azure's list has only one price for each term [[14]](#r14). The discount isn't one number either: in AWS's file for the one-year compute plan with nothing paid upfront, the 1,402 Linux machine types of this region get between 6 % and 49 %, most of them 27 % or 28 % [[6]](#r6).

Sources: [[6]](#r6)[[7]](#r7)[[8]](#r8)[[9]](#r9)[[10]](#r10)[[11]](#r11)[[12]](#r12)[[13]](#r13)[[14]](#r14)

<a id="mh-14"></a>
## `MH-14` Discount Application Order
<!-- Matched Hour | One hour in slow motion | In which order the promise is used up, and what happens at the full hour -->
This is Bela's Sunday bill, written by a machine. The hour from 03:00 to 04:00 is Marola's Sunday: 6,009 vCPU run, and 7,500 were promised. The machines are the rolls, the containers the pretzels, the functions the cake.

AWS publishes the rule [[1]](#r1):

1. Reserved Instances are laid over the usage first. Then come savings plans for one machine family, then the ones for all computing. The narrow promise goes first, because it has fewer places to go.
2. The account that owns the plan is served first. What's left goes to the other accounts of the company. That's the default. The company can switch it off, or name a group of accounts that comes first or gets it alone.
3. Within that, the usage with the largest saving in percent comes first. If two are equal, the one with the lower price under the plan.
4. It goes on until the usage or the promise is used up. The rest of the usage pays list price, the rest of the promise expires. An hour's commitment can't be carried over.

![Slow motion in eight steps. Boxes: promise of the hour, machines, containers, functions, lost. At 03:00 the promise holds 259.20 dollars. The machines take 207.67, the containers 24.00, the functions 8.50. At 04:00 the last 19.03 expire and the promise is 259.20 again. At 15:00 the machines take everything](./figures/hour.svg)
*Figure 13: The promise runs down a list, from the largest discount to the smallest. The times are Marola's clock. AWS publishes the order, not when its computers do the sums. Values from step4.py.*

| Time | What happens | Left of the promise |
|---|---|---:|
| 03:00 | a new hour, and $259.20 are due whatever happens | $259.20 |
| 03:00 to 04:00 | machines use $288.43 at list price, containers $30, functions $10 | $259.20 |
| settling, first | machines, 28 % off: 288.43 × 0.72 = $207.67 | $51.53 |
| settling, second | containers, 20 % off: 30 × 0.80 = $24.00 | $27.53 |
| settling, third | functions, 15 % off: 10 × 0.85 = $8.50 | $19.03 |
| 04:00 | nothing is left to pay for, $19.03 expire | $0 |
| 04:00 | the next hour starts with $259.20, not with $278.23 | $259.20 |
| 15:00 to 16:00 | machines alone want 954.38 × 0.72 = $687.15 and take it all | $0 |

In the afternoon the promise covers 259.20 / 0.72 = $360 of the machines' list price. The other $594.38, the containers and the functions pay list price. So the containers of the same team are cheaper at night than in the afternoon, and nobody has changed anything. That's why a team can't be billed fairly by looking at its rows alone. [Cost Allocation & Showback](../cost-allocation-showback/README.md) shows who should get the discount.

The wide promise also did something useful: without the containers and functions, $51.53 of the night would have been lost, with them only $19.03.

Google has another order. A commitment for a single service goes before the flexible one, and an older flexible commitment before a newer one. Within one commitment the highest discount comes first, as at AWS. What's still left is spread over its computing services in proportion to what each still spends [[15]](#r15).

Sources: [[1]](#r1)[[15]](#r15)

<a id="mh-15"></a>
## `MH-15` Price Entry & Purchase Request
<!-- Matched Hour |  | What the price list says about one machine, and what you send to sign -->
The price list is a public file, one entry per machine type. This is the whole entry of the reference machine [[6]](#r6):

```json
{
 "rateCode": "BB7BKBSC6NZW7P5B.2UVH39HPDNC399X4",
 "price": "0.14106",
 "LeaseContractLength": "1",
 "LeaseContractLengthUnit": "year",
 "PurchaseOption": "No Upfront",
 "ec2:Location": "US East (N. Virginia)",
 "ec2:InstanceType": "m6i.xlarge",
 "ec2:OperatingSystem": "Linux",
 "ec2:PreInstalledSW": "NA",
 "ec2:PricePerUnit": "0.1920000000",
 "ec2:RateCode": "2UVH39HPDNC399X4.JRTCKXETXF.6YS6EN2CT7",
 "ec2:Tenancy": "Shared",
 "ec2:LicenseModel": "No License required",
 "plc:LeaseContract": "1 year",
 "plc:OS": "Linux"
}
```

`price` is what an hour of this machine takes out of your promise. `ec2:PricePerUnit` is the list price that it replaces. The code `2UVH39HPDNC399X4` stands in both rate codes: it's the machine, and what stands in front of it in the first one is the plan. There's no field for the amount of your promise. The price per hour is the same for $1 and for $10,000 an hour [[3]](#r3).

The request that signs one part of Marola's ladder [[32]](#r32). The offering's number is made up here, the real one comes from the call `DescribeSavingsPlansOfferings`:

```http
POST /CreateSavingsPlan HTTP/1.1
Content-type: application/json

{
  "savingsPlanOfferingId": "7f1c2a54-0000-4000-8000-000000000001",
  "commitment": "64.80000",
  "purchaseTime": 1799056800,
  "clientToken": "marola-ladder-2027-q1"
}
```

- **`commitment` is dollars per hour, at the price of the plan.** This is where the expensive accident happens. Marola wants to cover 1,875 vCPU. At list price that's 1,875 × 0.048 = $90.00 an hour, under the plan 1,875 × 0.03456 = $64.80. Whoever types 90 has promised 39 % too much, because 1 / 0.72 = 1.389. Always multiply by the price of **your** offering: Marola calculates with a round 28 %. With the entry above, 26.5 % off, the same 1,875 vCPU are 468.75 machines × 0.14106 = $66.12 an hour. And whoever types the amount of a **month** has promised it for every hour.
- **`purchaseTime`** lets the plan start later, so a part can follow the one that ends without a gap. 1799056800 is January 4, 2027, 10:00 UTC, counted in seconds since 1970.
- **`clientToken`** makes a repeated request harmless. If the answer gets lost and your program sends the request again, there's still one plan. [Idempotency](../../../apis-backend/correctness-patterns/idempotency/README.md) explains why.
- 64.80 × 8,760 = **$567,648** hang on this one line. The answer is `{"savingsPlanId": "..."}`, and there's no second question.

Sources: [[3]](#r3)[[6]](#r6)[[32]](#r32)

<a id="mh-16"></a>
## `MH-16` Commitment Rows in the Cost Report
<!-- Matched Hour |  | Four kinds of rows that together make one hour -->
Three machines of this type run for one hour, under a small promise of $0.30. This is how the hour appears in AWS's detailed cost export:

```text
$ python3 rows.py
line_item_line_item_type   usage_amount  unblended_cost  effective_cost
SavingsPlanCoveredUsage         2.12675         0.40834             0.3
SavingsPlanNegation            -2.12675        -0.40834
Usage                           0.87325         0.16766
SavingsPlanRecurringFee         1.00000         0.30000
on the invoice 0.46766, at list price 0.57600
```

- **`SavingsPlanCoveredUsage`**: the machine hours that the promise paid for, 0.30 / 0.14106 = 2.12675 of them. The cost column still shows the **list price**, as if there were no plan.
- **`SavingsPlanNegation`**: the same amount with a minus. It takes the row above off the invoice again.
- **`Usage`**: the part of the third machine that wasn't covered, at list price.
- **`SavingsPlanRecurringFee`**: the promise itself. It would also stand there if no machine had run. AWS's manual describes its place in two ways: one page adds it every hour [[22]](#r22), as here, another one puts it on the first day of each billing period [[37]](#r37), and [Cost Allocation & Showback](../cost-allocation-showback/README.md) calculates with that. The month has the same sum either way. Look into your own export before you add up single hours.

The invoice adds up the column `unblended_cost`. But if you add it up for one team without the negation rows, you get the list price, and if you add only the rows with a machine's name, you never see the fee. For the real cost of a machine use the **effective cost** of the covered rows. Those of a promise that was fully used add up to the fee. If they don't, the gap is what was lost.

AWS explains the row types with a small example of the same kind [[22]](#r22). The rows here are computed by `rows.py` from the price entry above.

Sources: [[6]](#r6)[[22]](#r22)[[33]](#r33)[[37]](#r37)

<a id="cc-17"></a>
## `CC-17` Cost Around the Best Level
<!-- Cost Curve | How wrong one may be | Why ten percent off the best level costs almost nothing, and the average a lot -->
Nobody hits the best level exactly. How bad is that? Raise the promise by one vCPU at a level where it runs in a share *u* of the hours. The promise costs 0.03456 more in every hour. In the share *u* it saves 0.048. Together, per hour:

**change of the bill = 0.03456 − u × 0.048**

At the best level *u* is 0.72 and the change is zero. Next to it *u* is nearly 0.72 and the change is nearly zero. So the bottom of the curve is flat:

![A curve of the monthly bill against the promised level. It starts at 420,451 dollars, has a flat bottom around 358,000 between 6,000 and 8,775 vCPU, rises to 382,689 at the average of 12,000, and crosses the starting value again at 15,250](./figures/cost.svg)
*Figure 14: Between 5,975 and 8,775 vCPU the bill is at most 1 % above the cheapest. The average lies on the slope. From 15,250 vCPU on, the promise costs more than it brings. Computed by step3.py and plans.py. The axis of the dollars starts at 340,000.*

```text
$ python3 plans.py flat
at most 1% above the cheapest bill: 5,975 to 8,775 vCPU
at most 2% above the cheapest bill: 5,625 to 9,525 vCPU
costs as much as no promise at all: 15,250 vCPU
```

Three conclusions, and they're worth more than a better forecast:

- **Don't polish the number.** A week of work on the third digit is worth less than signing today: a day without the promise costs 61,773 / 30.4 = $2,032.
- **If in doubt, go low.** The curve is flat on both sides, but the future isn't the same on both sides. A load that grows moves the best level up, and you can buy more any day. A load that falls moves it down, and you can't give back.
- **How flat it is depends on the load.** If the load stands still at night and all day, there's a clear edge, and one vCPU above it is lost in every hour.

![An old windmill by a road. Behind it stands the huge gray cooling tower of a nuclear power plant](./figures/base-load.jpg)
*Figure 15: The cooling tower of the nuclear power plant in Doel, Belgium, behind an old windmill. Photo: Trougnouf, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0), [source](https://commons.wikimedia.org/wiki/File:De_Molen_%28windmill%29_and_the_nuclear_power_plant_cooling_tower_in_Doel,_Belgium_%28DSCF3859%29.jpg). Scaled down.*

Power companies have the same shape of a problem. Their consumers also need little at night and much in the evening, and power can't easily be kept for later. A **base load plant** is defined as one that normally carries all or part of the minimum load and runs continuously [[31]](#r31). It's worth building for the hours that are always there. The peak belongs to plants that cost little when they stand still. Marola's promise is its base load plant, and on demand is its peak.

Sources: [[31]](#r31)

<a id="cc-18"></a>
## `CC-18` Load Drop During the Term
<!-- Cost Curve |  | What three kinds of signature are worth if the load falls in month five -->
This is Margit's ward, with Marola's numbers. For four months everything is normal. From month five on the load is 30 % lower, because a large customer leaves or a team makes its program faster. Three shops have different promises running. The one with four parts built its ladder the year before.

![Three lines of dollars saved, added up over twelve months. Until month four all rise. Then the line for four parts bends least and ends at 576,532, the line for one promise of 7,500 ends at 514,025, and the line for the average of 12,000 turns down and ends below zero, at minus 7,428](./figures/fall.svg)
*Figure 16: The fall doesn't ruin a careful promise. It ruins the one that was signed for the average. Computed by step5.py.*

| Running in January | Saved per month before | Saved per month after | In the whole year |
|---|---:|---:|---:|
| 7,500 vCPU in four parts | $61,773, in month four $62,148 | from $34,916 up to $43,500 | **$576,532** |
| 7,500 vCPU in one piece | $61,773 | $33,367 | $514,025 |
| 12,000 vCPU, the average, in one piece | $37,761 | −$19,809 | **−$7,428** |

By hand for the last row: 4 × 37,761 − 8 × 19,809 = 151,044 − 158,472 = −7,428. A year of promises, and it would have been cheaper to promise nothing.

Look at the first two rows again. The ladder brings $62,507 more, about a month of savings. That's real, but the **level** decided far more than the number of parts. And remember the price of a slow start from Level 2, $224,825. So a ladder pays for itself quickly only if its parts are already there. For a first purchase, a careful level beats a clever calendar.

Someone who works with these promises asks one more question before a fall: **does the load leave, or does it only change?** If a team moves from machines to functions or to another processor, the dollars of a wide plan move along. Only the narrow ones stay behind.

<a id="cc-19"></a>
## `CC-19` Upfront Payment & Implied Interest
<!-- Cost Curve |  | Which interest rate hides in the price for paying everything today -->
Bela would take off a bit more if Margit paid the whole year in January. So do clouds. Is that a good deal? Treat it as a loan: you give the cloud money today and get it back as smaller bills. Which interest does that loan pay you?

```text
$ python3 plans.py interest
1 year: 1,153.34 today, or 12 x 102.97 = 1,235.69. Saves 6.7%, interest 12.9% a year
3 year: 2,322.10 today, or 36 x 71.08 = 2,558.88. Saves 9.3%, interest 6.4% a year
```

By hand for the one-year plan: today 0.13166 × 8,760 = $1,153.34. Or twelve bills of 0.14106 × 730 = $102.97, together $1,235.69. The difference is $82.35. Your money is tied up for 6.5 months on average, since one bill is saved after each month. 82.35 / 1,153.34 = 7.1 % for 6.5 months is about 13 % for a year.

So for one year the advance pays like an investment with 12.9 % interest, and for three years like one with 6.4 %. The saving in the price list looks larger for three years (9.3 % against 6.7 %), and the interest is half as high, because the money is gone for much longer.

- A company whose cash earns less than that in the bank should take the advance.
- A company that borrows money for more than 6.4 % and less than 12.9 % should take the first and not the second.
- A company that doesn't know whether it will exist in two years should pay nothing in advance. What was paid in advance doesn't come back if the machines aren't needed.

Ask the finance team, not the engineers: this question has nothing to do with computers.

Sources: [[6]](#r6)[[7]](#r7)[[8]](#r8)[[9]](#r9)

<a id="ex-20"></a>
## `EX-20` Ways Out of a Commitment
<!-- Exits & Agreements | When the promise no longer fits | What can be returned, sold, exchanged, or only waited out -->
Before you sign, read how you get out again. The rules differ more than the prices do. State of December 2026:

| Promise | Way out |
|---|---|
| AWS savings plan | return it within 7 days **and** in the same calendar month, if it's at most $100 an hour, at most 10 times a year [[4]](#r4)[[5]](#r5). After that, none |
| AWS Standard Reserved Instance | sell it on AWS's marketplace once it has been active for 30 days and while at least a month is left. AWS keeps 12 % of the upfront price you ask, you need a bank account in the United States, and one bought with a volume discount can't be sold [[19]](#r19) |
| AWS Convertible Reserved Instance | exchange it for another one of equal or higher value, no sale [[19]](#r19)[[34]](#r34) |
| Azure reservation | exchange it. But one that's bought after February 1, 2027 can't be exchanged anymore if savings plans cover the service, as they do for virtual machines. One that was bought before can be exchanged one last time. Or give it back, for at most $50,000 of canceled promises in 12 months. There's no fee at the moment, but Microsoft writes that there might be one of 12 % in the future [[17]](#r17) |
| Azure savings plan | none, all purchases are final [[35]](#r35). But a reservation can be traded in for one [[17]](#r17) |
| Google commitments | none, you pay until the end [[15]](#r15)[[16]](#r16) |

Look at the first row with Marola's ladder in mind. One plan of $259.20 an hour is above the limit and can't be returned even a minute later. Four plans of $64.80 can. **And the day of the month matters**: a plan that's bought on January 31 can be returned until midnight UTC, one from February 1 for a week. So buy early in the month, in parts below $100, and look at the bill the next day.

During a move to another cloud or another type of machine, sort the promises by this table first. Wide ones follow. Those that can be sold or exchanged need somebody with the time to do it. All others get an end date in the calendar, and the move is planned around it: what still runs on the old side runs on machines that are paid for anyway.

Sources: [[4]](#r4)[[5]](#r5)[[15]](#r15)[[16]](#r16)[[17]](#r17)[[19]](#r19)[[34]](#r34)[[35]](#r35)

<a id="ex-21"></a>
## `EX-21` Committed Spend Contracts
<!-- Exits & Agreements |  | A yearly minimum for the whole company, and who pays if it isn't reached -->
Large customers sign one more paper: at least so many dollars in total, for years, against a discount on everything. The discounts aren't public. The promises are, if the company sells shares. In their filings to the American stock regulator they had to write it down:

| Company | Promise | If it isn't reached |
|---|---|---|
| Snap, 2017, Google | at least $400 M in each of 5 years. In the first four, up to 15 % may be moved to the next year [[23]](#r23) | "we are required to pay the difference" |
| Pinterest, 2017, AWS | at least $750 M until July 2023, of it $125 M until June 2018 [[24]](#r24) | pay the difference |
| Lyft, 2019, AWS | at least $300 M from January 2019 to December 2021, at least $80 M in each of the three years [[25]](#r25) | may have to pay the difference |

What does the sentence "pay the difference" do to a bill? Marola signs for at least $10 M a year and gets 6 % off everything. At list price it uses $12 M a year, of which computing is less than half.

![Two lines of dollars paid against usage at list price in millions a year. Without a contract the line rises evenly. With the contract it's flat at 10 million up to a usage of 10.64 and then rises a little below the other. Below 10 million the contract is the more expensive line](./figures/agreement.svg)
*Figure 17: The contract turns the left part of the bill into a floor. Marola stands at 12, and the edge of the floor is at 10.64. Computed by plans.py.*

```text
$ python3 plans.py agreement
usage at list price   with 6 % off   paid   without the agreement
         12.00 M          11.28 M  11.28 M          12.00 M
         10.64 M          10.00 M  10.00 M          10.64 M
          9.00 M           8.46 M  10.00 M           9.00 M
          8.51 M           8.00 M  10.00 M           8.51 M
still open to saving after the promise for machines: 0.58 M
good year 0.72 M better, bad year 1.49 M worse: pays if a bad year is rarer than 33%
```

- **The floor lies nearer than it looks.** The 6 % off lower the bill, too. So $10 M are reached at a usage of 10 / 0.94 = $10.64 M, only 11 % below today's.
- **On the floor, saving saves nothing.** If Marola also signs its promise for the machines, the bill falls to (12 − 0.741) × 0.94 = $10.58 M. Only $0.58 M are left until the floor. Each dollar that a team saves after that is paid as the difference. So the order is: first tidy up and buy the savings plans, then sign the minimum for what's left.
- **The bet has odds.** A good year brings $0.72 M. A year in which the bill would be 20 % below the promise, $8 M, costs $1.49 M more than having no contract. So the contract pays if such a year comes less often than one in three. For a young company it's not that rare.

What helps is in the clauses, and Snap's filing has two of them: a part that may move into the next year, and the option to ask for a smaller minimum if revenue falls sharply [[23]](#r23). A clause like that costs nothing on the day of signing.

Sources: [[23]](#r23)[[24]](#r24)[[25]](#r25)

<a id="rc-22"></a>
## `RC-22` Lyft & Its AWS Minimum, 2020
<!-- Real Cases | Three signatures | A floor for three years, and a business that stops in the second -->
**What people saw.** Lyft arranges rides by app, and its software runs at AWS. From March 2020 on, the pandemic led to what its yearly report calls a severe decrease in the number of rides. In the second quarter 8.7 million people used Lyft at least once, 60 % fewer than the 21.8 million of a year before [[26]](#r26).

**What happened inside.** In January 2019 Lyft had promised AWS at least $300 million for the three years until December 2021, and at least $80 million in each of them. If it didn't reach the minimum of a year, it might have to pay the difference. With fewer rides its software had less to do: the fees for web hosting that support the platform fell by $43.4 million in 2020, and the report names the lower number of rides as the reason [[26]](#r26).

![A timeline from 2019 to 2026. January 2019: at least 300 million dollars until December 2021. March 2020: rides fall. May 2020: the end moves to June 2022, the sum stays. December 2020: 240.6 million paid. February 2022: new promise of at least 350 million until January 2026](./figures/lyft.svg)
*Figure 18: The promise wasn't made smaller. It was made longer. Dates and sums from Lyft's filings.*

**The value that mattered.** Not the $300 million but the time. In May 2020 the two companies changed the contract: it now ran until June 2022, "with no change to the aggregate commitment amounts" [[26]](#r26). Spread evenly, that's 300 / 36 = $8.3 million a month before and 300 / 42 = $7.1 million after. The report doesn't say why the contract was changed. The date and the decline stand next to each other, and the link between them is our reading.

**How it went on.** By the end of 2020 Lyft had paid $240.6 million, about $10 million a month. So over the two years it was above the average of its promise, in spite of the pandemic. In February 2022 it signed again: at least $350 million until January 2026, at least $80 million in each of the four years [[27]](#r27). That's $7.3 million a month if you spread it evenly. The new floor is lower per month than the first one.

In Margit's words: the ward moved out, and she and Bela agreed that a year's rolls may also be eaten in fourteen months.

Sources: [[26]](#r26)[[27]](#r27)

<a id="rc-23"></a>
## `RC-23` Kaltura's Unused Commitment, 2024
<!-- Real Cases |  | What an empty promise looks like in a yearly report -->
**What people saw.** Kaltura sells video software to companies. In its yearly report for 2024, among salaries and insurance, there's a line that was empty the year before [[28]](#r28):

| General and administrative expenses, in thousands | 2024 | 2023 |
|---|---:|---:|
| Employee compensation | $32,284 | $35,871 |
| Professional fees and insurance | 4,329 | 4,510 |
| **Unused cloud hosting commitment expense** | **1,312** | **–** |
| Total, with the lines left out here | $46,009 | $48,718 |

**What happened inside.** Kaltura had promised a minimum to one of its providers of cloud hosting, and then decided not to use that provider's service. In another place the report speaks of ending the promise. The money was due all the same. The company **accelerated** the expense: what would have been spread over the rest of the contract was booked in 2024, since nothing would come back for it. 

**The decision that caused it.** Not the size of the promise but its **provider**. A promise to one cloud is worth nothing in another. The report doesn't name the provider, the whole amount of that promise, or the reason for the decision.

**How large it was.** $1.3 million are 2.9 % of the $46.0 million that Kaltura spent on administration that year. At the end of 2024 it had further promises of $57.3 million for 2025 and 2026, mostly for cloud and other services. Whether something was changed in the way it signs them isn't in the report.

In Margit's words: she changed the baker, and the old one still has her signature.

Sources: [[28]](#r28)

<a id="rc-24"></a>
## `RC-24` Atlassian's Savings Plan Button
<!-- Real Cases |  | How one company buys in small steps, and why its target isn't yours -->
**What people saw.** Atlassian makes software for teams, such as Jira, and its use of AWS grew. Its central team for cloud costs bought savings plans whenever coverage fell below its target of 80 %. It described the work itself [[29]](#r29): notice the drop, run queries, decide on an amount, buy it by hand. One or two hours each time, more and more often, and sometimes it took days or weeks until somebody noticed.

**What happened inside.** In all that time the new machines ran at list price. The mistake wasn't in a purchase. It was in the gap between two of them.

**What was changed.** The sums moved into a program and the purchase behind a button:

```mermaid
flowchart LR
    A["Hourly usage of<br/>the last 4 weeks"] --> B["An amount that most<br/>hours reach, for<br/>example 90 %"]
    B --> D["Compare with the<br/>plans that run"]
    D -->|too little| E["Message<br/>or warning"]
    E --> F["Look, press,<br/>bought"]
    D -->|a plan ends within<br/>3 weeks| E
```
*Figure 19: The program does the sums, a person still presses the button. Drawn from Atlassian's description, which tells the message as a plan: the program "should" send it.*

Later it learned to renew plans, to schedule purchases for a later date, and to split one purchase into several. How much Atlassian saves isn't public: the report writes "$X".

**Two things to learn from their query.** They count usage by hour from the cost export, and an hour in which nothing ran has no row there. So they join the result with a full calendar. Without that, a machine that ran on ten days looks as if it had never stopped. And they leave out spot machines, which can't be covered.

**Two things to check before you copy it.** The first is the **unit**. As an example, the report takes the amount that 90 % of the hours reach, $400 an hour, and concludes that $400 an hour can be promised. But its query adds up the unblended cost, and for machines under a plan that's the list price [[22]](#r22). At 28 % off, usage of $400 needs a promise of only 400 × 0.72 = $288. If the load stands still and you promise 400, you pay $400 for what costs $400 without any promise, and the whole discount is gone. It's the accident from [Price Entry & Purchase Request](#mh-15).

The second is the **target**. The report explains its 80 % as the part of the coverable cost that is covered. That's coverage, as on this page, and not utilization. Its formula divides something else: the dollars of the promise, which are at the plan's price, by the coverable cost. With list prices below the line, 80 % then means a promise for 0.80 / 0.72 = 111 % of the average usage. Marola's load shows what each reading does:

```text
$ python3 plans.py cautious
used in 100% of the hours: 6,009 vCPU, 100.0% used, 50.1% covered, saves 58,956
used in  90% of the hours: 6,128 vCPU, 99.8% used, 51.0% covered, saves 59,776
used in  80% of the hours: 6,519 vCPU, 98.8% used, 53.7% covered, saves 61,328
used in  72% of the hours: 7,299 vCPU, 96.3% used, 58.6% covered, saves 62,148
90 % of the hours, dollars not converted: 8,511 vCPU, 92.1% used, 65.3% covered, saves 59,883
80 % coverage by the formula: 13,332 vCPU, 77.1% used, 85.7% covered, saves 23,814
```

The amount that 90 % of the hours reach is a careful choice, if it's converted to the plan's price: $59,776 of $62,148 are 96 % of what's possible, with hardly any waste. Without the conversion Marola would promise 8,511 vCPU, and is lucky, because the bottom of its curve is so flat. The target of 80 % **coverage** is another matter. Marola would need nearly 12,000 vCPU for it, the average, and that gives away more than a third of the saving. By the formula it would be 13,332, and more than 60 % of the saving is gone. Atlassian's usage may well be flatter. A target for coverage can't be copied from another company, because it depends on the shape of the load. The rule with the 72 % can.

In Margit's words: they hung a bell on the bread basket that rings when the order has become too small.

Sources: [[22]](#r22)[[29]](#r29)

# Build your own
The page's sums in five programs, from Margit's thirty days to a year of Marola.

<a id="by-25"></a>
## `BY-25` Commitment Calculator in Five Steps
<!-- Build Your Own | A calculator | From thirty numbers to a ladder, in five small programs -->
You need Python 3.9 or later and nothing else. Put the five files into one folder, with exactly these names, because each uses the ones before it. Open a terminal in that folder and type the line that starts with `$`, without the `$`. `sys.argv` in the programs is what you type after the file's name, and `if __name__ == "__main__"` marks the part that runs only if you start this file yourself.

**Step 1: sort and look.** The whole idea is the function `best`. It walks down the sorted days and stops at the first one that's reached often enough.

```python
"""Step 1: thirty days of a canteen, sorted. How many rolls belong in the standing order?"""
LIST, ORDER = 1.00, 0.72             # dollars per roll: bought today, or promised for a year
WEEKEND = [100, 100, 105, 110, 115, 120, 125, 130]
WEEKDAYS = [200, 205, 210, 215, 220, 225, 230, 235, 240, 245, 250, 255, 260, 265, 270, 280, 290]
COURSES = [480, 500, 520, 540, 560]  # five days on which the nursing school comes, too
DAYS = WEEKEND + WEEKDAYS + COURSES


def best(sizes, rate):
    """The largest order whose last piece is still used in at least `rate` of all days."""
    row = sorted(sizes, reverse=True)
    for rank, size in enumerate(row, 1):
        if rank / len(row) >= rate:
            return size


if __name__ == "__main__":
    print("roll    eaten on    extra costs    order costs")
    for roll in (100, 200, 201, 300):
        days = sum(day >= roll for day in DAYS)
        print(f"{roll:4}  {days:2} of {len(DAYS)} days  {days * LIST:9.2f}  {len(DAYS) * ORDER:13.2f}")
    print(f"average day {sum(DAYS) / len(DAYS):.0f}, smallest day {min(DAYS)}, best order {best(DAYS, ORDER / LIST)}")
```

```text
$ python3 step1.py
roll    eaten on    extra costs    order costs
 100  30 of 30 days      30.00          21.60
 200  22 of 30 days      22.00          21.60
 201  21 of 30 days      21.00          21.60
 300   5 of 30 days       5.00          21.60
average day 253, smallest day 100, best order 200
```

These are the four rolls from Level 1. With 200 the promise wins by 40 cents, with 201 it loses by 60.

**Step 2: don't believe it, try it.** This program knows nothing about sorting. It computes what the whole month costs for every order from 0 to 600.

```python
"""Step 2: the same question without any thinking. Try every order from 0 to 600."""
import sys
from step1 import DAYS, LIST, ORDER, best


def cost(order, sizes, rate=ORDER, price=LIST):
    """What all days cost: the order is paid every day, what's missing is bought at list price."""
    return sum(order * rate + max(0, size - order) * price for size in sizes)


if __name__ == "__main__":
    if "ward" in sys.argv:                           # a ward moves out: three of ten guests are gone
        DAYS = [round(day * 0.7) for day in DAYS]
    average = round(sum(DAYS) / len(DAYS))
    print("order      cost   thrown away")
    for order in (0, 100, 150, 200, 250, average, 300, 400):
        left = sum(max(0, order - day) for day in DAYS)
        print(f"{order:5}  {cost(order, DAYS):8.2f}  {left:6} rolls{'   <- the average day' if order == average else ''}")
    winner = min(range(601), key=lambda order: cost(order, DAYS))
    print("cheapest of all 601 orders:", winner)
    assert winner == best(DAYS, ORDER / LIST)
```

```text
$ python3 step2.py
order      cost   thrown away
    0   7600.00       0 rolls
  100   6760.00       0 rolls
  150   6635.00     295 rolls
  200   6615.00     695 rolls
  250   6870.00    1370 rolls
  253   6901.80    1427 rolls   <- the average day
  300   7580.00    2500 rolls
  400   9240.00    5000 rolls
cheapest of all 601 orders: 200
```

Both ways find 200. The `assert` in the last line would stop the program if they didn't. The last row of the table shows that an order of 400 costs more than no order at all. Now let the ward move out:

```text
$ python3 step2.py ward
order      cost   thrown away
    0   5321.00       0 rolls
  100   4647.00     166 rolls
  150   4646.00     585 rolls
  200   5143.00    1502 rolls
  250   5970.00    2749 rolls
  177   4830.20     996 rolls   <- the average day
  300   6800.00    3999 rolls
  400   8640.00    6679 rolls
cheapest of all 601 orders: 140
```

The old order of 200 rolls still beats having none, by 5,321 − 5,143 = $178 a month. An order of 150 would save $675, and the best is now 140.

**Step 3: from rolls to vCPUs.** Only the load is new. `best` and `cost` stay as they are, because a roll and a vCPU follow the same rule. The formula in `load` is made up: a wave between 6,000 at 03:00 and 20,000 at 15:00, and the exponent 1.466 pulls it down until the average is 12,000. For your own company, a list of hourly numbers takes its place.

```python
"""Step 3: the same two functions, for a ticket shop with thousands of processors."""
from math import cos, pi
from step1 import best
from step2 import cost

PRICE, OFF, MONTH = 0.048, 0.28, 730       # dollars per vCPU and hour, discount, hours in a month
RATE = PRICE * (1 - OFF)


def load(hour, factor=1.0):
    """vCPUs that run on average between hour and hour + 1. Low at 03:00, high at 15:00."""
    minutes = [hour + (m + 0.5) / 60 for m in range(60)]
    curve = [6000 + 14000 * ((1 - cos(2 * pi * (t - 3) / 24)) / 2) ** 1.466 for t in minutes]
    return round(factor * sum(curve) / 60)


def month(level, day):
    """Cost of a month of such days, share of the promise that was used, share of the load it covered."""
    used = sum(min(level, now) for now in day)
    return cost(level, day, RATE, PRICE) * MONTH / 24, used / (level * 24) if level else 1, used / sum(day)


if __name__ == "__main__":
    DAY = [load(hour) for hour in range(24)]
    top = best(DAY, 1 - OFF)
    print(f"night {min(DAY)}, average {sum(DAY) / 24:.0f}, peak {max(DAY)}, best level {top}")
    print(" level   $ a month    saved   used  covered")
    for level in (0, 3000, 6000, top, 7500, 9000, 12000, 15000, 18000):
        dollars, used, covered = month(level, DAY)
        print(f"{level:6}  {dollars:10,.0f} {month(0, DAY)[0] - dollars:8,.0f}  {used:5.1%}  {covered:5.1%}")
```

Its output stands in [Utilization vs Coverage](#cs-10).

**Step 4: the bill of one hour.** The heart is the line with `sorted`: the largest discount first, and if two are equal, the smaller usage. AWS takes the lower price in that case.

```python
"""Step 4: the bill of one hour. The promise is money, and the largest discount gets it first."""
import sys
from step3 import OFF, PRICE, RATE, load

PROMISE = 7500 * RATE                      # $259.20, due every hour


def usage(hour):
    """name, dollars at list price in this hour, discount under the promise"""
    return [("functions", 10.00, 0.15), ("machines", load(hour) * PRICE, OFF), ("containers", 30.00, 0.20)]


def bill(rows, promise):
    """Lines (name, promise used, list price paid), and what is left of the promise."""
    lines = []
    for name, dollars, off in sorted(rows, key=lambda row: (-row[2], row[1])):
        taken = min(promise, dollars * (1 - off))
        lines.append((name, off, taken, max(0.0, dollars - taken / (1 - off))))
        promise -= taken
    return lines, promise


if __name__ == "__main__":
    hour = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    rows = usage(hour)
    lines, left = bill(rows, PROMISE)
    print(f"{hour:02}:00  promise {PROMISE:.2f}")
    for name, off, taken, rest in lines:
        PROMISE -= taken
        print(f"  {name:10} {off:4.0%} off   promise pays {taken:7.2f}, left {PROMISE:7.2f}   at list price {rest:7.2f}")
    paid = 7500 * RATE + sum(line[3] for line in lines)
    print(f"  lost with the end of the hour {left:.2f}")
    print(f"  the hour costs {paid:.2f}, without a promise {sum(row[1] for row in rows):.2f}")
```

```text
$ python3 step4.py 3
03:00  promise 259.20
  machines    28% off   promise pays  207.67, left   51.53   at list price    0.00
  containers  20% off   promise pays   24.00, left   27.53   at list price    0.00
  functions   15% off   promise pays    8.50, left   19.03   at list price    0.00
  lost with the end of the hour 19.03
  the hour costs 259.20, without a promise 328.43
```

```text
$ python3 step4.py 15
15:00  promise 259.20
  machines    28% off   promise pays  259.20, left    0.00   at list price  594.38
  containers  20% off   promise pays    0.00, left    0.00   at list price   30.00
  functions   15% off   promise pays    0.00, left    0.00   at list price   10.00
  lost with the end of the hour 0.00
  the hour costs 893.58, without a promise 994.38
```

At night everything is covered and something is left. In the afternoon the machines take it all, and the hour still costs $100.80 less than without a promise, because 360 − 259.20 = 100.80.

**Step 5: a year in which something happens.** The month five is written into the program, but no strategy may look ahead: the ladder only knows the load of the month before.

```python
"""Step 5: in month five the load falls by 30 %. One promise for a year, or four that end in turn?"""
import sys
from step1 import best
from step3 import OFF, load, month

FALL = 5 if "steady" not in sys.argv else 99        # the month in which it happens
BIG = 12000 if "average" in sys.argv else 7500


def days(now):
    return [load(hour, 0.7 if now >= FALL else 1.0) for hour in range(24)]


def ladder(now, parts):
    """After months 3, 6, 9 and 12 one part ends. Renew it only as far as last month's load asks for."""
    if now > 1 and now % 3 == 1:
        ended = parts.pop(0)
        wanted = best(days(now - 1), 1 - OFF)
        parts.append(max(0, min(ended, wanted - sum(parts))))
    return sum(parts)


if __name__ == "__main__":
    parts, total = [BIG / 4] * 4, [0, 0]
    print("month  no promise |    one  saved |   four  saved")
    for now in range(1, 13):
        plain = month(0, days(now))[0]
        four = ladder(now, parts)
        saved = [plain - month(level, days(now))[0] for level in (BIG, four)]
        total = [a + b for a, b in zip(total, saved)]
        print(f"{now:5}  {plain:10,.0f} | {BIG:6,} {saved[0]:6,.0f} | {four:6,.0f} {saved[1]:6,.0f}")
    print(f"saved in the year: one {total[0]:,.0f}, four {total[1]:,.0f}")
```

```text
$ python3 step5.py
month  no promise |    one  saved |   four  saved
    1     420,451 |  7,500 61,773 |  7,500 61,773
    2     420,451 |  7,500 61,773 |  7,500 61,773
    3     420,451 |  7,500 61,773 |  7,500 61,773
    4     420,451 |  7,500 61,773 |  7,299 62,148
    5     294,313 |  7,500 33,367 |  7,299 34,916
    6     294,313 |  7,500 33,367 |  7,299 34,916
    7     294,313 |  7,500 33,367 |  5,424 42,911
    8     294,313 |  7,500 33,367 |  5,424 42,911
    9     294,313 |  7,500 33,367 |  5,424 42,911
   10     294,313 |  7,500 33,367 |  5,109 43,500
   11     294,313 |  7,500 33,367 |  5,109 43,500
   12     294,313 |  7,500 33,367 |  5,109 43,500
saved in the year: one 514,025, four 576,532
```

In month 7 the first part ends after the fall, and the program signs nothing for it. The level stops at 5,424 because one quarter can't be given back before its time.

**Break it.** Sign for the average, as most people would:

```text
$ python3 step5.py average
month  no promise |    one  saved |   four  saved
    1     420,451 | 12,000 37,761 | 12,000 37,761
    2     420,451 | 12,000 37,761 | 12,000 37,761
    3     420,451 | 12,000 37,761 | 12,000 37,761
    4     420,451 | 12,000 37,761 |  9,000 57,556
    5     294,313 | 12,000 -19,809 |  9,000 20,201
    6     294,313 | 12,000 -19,809 |  9,000 20,201
    7     294,313 | 12,000 -19,809 |  6,000 41,721
    8     294,313 | 12,000 -19,809 |  6,000 41,721
    9     294,313 | 12,000 -19,809 |  6,000 41,721
   10     294,313 | 12,000 -19,809 |  5,109 43,500
   11     294,313 | 12,000 -19,809 |  5,109 43,500
   12     294,313 | 12,000 -19,809 |  5,109 43,500
saved in the year: one -7,428, four 466,904
```

One promise at the average ends the year with a loss. Four parts at the average save $466,904, because the first renewals already correct the wrong level. This is the case for which a ladder is made: **it repairs a mistake that you don't know about yet.**

The other tables of this page come from `python3 plans.py` with one of the words that stand in its first lines, and from `python3 rows.py`. Both lie next to the page. The answers below come from `python3 answers.py 1` to `4` in the folder `build/`.

<a id="by-26"></a>
## `BY-26` Exercises
<!-- Build Your Own |  | Four questions from easy to hard, with answers that ran -->
**1. The pretzels.** Bela gives only 20 % off pretzels. Suppose Margit needed as many pretzels as rolls. How many belong in the order? And with 40 % and 60 % off?

<details><summary>Answer</summary>

At 20 % off a pretzel must be eaten on 80 % of the days, that's 24 of 30. There are only 22 weekdays, so the 24th busiest day is a weekend day with 125.

```text
$ python3 answers.py 1
20% off: must be used on 80% of the days, best order 125
28% off: must be used on 72% of the days, best order 200
40% off: must be used on 60% of the days, best order 220
60% off: must be used on 40% of the days, best order 250
```

At 60 % off the order comes to 250, almost the average of 253. So the average isn't always wrong. It's right only by chance.

</details>

**2. Closed on weekends.** The canteen now closes on Saturday and Sunday, and Bela still delivers every day. Below which discount should Margit sign nothing at all?

<details><summary>Answer</summary>

The canteen is open on 22 of 30 days, 73.3 %. A discount below 26.7 % asks for more days than there are.

```text
$ python3 answers.py 2
25% off: best order 0
26% off: best order 0
27% off: best order 200
28% off: best order 200
```

The answer jumps from 0 to 200 at one percentage point. A load that's either on or off has no gentle curve. Marola's reference machine has 26.5 % off in the one-year compute plan with nothing paid upfront, so for such a load even that would be just too little.

</details>

**3. Twelve parts.** If four parts are better than one in the year with the fall, are twelve better than four?

<details><summary>Answer</summary>

```text
$ python3 answers.py 3
 1 parts: saved 514,025 in the year with the fall
 2 parts: saved 574,824 in the year with the fall
 4 parts: saved 576,532 in the year with the fall
12 parts: saved 580,024 in the year with the fall
```

Yes, by $3,492 in the year. From one to two parts it was $60,799. Most of the protection comes from the first cut. Twelve signatures a year are only worth it if a program does the work, as at Atlassian.

</details>

**4. Two promises.** Marola splits its $259.20: $150.00 go into a plan for its machine family with 34 % off, $109.20 stay in the wide plan. What happens in the hour from 03:00 to 04:00?

<details><summary>Answer</summary>

The narrow promise goes first. It pays for 150.00 / 0.66 = $227.27 of the machines' list price of $288.43. The wide one takes the other $61.16 and then the containers and functions.

```text
$ python3 answers.py 4
family plan  150.00: machines take 150.00, left 0.00, not covered yet 61.16 at list price
compute plan 109.20: machines take 44.03, at list price 0.00
compute plan 109.20: containers take 24.00, at list price 0.00
compute plan 109.20: functions take 8.50, at list price 0.00
lost 32.67
28% off everything: best level 7,299 vCPU, a promise of 252.25 an hour
34% off everything: best level 8,516 vCPU, a promise of 269.79 an hour
```

The same dollars now lose $32.67 instead of $19.03, because the larger discount makes the machines cheaper and so there's less to pay for. In the afternoon the split wins: 150.00 covers $227.27 instead of $208.33. A larger discount also asks for a new level. With 34 % off on everything, a vCPU has to run in only 66 % of the hours. The best level rises from 7,299 to 8,516 vCPU, and with it the promise, from $252.25 to $269.79 an hour.

</details>

<details><summary>The program behind the four answers</summary>

```python
"""Answers to the exercises. Run: python3 answers.py 1 | 2 | 3 | 4"""
import sys
from step1 import COURSES, DAYS, WEEKDAYS, best
from step3 import OFF, PRICE, RATE, month
from step4 import bill, usage
from step5 import days


def one():
    for off in (0.20, 0.28, 0.40, 0.60):
        print(f"{off:.0%} off: must be used on {1 - off:.0%} of the days, best order {best(DAYS, 1 - off)}")


def two():
    closed = WEEKDAYS + COURSES + [0] * 8                 # the canteen is closed on weekends
    for off in (0.25, 0.26, 0.27, 0.28):
        print(f"{off:.0%} off: best order {best(closed, 1 - off)}")


def three():
    for count in (1, 2, 4, 12):
        parts, saved = [7500 / count] * count, 0
        for now in range(1, 13):
            if now > 1 and (now - 1) % (12 // count) == 0:      # a part has ended: sign only what's still needed
                ended = parts.pop(0)
                parts.append(max(0, min(ended, best(days(now - 1), 1 - OFF) - sum(parts))))
            saved += month(0, days(now))[0] - month(sum(parts), days(now))[0]
        print(f"{count:2} parts: saved {saved:,.0f} in the year with the fall")


def four():
    rows = usage(3)
    machines = [(name, dollars, 0.34) for name, dollars, off in rows if name == "machines"]
    (first,), left = bill(machines, 150.00)                # the narrow promise goes first
    print(f"family plan  150.00: machines take {first[2]:.2f}, left {left:.2f}, not covered yet {first[3]:.2f} at list price")
    rest = [(name, first[3] if name == "machines" else dollars, off) for name, dollars, off in rows]
    lines, left = bill(rest, 7500 * RATE - 150.00)
    for name, off, taken, bare in lines:
        print(f"compute plan 109.20: {name} take {taken:.2f}, at list price {bare:.2f}")
    print(f"lost {left:.2f}")
    for off in (OFF, 0.34):
        level = best(days(1), 1 - off)
        print(f"{off:.0%} off everything: best level {level:,} vCPU, a promise of {level * PRICE * (1 - off):.2f} an hour")


if __name__ == "__main__":
    {"1": one, "2": two, "3": three, "4": four}[sys.argv[1]]()
```

</details>

# Reference
The mistakes, the formulas, the words and the sources in one place.

<a id="rf-27"></a>
## `RF-27` What People Get Wrong
<!-- Reference | Looking things up | Eight sentences that sound right -->
| What people say | What's true |
|---|---|
| "Promise the average, it evens out" | Nothing evens out between hours. The best level is the one that's reached in 72 % of the hours at 28 % off. For Marola that's 7,299 and not 12,000 |
| "Utilization has to be 100 %" | If the load goes up and down, the promise is then too small. At the best level Marola loses 3.7 % of it |
| "We have reserved instances, so our machines are safe" | A regional one and a savings plan lower the price. Only a capacity reservation or a zonal reserved instance holds a place |
| "The unused part of the night pays for the peak" | Each hour stands alone. What's left at the full hour is gone |
| "Three years, because the discount is larger" | Against one-year promises it wins only if the need lasts more than two years |
| "If we shrink, the promise is a disaster" | A careful one still saves. Marola's falls from $61,773 to $33,367 a month. One for the average is a loss |
| "Our plan is for these ten machines" | It's for dollars or for a type. Which machines get the price can change every hour |
| "First the discount, then we tidy up" | Then you've promised the untidy amount |

<a id="rf-28"></a>
## `RF-28` Formulas & Glossary
<!-- Reference |  | Seven sums and the words of the page -->
| Question | Formula | Marola |
|---|---|---|
| Break-even | 1 − discount | 0.72 |
| Best level | the load that's reached in (1 − discount) of the hours | 7,299 vCPU |
| Dollars per hour to promise | level × list price × (1 − discount) | 7,500 × 0.048 × 0.72 = $259.20 |
| Utilization | used part / promise | 95.5 % |
| Coverage | covered usage / all usage, both at the same price | 59.7 % |
| Three years or one | three years win if the need lasts longer than n years, with the largest n for which 12n × (1 − d1) < 36 × (1 − d3) | 17.28 < 19.44 < 25.92, so n = 2 |
| Shortfall | minimum − bill, if positive | 10 − 8 = $2 M |

In the sixth one, d1 and d3 are the discounts for one and three years.

| Term | Meaning | In the canteen |
|---|---|---|
| **Capacity reservation** | places for machines that are kept free, at list price | a table with a "reserved" sign |
| **Committed use discount** | Google's name for a commitment | the standing order |
| **Effective cost** | what an hour really cost, with its share of the promise | 72 cents for the roll |
| **Ladder** | several promises that end one after another | four papers on the wall |
| **Load duration curve** | all hours, sorted from the busiest to the quietest | the pages in a row |
| **Negation** | a row that takes the list price off the bill again | Bela's minus sign |
| **Reserved Instance** | a promise for a number of machines of a type | the order for 200 rolls |
| **Savings plan** | a promise in dollars per hour | the order for 144 dollars |
| **Shortfall** | what's missing to a promised minimum, and has to be paid | the rolls that nobody ate |
| **Upfront** | paid on the day of signing | the whole year in January |

<a id="rf-29"></a>
## `RF-29` Sources
<!-- Reference |  | Price files, contracts and filings, with their dates -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | AWS, Savings Plans User Guide, how savings plans apply to your usage [link](https://docs.aws.amazon.com/savingsplans/latest/userguide/sp-applying.html) | `read` |
| <a id="r2"></a>2 | AWS, Savings Plans User Guide, types [link](https://docs.aws.amazon.com/savingsplans/latest/userguide/plan-types.html) | `read` |
| <a id="r3"></a>3 | AWS, Savings Plans User Guide, savings plans and Reserved Instances [link](https://docs.aws.amazon.com/savingsplans/latest/userguide/sp-ris.html) | `read` |
| <a id="r4"></a>4 | AWS, Savings Plans User Guide, returning a plan [link](https://docs.aws.amazon.com/savingsplans/latest/userguide/return-sp.html) | `read` |
| <a id="r5"></a>5 | AWS, Savings Plans User Guide, quotas and restrictions [link](https://docs.aws.amazon.com/savingsplans/latest/userguide/sp-quotas.html) | `read` |
| <a id="r6"></a>6 | AWS price file, Compute Savings Plan, 1 year, no upfront, December 22, 2026 [link](https://b0.p.awsstatic.com/pricing/2.0/meteredUnitMaps/computesavingsplan/USD/current/compute-savings-plan-ec2/1%20year/No%20Upfront/US%20East%20(N.%20Virginia)/Linux/Shared/index.json) | `read` |
| <a id="r7"></a>7 | AWS price file, Compute Savings Plan, 1 year, all upfront, December 22, 2026 [link](https://b0.p.awsstatic.com/pricing/2.0/meteredUnitMaps/computesavingsplan/USD/current/compute-savings-plan-ec2/1%20year/All%20Upfront/US%20East%20(N.%20Virginia)/Linux/Shared/index.json) | `read` |
| <a id="r8"></a>8 | AWS price file, Compute Savings Plan, 3 years, no upfront, December 22, 2026 [link](https://b0.p.awsstatic.com/pricing/2.0/meteredUnitMaps/computesavingsplan/USD/current/compute-savings-plan-ec2/3%20year/No%20Upfront/US%20East%20(N.%20Virginia)/Linux/Shared/index.json) | `read` |
| <a id="r9"></a>9 | AWS price file, Compute Savings Plan, 3 years, all upfront, December 22, 2026 [link](https://b0.p.awsstatic.com/pricing/2.0/meteredUnitMaps/computesavingsplan/USD/current/compute-savings-plan-ec2/3%20year/All%20Upfront/US%20East%20(N.%20Virginia)/Linux/Shared/index.json) | `read` |
| <a id="r10"></a>10 | AWS price file, EC2 Instance Savings Plan m6i, 1 year, no upfront, December 22, 2026 [link](https://b0.p.awsstatic.com/pricing/2.0/meteredUnitMaps/computesavingsplan/USD/current/instance-savings-plan-ec2/1%20year/No%20Upfront/m6i/US%20East%20(N.%20Virginia)/Linux/Shared/index.json) | `read` |
| <a id="r11"></a>11 | AWS price file, EC2 Instance Savings Plan m6i, 1 year, all upfront, December 22, 2026 [link](https://b0.p.awsstatic.com/pricing/2.0/meteredUnitMaps/computesavingsplan/USD/current/instance-savings-plan-ec2/1%20year/All%20Upfront/m6i/US%20East%20(N.%20Virginia)/Linux/Shared/index.json) | `read` |
| <a id="r12"></a>12 | AWS price file, EC2 Instance Savings Plan m6i, 3 years, no upfront, December 22, 2026 [link](https://b0.p.awsstatic.com/pricing/2.0/meteredUnitMaps/computesavingsplan/USD/current/instance-savings-plan-ec2/3%20year/No%20Upfront/m6i/US%20East%20(N.%20Virginia)/Linux/Shared/index.json) | `read` |
| <a id="r13"></a>13 | AWS price file, EC2 Instance Savings Plan m6i, 3 years, all upfront, December 22, 2026 [link](https://b0.p.awsstatic.com/pricing/2.0/meteredUnitMaps/computesavingsplan/USD/current/instance-savings-plan-ec2/3%20year/All%20Upfront/m6i/US%20East%20(N.%20Virginia)/Linux/Shared/index.json) | `read` |
| <a id="r14"></a>14 | Microsoft, Azure Retail Prices API, Standard_D4s_v5 in eastus, read on December 23, 2026 [link](https://prices.azure.com/api/retail/prices?api-version=2023-01-01-preview&$filter=armSkuName%20eq%20'Standard_D4s_v5'%20and%20armRegionName%20eq%20'eastus') | `read` |
| <a id="r15"></a>15 | Google Cloud, committed use discounts for Compute Engine [link](https://docs.cloud.google.com/compute/docs/instances/committed-use-discounts-overview) | `read` |
| <a id="r16"></a>16 | Google Cloud, spend-based committed use discounts [link](https://docs.cloud.google.com/docs/cuds-spend-based) | `read` |
| <a id="r17"></a>17 | Microsoft Learn, exchanges and refunds for Azure reservations [link](https://learn.microsoft.com/en-us/azure/cost-management-billing/reservations/exchange-and-refund-azure-reservations) | `read` |
| <a id="r18"></a>18 | AWS, EC2 User Guide, how Reserved Instance discounts are applied [link](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/apply_ri.html) | `read` |
| <a id="r19"></a>19 | AWS, EC2 User Guide, selling in the Reserved Instance Marketplace [link](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ri-market-general.html) | `read` |
| <a id="r20"></a>20 | AWS, EC2 User Guide, On-Demand Capacity Reservations [link](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-capacity-reservations.html) | `read` |
| <a id="r21"></a>21 | AWS, EC2 User Guide, pricing and billing of capacity reservations [link](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/capacity-reservations-pricing-billing.html) | `read` |
| <a id="r22"></a>22 | AWS, Data Exports, understanding savings plans line items [link](https://docs.aws.amazon.com/cur/latest/userguide/cur-sp.html) | `read` |
| <a id="r23"></a>23 | Snap Inc., Form S-1, February 2, 2017 [link](https://www.sec.gov/Archives/edgar/data/1564408/000119312517029199/d270216ds1.htm) | `read` |
| <a id="r24"></a>24 | Pinterest, Inc., Form S-1, March 22, 2019 [link](https://www.sec.gov/Archives/edgar/data/1506293/000119312519083544/d674330ds1.htm) | `read` |
| <a id="r25"></a>25 | Lyft, Inc., Form S-1, March 1, 2019 [link](https://www.sec.gov/Archives/edgar/data/1759509/000119312519059849/d633517ds1.htm) | `read` |
| <a id="r26"></a>26 | Lyft, Inc., Form 10-K for 2020 [link](https://www.sec.gov/Archives/edgar/data/1759509/000175950921000011/lyft-20201231.htm) | `read` |
| <a id="r27"></a>27 | Lyft, Inc., Form 10-K for 2021 [link](https://www.sec.gov/Archives/edgar/data/1759509/000175950922000016/lyft-20211231.htm) | `read` |
| <a id="r28"></a>28 | Kaltura, Inc., Form 10-K for 2024 [link](https://www.sec.gov/Archives/edgar/data/1432133/000143213325000025/kltr-20241231.htm) | `read` |
| <a id="r29"></a>29 | Gadallah, Atlassian, "Automating AWS Compute Saving Plan Purchases", FinOps Foundation [link](https://www.finops.org/pro/automating-aws-compute-saving-plan-purchases/) | `read` |
| <a id="r30"></a>30 | AWS Cloud Financial Management Blog, "How can I use rolling Savings Plans to reduce commitment risk?" [link](https://aws.amazon.com/blogs/aws-cloud-financial-management/how-can-i-use-rolling-savings-plans-to-reduce-commitment-risk) | `read` |
| <a id="r31"></a>31 | U.S. Energy Information Administration, Glossary, letter B [link](https://www.eia.gov/tools/glossary/index.php?id=B) | `read` |
| <a id="r32"></a>32 | AWS, Savings Plans API Reference, CreateSavingsPlan [link](https://docs.aws.amazon.com/savingsplans/latest/APIReference/API_CreateSavingsPlan.html) | `read` |
| <a id="r33"></a>33 | AWS, Data Exports, savings plan columns of CUR 2.0 [link](https://docs.aws.amazon.com/cur/latest/userguide/table-dictionary-cur2-savings-plan.html) | `read` |
| <a id="r34"></a>34 | AWS, EC2 User Guide, exchanging Convertible Reserved Instances [link](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ri-convertible-exchange.html) | `read` |
| <a id="r35"></a>35 | Microsoft Learn, savings plan cancellation policies [link](https://learn.microsoft.com/en-us/azure/cost-management-billing/savings-plan/cancel-savings-plan) | `read` |
| <a id="r36"></a>36 | Microsoft Learn, automatically renew your savings plan [link](https://learn.microsoft.com/en-us/azure/cost-management-billing/savings-plan/renew-savings-plan) | `read` |
| <a id="r37"></a>37 | AWS, Data Exports, line item columns of CUR 2.0 [link](https://docs.aws.amazon.com/cur/latest/userguide/table-dictionary-cur2-line-item.html) | `read` |
