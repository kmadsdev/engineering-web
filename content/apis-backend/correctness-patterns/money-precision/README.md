<!-- ENG-14.66 | deep | M -->
# Money & Precision
`ENG-14.66` [Backend & APIs](../../README.md) › Server-Side Engineering › Correctness Patterns · about 61 minutes

How computers count money without losing a cent, and why so many of them do lose one. It matters in every shop, bank, payroll and invoice, because a cent that's missing on each order is a question from the auditor at the end of the year. After this page you can choose how to store an amount, split it so that the parts add up, say which way to round, and find the place where a wrong cent came from.

**Needs**: nothing for the first two levels. [Floating Point (IEEE 754)](../../../languages-compilers/data-representation/floating-point/README.md) helps in the third. **Leads to**: [Double-Entry Ledgers](../double-entry-ledgers/README.md), [Currency Conversion](../../../internet-platforms/money-movement/currency-conversion/README.md), [Subscriptions & Invoicing](../../../internet-platforms/money-movement/subscriptions-invoicing/README.md), [Integer Overflow](../../../languages-compilers/data-representation/integer-overflow/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <tr><td colspan="4" align="left"><b>Level 1: The idea</b> · You've never heard of it · about 9 minutes</td></tr>
    <!-- The Idea -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>The Idea</h3>
    <h8>The last cent</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Lemonade Stand Cash Box</a></td><td>Why three honest children can't share ten euros</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Rule on the Lid</a></td><td>How a sentence that's written down before the first sale ends the quarrel</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Notebook with Four Digits</a></td><td>Why some simple numbers can't be written down at all</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 18 minutes</td></tr>
    <!-- Currency -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Currency</h3>
    <h8>What the number counts</h8></td>
    <td nowrap><code>CU-04</code></td><td><a href="#cu-04">Integer Minor Units</a></td><td>How to store an amount, and how large it can get</td></tr>
    <tr><td nowrap><code>CU-05</code></td><td><a href="#cu-05">Currency Exponents (ISO 4217)</a></td><td>Why 500 yen sent as 50000 is a charge a hundred times too high</td></tr>
    <tr><td nowrap><code>CU-06</code></td><td><a href="#cu-06">Money Type</a></td><td>How a program refuses to add euros and dollars</td></tr>
    <!-- Rounding -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Rounding</h3>
    <h8>The sentence on the lid</h8></td>
    <td nowrap><code>RO-07</code></td><td><a href="#ro-07">Rounding Modes</a></td><td>Which ways to round there are, and what four programs do with a half</td></tr>
    <tr><td nowrap><code>RO-08</code></td><td><a href="#ro-08">Rounding Granularity</a></td><td>Per piece, per line or per invoice, and when the results differ</td></tr>
    <tr><td nowrap><code>RO-09</code></td><td><a href="#ro-09">Largest Remainder Allocation</a></td><td>How a voucher of 10.00 is shared over three items without losing a cent</td></tr>
    <tr><td nowrap><code>RO-10</code></td><td><a href="#ro-10">Tax-Inclusive Prices</a></td><td>Which of the two parts is rounded, and which one is the rest</td></tr>
    <!-- Interfaces & Storage -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Interfaces & Storage</h3>
    <h8>Where the amount leaves the program</h8></td>
    <td nowrap><code>IS-11</code></td><td><a href="#is-11">JSON Amounts</a></td><td>What a payment provider really receives, and what readers make of a number</td></tr>
    <tr><td nowrap><code>IS-12</code></td><td><a href="#is-12">Database Column Types</a></td><td>Which column to choose, and why not the one that's called money</td></tr>
    <tr><td nowrap><code>IS-13</code></td><td><a href="#is-13">Locale Number Parsing</a></td><td>What 1.234 means in Berlin and in Boston</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 24 minutes</td></tr>
    <!-- Number Representation -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Number Representation</h3>
    <h8>Inside the number</h8></td>
    <td nowrap><code>NR-14</code></td><td><a href="#nr-14">Binary Addition of 0.1 + 0.2</a></td><td>Where the 4 at the end of 0.30000000000000004 comes from</td></tr>
    <tr><td nowrap><code>NR-15</code></td><td><a href="#nr-15">Bytes of 129.90</a></td><td>The same amount as a double, a decimal and an integer</td></tr>
    <tr><td nowrap><code>NR-16</code></td><td><a href="#nr-16">Float Spacing</a></td><td>From which amount on a cent disappears, in 32 and in 64 bits</td></tr>
    <tr><td nowrap><code>NR-17</code></td><td><a href="#nr-17">Float-to-Integer Truncation</a></td><td>How the way out of floats loses a cent at the door</td></tr>
    <tr><td nowrap><code>NR-18</code></td><td><a href="#nr-18">Decimal Types</a></td><td>What an exact decimal costs in time and space</td></tr>
    <!-- Drift & Repair -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Drift & Repair</h3>
    <h8>A million half cents</h8></td>
    <td nowrap><code>DR-19</code></td><td><a href="#dr-19">Rounding Drift</a></td><td>What a rounding rule costs over 1,000 payments</td></tr>
    <tr><td nowrap><code>DR-20</code></td><td><a href="#dr-20">Drift per Million</a></td><td>Which part of a rounding rule is worth money, on a million orders</td></tr>
    <tr><td nowrap><code>DR-21</code></td><td><a href="#dr-21">Partial Refunds</a></td><td>How four refunds give back exactly the tax that was charged</td></tr>
    <!-- Currency -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Currency</h3>
    <h8>Finer than a coin</h8></td>
    <td nowrap><code>CU-22</code></td><td><a href="#cu-22">Sub-Cent Prices</a></td><td>How to bill 0.0004 per call and still print an invoice</td></tr>
    <!-- Drift & Repair -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Drift & Repair</h3></td>
    <td nowrap><code>DR-23</code></td><td><a href="#dr-23">Float-to-Integer Migration</a></td><td>How to change a running shop from floats to cents, with proof</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>When the last digit won</h8></td>
    <td nowrap><code>RC-24</code></td><td><a href="#rc-24">Patriot at Dhahran, 1991</a></td><td>How a tenth of a second became 687 meters</td></tr>
    <tr><td nowrap><code>RC-25</code></td><td><a href="#rc-25">Vancouver Stock Exchange Index</a></td><td>How an index lost half its value without a crash on the market</td></tr>
    <tr><td nowrap><code>RC-26</code></td><td><a href="#rc-26">Balancer, November 2025</a></td><td>How rounding in the customer's favor cost 94.8 million dollars</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 7 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>From the wrong cent to the right one</h8></td>
    <td nowrap><code>BY-27</code></td><td><a href="#by-27">Money Type in Python</a></td><td>See both errors, then count coins with a name on them</td></tr>
    <tr><td nowrap><code>BY-28</code></td><td><a href="#by-28">Allocation in Python</a></td><td>The rule on the lid in eight lines of code</td></tr>
    <tr><td nowrap><code>BY-29</code></td><td><a href="#by-29">Refunds in Python</a></td><td>Tax inside a price, and running totals that end at zero</td></tr>
    <tr><td nowrap><code>BY-30</code></td><td><a href="#by-30">Break It</a></td><td>The first order that's wrong in a shop with floats</td></tr>
    <tr><td nowrap><code>BY-31</code></td><td><a href="#by-31">Exercises</a></td><td>Four questions from easy to hard, with answers that ran</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 3 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Look things up</h8></td>
    <td nowrap><code>RF-32</code></td><td><a href="#rf-32">Common Mistakes</a></td><td>What people believe about money in programs, and why it's wrong</td></tr>
    <tr><td nowrap><code>RF-33</code></td><td><a href="#rf-33">Formulas</a></td><td>The whole-number formulas, each with the reference order</td></tr>
    <tr><td nowrap><code>RF-34</code></td><td><a href="#rf-34">Glossary</a></td><td>Terms with an everyday image</td></tr>
    <tr><td nowrap><code>RF-35</code></td><td><a href="#rf-35">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
Three children, a lemonade stand and one cent too many. No computer needed.

<a id="id-01"></a>
## `ID-01` Lemonade Stand Cash Box
<!-- The Idea | The last cent | Why three honest children can't share ten euros -->
Lea, Max and Nils sold lemonade all afternoon. In the evening there are 10.00 euros in the cash box, and they want to share them equally.

![An open hand with six euro coins of different sizes. The smallest, copper-colored one lies at the lower left](./figures/coins-in-hand.jpg)
*Figure 1: The small copper coin at the lower left is one cent, and the euro has nothing smaller. Whatever the three agree on has to be payable with coins like these. Photo: European Commission, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0), [source](https://commons.wikimedia.org/wiki/File:Croatian_euro_coins_%285%29.jpg). Scaled down.*

Ten divided by three is 3.33 and a bit. Nobody can pay out "a bit", so they try the two things that everybody tries:

![Four pictures. Lea pays 3.33 three times. One cent is left on the table. Nils proposes 3.34 for everybody. Now the box is two cents short, and Lea would only get 3.32](./figures/quarrel.svg)
*Figure 2: If everybody rounds down, one cent is left over. If everybody rounds up, two are missing. Nobody made a mistake in the arithmetic.*

- Three times 3.33 is **9.99**. One cent stays on the table and belongs to nobody.
- Three times 3.34 is **10.02**. The box has only 10.00, so the last child gets less.

A cent sounds like nothing. But look at what's wrong: the children agree about every single share, and still the shares and the box don't agree. A shop that shares out money two million times a day has this quarrel on many of its orders, and nobody sits at the table to notice the coin.

<a id="id-02"></a>
## `ID-02` Rule on the Lid
<!-- The Idea |  | How a sentence that's written down before the first sale ends the quarrel -->
The next Saturday they write a rule on the lid of the box **before** they sell the first cup. It has two parts:

1. Cut every share down to whole cents.
2. Hand out the cents that are left over, one each. The first goes to whoever lost most by the cut. If two lost the same, the order on the lid decides: Lea, Max, Nils.

This time they worked for different times, Lea 4 hours, Max 2 and Nils 1. Seven hours together, and again 10.00 in the box:

![Three pictures. The rule is written on the lid. The shares are cut to 5.71, 2.85 and 1.42, which leaves two cents. Nils lost 0.86 of a cent and Max 0.71, so each of them gets one](./figures/rule.svg)
*Figure 3: The rule doesn't say that nobody loses. It says who gets the odd cent, and it says it before anybody knows who that will be.*

| | Hours | Exact share | Cut | Lost by the cut | Extra cent | Paid out |
|---|---:|---:|---:|---:|---|---:|
| Lea | 4 | 5.7143 | 5.71 | 0.43 of a cent | | **5.71** |
| Max | 2 | 2.8571 | 2.85 | 0.71 of a cent | yes | **2.86** |
| Nils | 1 | 1.4286 | 1.42 | 0.86 of a cent | yes | **1.43** |
| Together | 7 | 10.00 | 9.98 | 2 cents | 2 | **10.00** |

And the first evening, with three equal shares? All three lost the same third of a cent, so the order on the lid decides: Lea gets 3.34, Max and Nils 3.33. Together that's 10.00.

Is that fair to Max and Nils? Not to the cent. But it's the same every time, everybody can check it, and the box is empty at the end. If they want, they can write "next week Max is first" on the lid too. It only has to be written there before they count.

<a id="id-03"></a>
## `ID-03` Notebook with Four Digits
<!-- The Idea |  | Why some simple numbers can't be written down at all -->
Now a second trouble, which people often mix up with the first. Lea wants to do it better: no cutting. She'll write the exact share into her notebook. Ten divided by three is 3.3333333... and the threes never end. The line in her notebook does.

![Three pictures. Lea writes 3.333, because her line has room for four digits. She adds three of these numbers. The sum is 9.999, and Max wonders where the rest of the ten went](./figures/notebook.svg)
*Figure 4: Lea adds without a mistake. The numbers were already a little too small when she wrote them down.*

The number itself doesn't fit on any line, however long. A third has no end if you write it in tenths, hundredths and thousandths.

**A computer has the same notebook, with another ruler.** It doesn't work with tenths. It works with halves, and halves of halves: 1/2, 1/4, 1/8, 1/16 and so on. Why halves? A computer is built of switches that know only on and off, so it counts in twos, as people with ten fingers count in tens. On its ruler a half or a quarter sits exactly on a mark. A **tenth** never does. The simple 0.1 is for a computer what a third is for Lea.

![Two rulers from 0 to 1. The upper one has ten steps, and 0.1 is on its first mark. The lower one has halves, quarters, eighths and sixteenths, and 0.1 falls between two marks](./figures/ruler.svg)
*Figure 5: Ten cents are easy on Lea's ruler and impossible on the computer's. Finer marks come closer, and none of them hits it.*

So the computer takes the nearest mark that it has and says nothing. Ask it for 0.1 + 0.2, and many programming languages answer 0.30000000000000004.

The way out is much older than computers: **count coins**. Don't write "0.10 euros", write "10 cents". Ten is a whole number, and whole numbers sit exactly on both rulers.

![Two pictures. Lea writes 1000 cents into her notebook, and nothing falls off the page. Then she writes three shares of 334, 333 and 333, and Max adds them up to exactly 1000](./figures/coins.svg)
*Figure 6: In coins every number fits on the line. The one cent that doesn't divide is still there, and the rule on the lid says whose it is.*

| Word on this page | At the lemonade stand | In plain words |
|---|---|---|
| **Minor unit** | the one-cent coin | the smallest piece in which a currency is counted. Ten euros are 1,000 of them |
| **Currency** | euros, not dollars | what the number counts. Without it, 1,000 means nothing |
| **Rounding** | cutting 3.333 to 3.33, or going up to 3.34 | taking a neighbor that can be paid instead of the exact number |
| **Rest** | the coin on the table | what's left if a division doesn't come out even |
| **Allocation** | sharing out the box | splitting an amount so that the parts are the whole again |
| **Rounding rule** | the sentence on the lid | who gets the rest, decided before |
| **Float** | a number in Lea's notebook, shortened until it fits on the line | the usual way for a computer to write numbers with a point. It's close, and for most prices not exact |
| **Integer** | a number of coins | a whole number. A computer adds these exactly, as long as they aren't gigantic |

**Where the picture stops being true.** Coins can't be cut, so the children see the odd cent on the table. A program can calculate with a third of a cent all day, and nobody sees anything until two totals are compared. And the children share one box on one evening, but a shop splits millions of amounts, so a loss of half a cent has a price that can be worked out.

**Where you've met it**

- **The bill in a restaurant.** Three friends, 50 euros, 16.67 each: that's 50.01.
- **A chart in the newspaper** that says "33 %, 33 %, 33 %", with a small line below: "doesn't add up to 100 because of rounding".
- **A price at the gas station** with three digits behind the point. The pump multiplies first and rounds once, when you pay.

**In one breath.** Three children can't share 10.00 euros equally, because one cent is left over and nobody can cut it, so they write down beforehand who gets the odd cents, and then the shares always add up to the box. A computer has a second trouble: it writes numbers in halves of halves, and on that ruler 0.1 doesn't exist, just as a third never ends in Lea's notebook. So good programs count whole cents, name the currency, and have a rule for every division.

That's a coin on a table. How does a shop do it that shares out a voucher over three items, in euros, yen and dinars, and sends the result to a database, a bank and an invoice?

# Level 2: How it works
The stand becomes a web shop. The 10.00 in the box are now a voucher of 10.00 euros, and the three children are the three items of an order: two mugs, a teapot and a packet of tea. The voucher has to be shared among them, because the invoice shows each item with its own discount, and because one of them may be sent back.

```mermaid
flowchart LR
    A["Prices as text<br/>49.90, 65.00, 15.00"] -->|"read once"| B["Money in EUR<br/>4990, 6500, 1500"]
    B --> C["Add, split, round<br/>by a written rule"]
    C --> D[("Database<br/>12990 and EUR")]
    C --> E["Payment provider<br/>amount 12990, eur"]
    C --> F["Invoice for people<br/>129.90 euros"]
```
*Figure 7: The point exists only at the two ends, where people read and type. In between there are whole numbers with a currency.*

The way of one amount through the shop:

1. Somebody types a price, "49.90". The program reads the **text** and makes the whole number 4990 out of it. No float in between.
2. The number travels with its currency, as one thing: 4990 EUR.
3. The program adds the lines: 4990 + 6500 + 1500 = 12990. That's exact.
4. Where it divides or takes a percentage, a named rule says which way to round and who gets the rest.
5. The result is stored and sent as 12990 and EUR. Nobody calculates it a second time.
6. Only the invoice puts the point back: 129.90.

| Word | Meaning here |
|---|---|
| **Bit, byte** | a bit is a 0 or a 1. Eight of them are a byte. The bigger the box in bytes, the larger or finer the number in it |
| **Integer, int64** | a whole number. int64 is one in a box of 64 bits, 8 bytes |
| **Float, double** | a number with a movable point in 4 bytes (32 bits) or 8 bytes (64 bits). The big one is called double, and most languages mean it when you write `0.1` |
| **Decimal** | a number that's stored in tenths, as people write it. Slower, exact for 0.1 |
| **Type** | what a program lets you do with a value. A type `Money` can refuse to add euros and dollars |
| **Parse** | to turn text into a value |
| **API** | the door through which another program talks to yours |
| **JSON** | a text format for sending data: `{"total":12990}` |
| **Database, column** | a database is a program that keeps data in tables, such as PostgreSQL. A column is one field of such a table, with a type of its own |
| **`numeric`, `double precision`** | PostgreSQL's names for a decimal and for a double |
| **Node.js, jq** | Node.js runs programs written in JavaScript, the language of web pages, outside of the browser. jq is a small tool that reads JSON |
| **Payment provider** | a company that takes card payments for shops, such as Stripe or Adyen |

## Reference order
`ord_7Q2M9KX4` of Orchard, a fictional platform for web shops. Other pages of this archive use the same order.

| Parameter | Value | Origin |
|---|---|---|
| Items | 2 mugs at 24.95 = 49.90, a teapot 65.00, tea 15.00 | set |
| Total | 129.90 EUR = 12990 minor units | calc: 4990 + 6500 + 1500 |
| Voucher | 10.00 EUR off the whole order. `RO-09`, the end of `DR-21` and the programs use it. Everywhere else the full 129.90 was paid | set |
| Tax inside the prices | 19 % | set |
| Fee of the platform | 2.9 % + 0.30 EUR = 4.0671, booked as 4.07 | set, calc |
| Orders a day | 2,000,000 | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude.

<a id="cu-04"></a>
## `CU-04` Integer Minor Units
<!-- Currency | What the number counts | How to store an amount, and how large it can get -->
Count coins: store 12990, not 129.90. Adding, subtracting and comparing whole numbers is exact, until the box for the number is full.

| Box | Largest value | In cents that is |
|---|---:|---|
| int32 | 2,147,483,647 | 21.5 million EUR. The reference platform sells that in 2 hours |
| JavaScript number | 2⁵³ - 1 = 9,007,199,254,740,991 | 90.07 trillion EUR |
| int64 | 9,223,372,036,854,775,807 | 92,233 trillion EUR |

- **The 2 hours**: 2,000,000 orders × 129.90 = 259.8 million EUR a day, so 10.8 million an hour. 21.5 / 10.8 = 1.98 hours (**calc**, if all orders were like this one). An int32 is fine for one order and too small for a total.
- **Products are larger than results.** A balance of 10¹⁴ cents times a rate with six digits behind the point is 10¹⁴ × 10⁶ = 10²⁰ on the way, above int64. Use a box of 128 bits for the step in between.
- **Some units are too fine.** One ether, the money of the Ethereum network, has 10¹⁸ minor units. An int64 ends at 9.22 ether, so these amounts need 128 bits or more.
- **When it loses**: for prices below a cent and for rates such as 2.9 %, cents are too coarse (`CU-22`). For the fuller story of a box that runs over, see [Integer Overflow](../../../languages-compilers/data-representation/integer-overflow/README.md).

<a id="cu-05"></a>
## `CU-05` Currency Exponents (ISO 4217)
<!-- Currency |  | Why 500 yen sent as 50000 is a charge a hundred times too high -->
Not every currency has a hundred cents. The yen has none, and a dinar of Kuwait has 1,000 fils. How many digits stand behind the point is called the **exponent**, and ISO 4217, the international list of currency codes, gives it for each currency.

![The stored number 12990 and three amounts. With no digit behind the point it's 12,990 yen, with two 129.90 euros, with three 12.990 dinars](./figures/exponents.svg)
*Figure 8: The same whole number is three different amounts. Only the currency says where the point stands.*

| Digits | Codes | Which (list of 17 September 2026) |
|---:|---:|---|
| 0 | 17 | BIF CLP DJF GNF ISK JPY KMF KRW PYG RWF UGX UYI VND VUV XAF XOF XPF |
| 2 | 139 | EUR, USD, BRL, INR and most others |
| 3 | 7 | BHD IQD JOD KWD LYD OMR TND |
| 4 | 2 | CLF and UYW, units of account in Chile and Uruguay |
| none | 13 | gold, silver, special drawing rights, test codes |

So "always times 100" is wrong for 17 + 7 + 2 = 26 codes. And payment providers don't follow the list everywhere:

| Currency | ISO 4217 | Stripe's API | Adyen's API |
|---|---:|---|---|
| CLP (Chile) | 0 | 0 | 2: 500 pesos are `50000` |
| ISK (Iceland) | 0 | 2, and the last two digits must be 00 | 2 |
| UGX (Uganda) | 0 | 2, the same exception, although Stripe's list of currencies without digits names it too | 0 |
| MGA (Madagascar) | 2 | 0 | not in its table |
| IDR (Indonesia) | 2 | 2 | 0: 500 rupiah are `500` |
| CVE (Cape Verde) | 2 | 2 | 0 |
| HUF, TWD | 2 | 2 for charges, but payouts only in multiples of 100 | 2 |

- **What breaks**: 500 yen sent as `50000` charges 50,000 yen. In the other direction 5.000 dinars sent as `500` charge a tenth of the price. Both are valid requests, so no error comes back.
- **The rule**: the exponent comes from a table per provider, never from a constant 100. One test per currency and provider sends an amount through the real conversion.
- **The smallest coin can be larger than the minor unit.** Canada stopped handing out its one-cent coin in February 2013. Prices still count in cents, and cards and checks are paid to the cent. Only a **cash** total goes to the nearest 5 cents, once, after the tax: 1.57 becomes 1.55, and 1.53 too. So the round step for cash belongs to the way of paying and not to the currency.
- **It can change**: Iceland and Uganda gave up their cents, and Stripe keeps two digits for ISK and UGX so that older programs go on working. If you publish an API with amounts, its exponents are a promise of the same kind.

Sources: [[1]](#r1)[[2]](#r2)[[3]](#r3)[[20]](#r20)

<a id="cu-06"></a>
## `CU-06` Money Type
<!-- Currency |  | How a program refuses to add euros and dollars -->
A bare 12990 can be added to anything. A small type that carries the currency turns a wrong report into an error at the line that caused it.

```python
@dataclass(frozen=True)
class Money:
    minor: int                      # 12990
    currency: str                   # "EUR"
    def __add__(self, other):
        if self.currency != other.currency:
            raise ValueError(f"can't add {self.currency} and {other.currency}")
        return Money(self.minor + other.minor, self.currency)
```

- **There's no division in it, on purpose.** The only ways to make parts are an allocation (`RO-09`) and a percentage that asks for a rounding rule (`RO-07`).
- **`frozen`** means that nobody can change an amount after it was made. For the idea behind it see [Entities & Value Objects](../../../system-design/domain-driven-design/entities-value-objects/README.md).
- **The same mistake in a database** is a sum over the column `amount` without grouping by currency. The reference order and the same order in dollars, at 1.10 dollars per euro, are 12990 + 14289 = 27279 of nothing (**calc**).
- **What it can't see**: 56.00 typed instead of 65.00 has the right currency and is still wrong. That takes a second list to compare with, see [Double-Entry Ledgers](../double-entry-ledgers/README.md).

<a id="ro-07"></a>
## `RO-07` Rounding Modes
<!-- Rounding | The sentence on the lid | Which ways to round there are, and what four programs do with a half -->
A rounding rule has two parts: which way to go in general, and what to do with an exact half. The first part is worth real money. The second is worth little money and many unexplained cents, because every platform has its own habit.

| Rule | 2.4 | 2.5 | 2.6 | 3.5 | Use it for |
|---|---:|---:|---:|---:|---|
| Cut (down) | 2 | 2 | 2 | 3 | the first step of an allocation |
| Up | 3 | 3 | 3 | 4 | amounts that must be covered, such as the fewest boxes to order |
| Half up | 2 | **3** | 3 | **4** | what people learned at school, common on invoices |
| Half even | 2 | **2** | 3 | **4** | long sums. A half goes to the even neighbor, so halves go up and down about equally often |

"Half up" sounds clear until a number is negative, for example in a refund. The same three halves in four programs that ran on this machine:

| Input | PostgreSQL `numeric` | PostgreSQL `double precision` | Python 3 `round` | JavaScript `Math.round` |
|---:|---:|---:|---:|---:|
| 2.5 | 3 | 2 | 2 | 3 |
| 3.5 | 4 | 4 | 4 | 4 |
| -2.5 | **-3** | -2 | -2 | **-2** |

Two columns of the same database disagree, and in JavaScript a charge of 2.5 and its refund don't cancel: 3 - 2 = 1. Write the rule once, in one function that the whole program uses. Round the amount **without its sign**, and put the sign back.

The names of the rules don't help either. Python and PostgreSQL's `double precision` say "even", PostgreSQL's `numeric` goes **away from zero**, and JavaScript goes **up**, which for -2.5 means toward zero. So write the rule down with an example below zero. These are the rules of some others, as their own texts have them:

| Where | Which rule holds |
|---|---|
| Old national currencies of the euro countries, converted at the fixed rates (EU regulation of 1997, still in force) | into euros to the nearest cent, back to the nearest unit of the old money. An exact half goes up |
| VAT, the British sales tax, on a whole invoice | the total may be cut to a whole penny. The tax office says that this isn't meant for retailers |
| Cash totals in Canada, as the government itself does it | to the nearest 5 cents: endings 1, 2, 6, 7 go down, 3, 4, 8, 9 go up. There's no half |
| Java, `BigDecimal` | none by itself. A division that doesn't come out even raises an error until you name one of its rounding modes |

Java's way is the one to copy: no silent default.

Sources: [[5]](#r5)[[7]](#r7)[[8]](#r8)[[9]](#r9)[[11]](#r11)[[20]](#r20)[[21]](#r21). The table with -2.5: [pg_money.py](pg_money.py) and `python3 readers.py text` ([readers.py](readers.py))

<a id="ro-08"></a>
## `RO-08` Rounding Granularity
<!-- Rounding |  | Per piece, per line or per invoice, and when the results differ -->
Should each child's cup be rounded, or only the evening? Rounding many small numbers isn't the same as rounding their sum, so a contract or a tax office has to say at which level the rule applies.

| Tax of 19 % inside the price | Per piece | Per line | Per invoice |
|---|---:|---:|---:|
| The reference order | 2 × 3.98 + 10.38 + 2.39 = **20.73** | 7.97 + 10.38 + 2.39 = 20.74 | 20.74 |
| Tea, on three separate lines | 3 × 2.39 = 7.17 | 7.17 | 45.00 × 19 / 119 = **7.18** |

- **All results are correct**, each for its own rule. The error is to use two of them: the shop shows one, the invoice program prints the other, and support explains a cent.
- **The same with fees**: if all 2,000,000 payments of a day were 129.90, then 4.07 for each makes 8,140,000 EUR. 2.9 % + 0.30 of the exact amounts makes 8,134,200 EUR. These 5,800 EUR a day belong in a sentence of the contract (**calc**).
- **Countries differ**: in the United Kingdom a trader who writes invoices may round the total tax of an invoice down to a whole penny. Tax per line is cut to a tenth of a penny, or rounded to the nearest penny or half penny, and retailers have rules of their own. In the EU each country decides on the method, as long as it treats competing shops alike and the rounded tax stays as close as possible to the exact one. No country has to let a shop round down per item (Court of Justice, case C-484/06, Ahold).

Sources: [[9]](#r9)[[10]](#r10)

<a id="ro-09"></a>
## `RO-09` Largest Remainder Allocation
<!-- Rounding |  | How a voucher of 10.00 is shared over three items without losing a cent -->
This is the rule on the lid, in the shop. The three items share a voucher of 1,000 cents in proportion to their prices. Cut every part, count what's missing, and give one cent each to the parts that lost most.

| Item | Price | 1000 × price / 12990 | Cut | Lost | Extra | Discount | To pay |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2 mugs | 4990 | 384.1416 | 384 | 0.1416 | | 3.84 | 46.06 |
| Teapot | 6500 | 500.3849 | 500 | 0.3849 | | 5.00 | 60.00 |
| Tea | 1500 | 115.4734 | 115 | **0.4734** | +1 | 1.16 | 13.84 |
| Sum | 12990 | 1000 | 999 | 1 | 1 | 10.00 | 119.90 |

One row by hand: 1000 × 1500 = 1,500,000. Divided by 12990 that's 115, and 6,150 are left over. 6,150 / 12990 = 0.4734 of a cent.

![Three bars show what each item lost by the cut, in parts of one cent: mugs 0.1416, teapot 0.3849, tea 0.4734. Together it's exactly one cent, and it goes to the tea](./figures/voucher.svg)
*Figure 9: What the three items lost is together exactly one cent. It goes to the tea, which lost most.*

- **What it guarantees**: the sum is exact, and each part is less than one cent away from its exact share. Each part loses less than one cent by the cut, so fewer cents are missing than there are parts, and one round is enough.
- **The usual way is wrong for 1 order in 4.** Round each part alone, to the nearest cent, and the sum misses 10.00 for 250,414 of a million random orders ([rounding_lab.py](rounding_lab.py), its full output is in `DR-20`).
- **Equal losses need an order**, like the names on the lid. Three equal prices give 334, 333, 333, and the first line of the order gets the cent. Without a fixed order a second calculation may give it to another line, and the credit note doesn't match the invoice.
- **"The last line takes the rest"** also adds up. But the last line collects the error of all the others. Exercise 2 brings it to minus 99 cents.
- **Store the result.** 3.84, 5.00 and 1.16 belong into the lines of the order. If somebody calculates them again after an item was sent back, the proportions have changed, and so have the cents.
- **One cent more can mean one cent less.** Share 10 cents over prices of 6, 6 and 2. Exact are 4.29, 4.29 and 1.43. The last one loses most, 0.43, so it's 4, 4, 2. Now share 11 cents. Exact are 4.71, 4.71 and 1.57. The first two lose most, 0.71 each, so it's 5, 5, **1**. The pot grew and the last part shrank. That's another reason to store the result (**calc**, [sums.py](sums.py)).
- **When it loses**: the rule looks fair, but it isn't neutral. The same prices send the odd cent to the same line every time. If the lines belong to different sellers, write that down in the contract.

<a id="ro-10"></a>
## `RO-10` Tax-Inclusive Prices
<!-- Rounding |  | Which of the two parts is rounded, and which one is the rest -->
On a price tag of 129.90 the tax is already inside. The price is fixed, so only one of its two parts may be rounded. The other one is what's left.

If the price without tax (the net price) is 100 parts, 19 % of tax are 19 parts more, and the price tag shows all 119. So 19 of 119 parts are tax: 129.90 × 19 / 119 = 20.7403, rounded 20.74. The net price is 129.90 - 20.74 = 109.16.

| Price | Rate | Tax, exact | Tax | Net = price - tax | Net, rounded alone |
|---:|---:|---:|---:|---:|---:|
| 129.90 | 19 % | 20.7403 | 20.74 | 109.16 | 109.16 |
| 0.99 | 20 % | 0.1650 | 0.17 | 0.82 | 0.825 = **0.83** |

With 20 % both parts can be exact halves, and both go up: 0.17 + 0.83 = 1.00 for an article that costs 0.99. Rounding both parts goes wrong for 1,667 of the first 10,000 prices, 0.01 to 100.00. With 19 % it goes wrong for none of them, so a test with German prices never finds the bug (**calc**, [arithmetic.py](arithmetic.py)).

<a id="is-11"></a>
## `IS-11` JSON Amounts
<!-- Interfaces & Storage | Where the amount leaves the program | What a payment provider really receives, and what readers make of a number -->
Between two programs the amount travels as text, usually in JSON. This is a payment as Stripe's documentation shows it, shortened to four of its fields:

```json
{
  "id": "pi_3MtwBwLkdIwHu7ix28a3tqPa",
  "object": "payment_intent",
  "amount": 2000,
  "currency": "usd"
}
```

That's 20.00 US dollars, not 2,000. With `"currency": "jpy"` the same `2000` would be 2,000 yen. The two fields only mean something together. The reference order does the same: `"currency":"EUR","total":12990`.

JSON knows only digits, no types. What becomes of them is up to the reader. The same text in three of them, once with 2⁵³ + 1 and once with a price in euros:

```text
$ python3 readers.py
text      {"big":9007199254740993,"total":129.90}
Python    9007199254740993 129.9 x 3 = 389.70000000000005
Node.js   9007199254740992 129.9 x 3 = 389.70000000000005
jq        9007199254740992 129.90 x 3 = 389.70000000000005
```

- **The big number**: Node.js puts it into a double, which can't hold 2⁵³ + 1, and takes the neighbor. jq 1.7 keeps the digits as long as it only passes them on. As soon as it calculates with them, here plus 0, it takes the neighbor too. No error from either. The JSON standard promises agreement only for whole numbers up to 2⁵³ - 1.
- **The price**: three times 129.9 isn't 389.7 in any of the three. An amount that travels as `129.90` lands in a float almost everywhere, and Lea's notebook is back.
- **What to send**: whole minor units as a number, next to the currency. For units with 18 digits, such as ether, a string of digits. Google's [Protocol Buffers](../../../data-engineering/serialization-formats/protocol-buffers/README.md) go further: turned into JSON, every int64 is written as a string, `"12990"`, because a reader may have only doubles.

Sources: [[4]](#r4)[[2]](#r2)[[6]](#r6), and [[22]](#r22) for the string. The reason behind it is our reading

<a id="is-12"></a>
## `IS-12` Database Column Types
<!-- Interfaces & Storage |  | Which column to choose, and why not the one that's called money -->
Two columns are enough for an amount: a whole number and a currency. The type with the most fitting name is the one to avoid.

| Column | Use it for | When it loses |
|---|---|---|
| `amount bigint`, `currency char(3)`, both `NOT NULL` | every amount that's paid, owed or booked | people who read the table have to know the exponent |
| `numeric(p,s)`, a decimal | rates, unit prices, results before rounding. Also amounts, if the whole company does it that way | slower to add (`NR-18`), and some languages read it into a float |
| `numeric(38,0)` | units with 18 digits | more bytes than an integer |
| `money` | nothing | see below |
| `real`, `double precision` | measured things: weights, distances | every amount |

PostgreSQL's type `money` is a whole number of 8 bytes. (The type of the same name in another database is another thing.) How many digits it has isn't in the row, the column or the file, but in the setting `lc_monetary`, which each session (one program's connection to the database) can change. One stored row of 129.90 dollars, read with three settings:

```text
$ python3 pg_money.py
numeric 129.90 in the row: 0f 00 81 81 00 28 23
rounding     numeric   double precision
    2.5            3                  2
    3.5            4                  4
   -2.5           -3                 -2
the type money, one row, three settings
  en_US: $129.90
  de_DE: 129,90 €
  ja_JP: ￥12,990
  en_US: 129.90 / 7 = $18.55
  1.234 read by en_US and de_DE:  $1.23  1.234,00 €
...
```

- **Dollars became euros** without a conversion, and then 12,990 yen, a hundred times the number. The row itself never changed.
- **It cuts**: 129.90 / 7 is 18.5571, and `money` answers 18.55. The manual says that dividing by a whole number cuts toward zero.
- **The first five lines** belong to other topics: the bytes to `NR-15`, the halves to `RO-07`.

Sources: [[12]](#r12)[[5]](#r5)

<a id="is-13"></a>
## `IS-13` Locale Number Parsing
<!-- Interfaces & Storage |  | What 1.234 means in Berlin and in Boston -->
The last line of that output is a trap of its own, 1.234 read in two countries. The habits of a country for writing numbers and dates are called its **locale**. In the USA the point separates cents, in Germany it separates thousands. A reader that guesses is wrong by a factor of 1,000.

| Text | Reader | Result |
|---|---|---|
| `1.234` | PostgreSQL `money`, USA | 1.23 dollars |
| `1.234` | PostgreSQL `money`, Germany | 1.234,00 euros, one thousand two hundred thirty-four |
| `1.234,50` | JavaScript `parseFloat` | 1.234, the rest is ignored |
| `1,234.50` | JavaScript `Number` | NaN, "not a number": the only honest answer here |

Format amounts for people at the very edge of the program, in the way of their country. Between machines only minor units travel. For an uploaded file, somebody chooses the separator in a field. It's never guessed from the first rows.

Sources: **calc**: 1234 / 1.234 = 1,000. [pg_money.py](pg_money.py) for PostgreSQL, `python3 readers.py text` for JavaScript in Node.js 26.

So whole numbers, a currency, one rule per division. That's the craft, and it fits on a card. But why exactly does 0.1 + 0.2 miss, from which amount does a cent vanish without a trace, and what do ten thousand honest half cents cost?

# Level 3: Under the hood
Down to the 53 digits of a double, then up to two million payments a day and three cases in which the last digit won.

| Measured with | Value | Origin |
|---|---|---|
| Machine | Apple M1 Max, macOS in its low-power mode: 2.44 GHz, so one beat of the clock is 1 / 2.44 = 0.41 ns | set, the clock measured for this archive on December 22, 2026 |
| Python | 3.14, `float` is a double of 64 bits | set |
| Database | PostgreSQL 17.10, a fresh database for each program | set |
| Others | Node.js 26, jq 1.7.1 | set |

<a id="nr-14"></a>
## `NR-14` Binary Addition of 0.1 + 0.2
<!-- Number Representation | Inside the number | Where the 4 at the end of 0.30000000000000004 comes from -->
This is Lea's notebook again, with 53 binary digits on a line instead of four decimal ones. The addition itself, steps 3 to 5, takes 3 beats of the clock on the processor of this machine: 3 / 2.44 GHz = 1.2 billionths of a second (**calc**). Here it is in slow motion.

![Slow motion of 0.1 plus 0.2 in seven steps. Both numbers are read and rounded up, the first is shifted, the sum has one digit too many and is rounded up, and 0.3 typed directly was rounded down](./figures/addition.svg)
*Figure 10: Three times the number is rounded up, and 0.3 itself is rounded down. The difference is one step in the last digit. All digits come from bits.py.*

Lea always cut, so her numbers were too small. The computer takes the nearest mark, and that can lie above or below.

| Step | What happens | At the lemonade stand |
|---|---|---|
| 1. Read 0.1 | 0.1 = 0.0001100110011... without an end. The point moves behind the first 1, and 53 digits stay: 1.1001 … 1001 1010 × 2⁻⁴. The end is rounded up | Lea writes a third, as near as her line allows |
| 2. Read 0.2 | the same digits × 2⁻³, also rounded up | she writes the next one |
| 3. Shift | to add, both need the same power. 0.1 becomes 0.1100 … 1100 1101 × 2⁻³. The digit that falls off is a 0, so nothing is lost here | she writes them below each other |
| 4. Add | 10.0110 … 0110 0111 × 2⁻³, exact, with 54 digits | she adds without a mistake |
| 5. Round | one digit has to go, and it's a 1: exactly half a step. The rule is half even, so the last digit becomes 0, and here that means up: 1.0011 … 0011 0100 × 2⁻² | the line ends |
| 6. Read 0.3 | typed directly: 1.0011 … 0011 0011 × 2⁻², rounded once, and down | Max writes the total that he expects, on a line that's just as short |
| 7. Compare | 0100 against 0011 at the end. `==` says no | "But it was ten!" |

The program that takes the numbers apart prints them in hex, a short way of writing four binary digits as one character:

```text
$ python3 bits.py
0.1 is stored as  1999999999999a x 2^-56   last bits 1001 1010   0.1000000000000000055511151231257827021181583404541015625
0.2 is stored as  1999999999999a x 2^-55   last bits 1001 1010   0.200000000000000011102230246251565404236316680908203125
0.1 shifted       0ccccccccccccd x 2^-55   last bits 1100 1101   bits lost: 0
sum               26666666666667 x 2^-55   last bits 0110 0111   54 bits, one too many
rounded           13333333333334 x 2^-54   last bits 0011 0100   0.3000000000000000444089209850062616169452667236328125
0.3 is stored as  13333333333333 x 2^-54   last bits 0011 0011   0.299999999999999988897769753748434595763683319091796875
printed: 0.30000000000000004 and 0.3, one step of 2^-54 = 5.55e-17 apart
...
```

- **Why the output has 17 digits**: a language prints the shortest decimal number that leads back to exactly this double. For the sum that's 0.30000000000000004, because 0.3 already belongs to its neighbor.
- **Why most sums look right**: often the errors cancel or the rounding goes the other way. Of all pairs of prices from 0.01 to 9.99, 113,796 of 499,500 print a wrong sum, 22.8 %. The reference order, 49.90 + 65.00 + 15.00, prints 129.9 and passes its test.
- **The rounding is right.** Each step takes the nearest number that exists. There's nothing to repair in the processor. The question was asked in the wrong unit.

Sources: [[13]](#r13), [[23]](#r23) for the 3 beats, [bits.py](bits.py), [arithmetic.py](arithmetic.py)

<a id="nr-15"></a>
## `NR-15` Bytes of 129.90
<!-- Number Representation |  | The same amount as a double, a decimal and an integer -->
The same price in three boxes. Two of them hold it exactly.

![Three rows of bytes. A double holds the exponent and rounded binary digits, a numeric holds a length, a header and the groups 129 and 9000, an integer holds 12990](./figures/bytes.svg)
*Figure 11: Above the double, in the middle PostgreSQL's numeric, below a whole number of cents. Only the first one ends in digits that were rounded.*

**The double**, `40 60 3c cc cc cc cc cd`. The first bit is the sign, 0 for plus. The next 11 bits are 1030, minus 1023 is 7, so the number lies between 2⁷ = 128 and 256. The rest are the digits: `ccccc...` is the pattern 1100 that repeats forever, and the `d` at the end is the place where it was cut and rounded up. The exact value is 129.900000000000005684...

**The numeric**, `0f 00 81 81 00 28 23`, as it lies in the row:

| Bytes | Meaning |
|---|---|
| `0f` | length: 7 bytes with this one. It's stored as 7 × 2 + 1 = 15 |
| `00 81` | header, low byte first, so 0x8100: the short form (0x8000), two digits behind the point (2 × 128 = 0x100), and the first group stands before the point |
| `81 00` | 0x0081 = **129**, the first group of four decimal digits |
| `28 23` | 0x2328 = **9000**, the second group, behind the point |

129 and 9000 ten-thousandths are 129.90. No tenth had to be written in halves, because PostgreSQL counts in groups of four decimal digits, 0 to 9999.

**The integer**, `00 00 00 00 00 00 32 be`: 0x32be = 3 × 4096 + 2 × 256 + 11 × 16 + 14 = 12990.

Machines counted money in tenths long before computers did. The wheels in the picture have the digits 0 to 9, so in this machine a tenth is exact, and a third is still impossible:

![An opened mechanical calculator: rows of metal wheels with engraved digits, setting levers and a crank on the right side](./figures/calculator.jpg)
*Figure 12: A Brunsviga 15 without its cover. Look at the rows of wheels: each wheel holds one decimal digit, 0 to 9. A numeric does the same with larger wheels, each group holds 0 to 9999. Photo: CEphoto, Uwe Aranas, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0), [source](https://commons.wikimedia.org/wiki/File:Mechanical-calculator-Brunsviga-15-01.jpg). Scaled down.*

Sources: [[14]](#r14)[[5]](#r5), [bits.py](bits.py), [pg_money.py](pg_money.py)

<a id="nr-16"></a>
## `NR-16` Float Spacing
<!-- Number Representation |  | From which amount on a cent disappears, in 32 and in 64 bits -->
The marks on the computer's ruler aren't evenly spaced. A float always has the same **number** of digits, so the larger the amount, the wider the gap to the next one. When half a gap is wider than a cent, a cent that you add changes nothing.

![Two rising staircases on logarithmic axes. The gap of a 32-bit float crosses one cent near 100,000 euros, the gap of a 64-bit float near 70 trillion](./figures/spacing.svg)
*Figure 13: The gap doubles each time the amount doubles. At 262,144 a cent vanishes in 32 bits, at 141 trillion in 64 bits. Computed by spacing.py. Both axes grow by factors of ten.*

By hand, for 32 bits, which leave 24 binary digits: 262,144 is 2¹⁸. The gap above it is 2¹⁸ / 2²³ = 1/32 = 0.03125. Half of it is 0.0156, more than one cent, so 262,144.00 + 0.01 is rounded back to 262,144.00.

```text
$ python3 spacing.py
       amount   step, 32 bits   step, 64 bits
          130     1.52588e-05        2.84e-14
       10,000     0.000976562        1.82e-12
      131,072        0.015625        2.91e-11
      262,144         0.03125        5.82e-11
    1,000,000          0.0625        1.16e-10
  259,800,000              16        2.98e-08
1,000,000,000,000           65536        0.000122
32 bits: a cent added to 262,144 disappears (262,144.00)
64 bits: a cent added to 140,737,488,355,328 disappears
        1 payments of 129.90 in 32 bits:         129.90, correct         129.90, off         -0.00
    1,000 payments of 129.90 in 32 bits:     129,898.91, correct     129,900.00, off         -1.09
  100,000 payments of 129.90 in 32 bits:  12,998,100.00, correct  12,990,000.00, off      8,100.00
  500,000 payments of 129.90 in 32 bits:  64,514,352.00, correct  64,950,000.00, off   -435,648.00
2,000,000 payments of 129.90 in 32 bits: 256,514,352.00, correct 259,800,000.00, off -3,285,648.00
```

- **The last five lines** are one day of the reference platform added up in a 32-bit float. After 100,000 payments the total is too high, after 500,000 too low, and in the evening 3,285,648 EUR are missing. Between 2.1 and 33.5 million (2²¹ and 2²⁵) the gaps are a quarter to 2 euros wide, and each payment of 129.90 adds 130. Above that the gaps are 4, then 8, then 16 wide, and each payment adds 128.
- **For a double the trouble starts much later.** It takes 1,446,655 additions of 129.90 until its total prints a wrong cent (**calc**, [arithmetic.py](arithmetic.py)). That's less than one day of this platform.
- **Order matters too**, and so does the version of the language. Two programs that add the same doubles in another order can end with different last digits. Python's `sum` has corrected for its own rounding since version 3.12: ten times 0.1 is 0.9999999999999999 in Python 3.9 and 1.0 in 3.14, both run on this machine. So two systems that add doubles can differ in the last digits, although neither of them has a bug. Compare whole cents.

Sources: [[26]](#r26) for Python's `sum`, [spacing.py](spacing.py), [arithmetic.py](arithmetic.py)

<a id="nr-17"></a>
## `NR-17` Float-to-Integer Truncation
<!-- Number Representation |  | How the way out of floats loses a cent at the door -->
"Then I multiply by 100 and make it a whole number." That's the right idea with a trap in it. Turning a float into an integer **cuts**, and a number that lies a hair too low loses a whole cent.

| Price | × 100 as a double | Cut | Rounded first |
|---:|---:|---:|---:|
| 129.90 | 12990.0 | 12990 | 12990 |
| 19.99 | 1998.9999999999998 | **1998** | 1999 |
| 64.10 | 6409.999999999999 | **6409** | 6410 |
| 1.15 | 114.99999999999999 | **114** | 115 |

Of the 100,000 amounts from 0.00 to 999.99, cutting gets 4,586 wrong, 4.6 %, always one cent too low. Rounding first gets none of the first million wrong (**calc**, [arithmetic.py](arithmetic.py)).

That works only for amounts that have two digits already. A **calculated** half is often not a half inside: 1.005 × 100 is 100.49999999999999, so every rule gives 100 and not 101, and Python's `round(2.675, 2)` gives 2.67. No rounding rule can repair that, because the half was lost before the rule saw it. Calculate rates in whole numbers, or in a decimal that was made from text ([sums.py](sums.py)).

Better still: never let it become a float. Read the text "19.99" as digits, as step 2 of `BY-27` does.

<a id="nr-18"></a>
## `NR-18` Decimal Types
<!-- Number Representation |  | What an exact decimal costs in time and space -->
A decimal type is Lea's ruler inside a computer. It's exact for tenths, still inexact for thirds, and the processor has no fast instruction for PostgreSQL's kind of it, so it takes longer. Five million rows, added up by one process with all data in memory:

```text
$ python3 sum_bench.py
5,000,000 rows        count      sum   difference   MB per million rows   result of sum
bigint              178 ms   226 ms        48 ms                  36.2   64950000000
numeric(12,2)       184 ms   329 ms       145 ms                  36.2   649500000.00
double precision    183 ms   221 ms        38 ms                  36.2   649499999.9387538
```

- **Read the column "difference"**: the time for the sum without the time for walking over the rows. There the decimal takes roughly 3 to 5 times as long as the integer, some 0.02 millionths of a second more per row. The whole query takes about half as long again.
- **Space is the same.** 129.90 takes 7 bytes as `numeric` and 8 as `bigint`, and a row with one column is padded to the same size. In a table with many columns a byte more or less can count.
- **The double** saves no time against the integer here, and its result is wrong behind the point: six cents after 5 million rows.
- **The choice** is rarely about speed. A query that adds 5 million rows on every page view needs another plan, not another type. Take `bigint` because an integer can't hold half a cent by accident, and `numeric` where half a cent is what you need.

Sources: [[5]](#r5) for the sizes, [sum_bench.py](sum_bench.py) for the times.

<a id="dr-19"></a>
## `DR-19` Rounding Drift
<!-- Drift & Repair | A million half cents | What a rounding rule costs over 1,000 payments -->
One payment loses less than a cent. What do a thousand lose? That depends on whether the errors point in the same direction. The fee of 2.9 % on 1,000 random orders, with three rules:

![Three curves over 1,000 payments. Cut to cents, the sum falls in a straight line to minus 4.90 euros. Half up and half even stay near zero](./figures/drift.svg)
*Figure 14: Errors in one direction add up, errors in both directions mostly cancel. At this scale the two half rules lie on top of each other. Computed by drift.py.*

```text
$ python3 drift.py
payments          cut     half up   half even   (drift in cents)
       1         -0.2        -0.2        -0.2
      10         -5.1        -0.1        -0.1
     100        -52.9         1.1         1.1
     500       -246.3         8.7         7.7
    1000       -490.4        14.6        13.6
half even, 200 other days: between -12 and 16 cents on 180 of them
```

- **Cutting has a price you can work out**: on average half a cent per payment. 1,000 × 0.5 = 500 cents, and the run says 490.
- **The two half rules** end 1 cent apart. They only differ if a fee is exactly in the middle.
- **It isn't zero.** On 180 of 200 simulated days half even ended between 12 cents too little and 16 too much. Rounding to the nearest is a walk with small steps in both directions, not a promise.

<a id="dr-20"></a>
## `DR-20` Drift per Million
<!-- Drift & Repair |  | Which part of a rounding rule is worth money, on a million orders -->
The same on a million orders of three items each, with integers only, and compared with the exact sum:

```text
$ python3 rounding_lab.py
10.00 over 49.90, 65.00, 15.00: [384, 500, 116]
fees before rounding 4,409,036.48 EUR, exact ties 3,154
  down         -4,955.39 EUR
  half down        +5.68 EUR
  half even       +21.21 EUR
  half up         +37.22 EUR
  up           +5,012.49 EUR
discount, parts rounded alone: {'-1 cent': '125,211', '+0 cent': '749,586', '+1 cent': '125,203'}
discount, largest remainder:  0 orders wrong
```

- **The direction is worth money.** Always down gives away 4,955 EUR per million orders. At 2,000,000 orders a day that's 9,911 EUR a day. Always up takes 5,012 EUR too much from the shops that pay the fee.
- **The half is worth little.** Half up and half down differ by exactly the ties: 3,154 × 0.01 = 31.54 EUR, and 37.22 - 5.68 is the same number.
- **"Half even has no drift"** holds for evenly spread amounts. Prices end in 90, 95, 99, 00 and 50, and here it drifts by +21.21 EUR.
- **Some halves can't happen.** Tax of 19 % inside a price is price × 19 / 119. For an exact half, 38 × price would have to be 119 × an odd number. The left side is even, the right side odd. There the rule for halves never matters.
- **The last two lines** belong to the voucher of `RO-09`: rounded part by part, 125,211 + 125,203 = 250,414 orders are off by a cent. With the largest remainder, none is.

Sources: **calc**, [rounding_lab.py](rounding_lab.py)

<a id="dr-21"></a>
## `DR-21` Partial Refunds
<!-- Drift & Repair |  | How four refunds give back exactly the tax that was charged -->
The reference order was paid without a voucher, 129.90. The two mugs go back on Monday, the teapot on Tuesday, the tea on Friday. With each item its tax goes back. Round each refund alone, and at the end a cent of tax was never returned. The cure: round the **total** that has gone back so far, and book what's new.

| Returned | Total returned | Tax in it, exact | Rounded | Booked now | Each one alone |
|---|---:|---:|---:|---:|---:|
| first mug | 24.95 | 3.9836 | 3.98 | 3.98 | 3.98 |
| second mug | 49.90 | 7.9672 | 7.97 | **3.99** | 3.98 |
| teapot | 114.90 | 18.3454 | 18.35 | 10.38 | 10.38 |
| tea | 129.90 | 20.7403 | 20.74 | 2.39 | 2.39 |
| Sum | | | | 20.74 | **20.73** |

It always ends right, because the last total is the invoice itself. The price of this is an odd-looking second mug: 3.99 of tax where the first had 3.98.

**With the voucher of `RO-09`** less was paid, so less goes back: 23.03 for each mug (46.06 / 2), 60.00 and 13.84, together 119.90. The tax inside 119.90 is 19.14, booked as 3.68, 3.67, 9.58 and 2.21. That's what the stored discounts are for. A refund by the price list would give away the 10.00 of the voucher (**calc**, [sums.py](sums.py)).

**Two refunds at the same moment** would both read the same old total. So the check and the change are one statement in the database (in PostgreSQL's normal mode, `READ COMMITTED`; the stricter modes end the second one with an error, and the program has to try again). A payment of 12990 and three refunds of 6400:

```sql
UPDATE pay SET refunded = refunded + 6400
WHERE id = 'pay_3K8D2WQ7' AND refunded + 6400 <= captured
RETURNING refunded;
```

```text
$ python3 pg_money.py
...
refunds of 64.00 on a payment of 129.90, one after the other
  refunded: 6400
  refunded: 12800
  refunded: no row changed, refused
```

The third one finds no row that fits, changes nothing and is refused. The database makes a second `UPDATE` of the same row wait until the first is done, and then checks the condition again with the new total. The program tries that too: with two open connections and two refunds of 6500, the second one waits and then gets nothing. End its transaction at once: although it changed nothing, it holds the lock on the row until then, and the next refund would wait. The tax needs no second look at the table: the statement returns the new total, and the tax to book is tax(new total) - tax(new total - 6400). What stops the **same** refund from being sent twice is a key, see [Idempotency](../idempotency/README.md).

Sources: **calc**, [step4.py](build/step4.py), [pg_money.py](pg_money.py)

<a id="cu-22"></a>
## `CU-22` Sub-Cent Prices
<!-- Currency | Finer than a coin | How to bill 0.0004 per call and still print an invoice -->
A price can be smaller than a cent, a payment can't. Keep the price in a finer unit and round **once**, on the invoice. That's the pump at the gas station.

| Step | Value (**calc**) |
|---|---|
| Price per call | 0.0004 EUR = 400 millionths of a euro |
| Calls in the month | 12,345,678 |
| Product, exact | 12,345,678 × 400 = 4,938,271,200 millionths = 4,938.2712 EUR |
| On the invoice | 4,938.27 EUR. The rest of 0.0012 is dropped, and the contract says so |
| Rounded for every call instead | 12,345,678 × 0.00 = **0.00 EUR** |

Google's message type for money has whole units plus `nanos`, billionths of a unit, and both must have the same sign. An int64 that counts billionths of a euro ends at 9.2 billion EUR: enough for a price, too small for the balance of a large bank.

Sources: [[15]](#r15)

<a id="dr-23"></a>
## `DR-23` Float-to-Integer Migration
<!-- Drift & Repair |  | How to change a running shop from floats to cents, with proof -->
The old column is a double with ten years of orders in it. It can't be converted in one night, because nobody knows what's in it.

1. **Add** two columns, `total_minor bigint` and `currency`. New code writes the old column and the new ones.
2. **Fill** old rows in small batches with `round(total::numeric * 100)`, for currencies with two digits. Never with a cut (`NR-17`): 4.6 % of the amounts below 1,000.00 would lose a cent.
3. **List** every row with more than two digits: `WHERE total::numeric <> round(total::numeric, 2)`. These are old bugs, and a person decides about each kind. Rounded away in step 2, they'd be hidden forever.
4. **Compare** the sums per day and currency with the invoices that were really sent. The invoice wins, not the column.
5. **Read** from the new columns, watch one full month with its closing, then drop the old one.

Between steps 1 and 5 an old copy of the program may still write only the old column. So go on comparing until none is left, and read from the new columns only then. Fill again only rows in which `total_minor` is empty or differs from `round(total::numeric * 100)`, and leave out the rows that a person has decided in step 3. Those need a mark of their own, or the next filling undoes the decision. How to change a running database in steps that can be undone is the subject of [Expand & Contract](../../../system-design/system-evolution/expand-contract/README.md).

One trap in steps 2 and 3: PostgreSQL turns a double into a `numeric` with 15 significant digits. 129.90 arrives as 129.9, which is what you want. From 10 trillion on, the cents don't fit any more: 12,345,678,901,234.56 arrives as ...234.6. Look at the largest rows by hand.

Sources: **calc**, [arithmetic.py](arithmetic.py), and the casts in [pg_money.py](pg_money.py)

<a id="rc-24"></a>
## `RC-24` Patriot at Dhahran, 1991
<!-- Real Cases | When the last digit won | How a tenth of a second became 687 meters -->
**What people saw.** On February 25, 1991, a Scud missile hit an Army barracks at Dhahran, Saudi Arabia. 28 Americans died. A Patriot battery was there to stop it, and it didn't engage.

**What happened inside.** The system's clock counted tenths of a second as a whole number. That was exact, like coins. To work out where the missile would appear next, the program turned the count into seconds, in registers of 24 bits. (A register is the small box in which a processor calculates.) A tenth doesn't fit into 24 bits, so the time was too small, by more with every hour. The radar then looked at the wrong piece of sky. The investigators of the US Congress printed the table. They name the 24 bits and the results, but not the place of the cut. By our own calculation it's after 23 binary places, because a tenth cut there gives all six of their values:

```text
$ python3 patriot.py
0.1 cut to 23 places = 0.099999904633, too small by 9.537e-08
hours     ticks   computed: slow by   report: slow by   report: off by
    1    36,000            0.0034 s          0.0034 s              7 m
    8   288,000            0.0275 s          0.0275 s             55 m
   20   720,000            0.0687 s          0.0687 s            137 m
   48 1,728,000            0.1648 s          0.1648 s            330 m
   72 2,592,000            0.2472 s          0.2472 s            494 m
  100 3,600,000            0.3433 s          0.3433 s            687 m
```

By hand for 100 hours: 100 × 3,600 × 10 = 3,600,000 ticks. Each is too short by 0.0000000954 seconds. 3,600,000 × 0.0000000954 = 0.343 seconds. The report's meters and seconds belong together at about 2,000 meters a second: 687 / 0.3433 = 2,001. For the Scud itself the report gives about 3,750 miles per hour, 1,676 meters a second. It doesn't explain the difference.

![A straight line from 0 to 687 meters over 100 hours, with the six values of the report on it. After 20 hours the target lies outside the window](./figures/patriot.svg)
*Figure 15: Each hour adds the same 7 meters. After about 20 hours the target was outside of the window in which the radar looked. Dots: the report. Line: patriot.py.*

| 1991 | |
|---|---|
| February 11 | the project office gets data from Israel: after 8 hours the window is off by 20 % |
| February 16 | a changed version of the software is released. It compensates for the error |
| February 21 | a message goes to the users: "very long run times" may cause a shift, and a software change is coming. It doesn't say how long is very long |
| February 25 | the battery at Dhahran has been running for over 100 hours. The Scud hits |
| February 26 | the changed software arrives at Dhahran |

**The cause** was the conversion of an exact count with a factor that isn't exact, over a run that nobody had expected to be so long. **What was changed**: software that compensates for the error. It existed nine days before the attack and arrived one day after it. Until then, switching the system off and on every few hours would have set the clock back to zero, in 60 to 90 seconds.

**The rule**: stay with the count for as long as you can (`CU-04`), and multiply the error of one step by the number of steps you'll really take (`NR-16`). At the stand: Lea wrote down a third too short, and then she multiplied it by 3.6 million.

Sources: [[16]](#r16)

<a id="rc-25"></a>
## `RC-25` Vancouver Stock Exchange Index
<!-- Real Cases |  | How an index lost half its value without a crash on the market -->
**What people saw.** The index of the exchange in Vancouver started at 1000 in January 1982. At the end of November 1983 it closed on a Friday at 524.811. After the weekend it stood at 1098.892.

**What happened inside.** The index was updated after each trade, about 3,000 times a day. Each time the result was **cut** to three digits behind the point, and the next update started from the cut number. Errors in one direction, fed back into the calculation.

| | Value |
|---|---|
| Wrong at the end | 1098.892 - 524.811 = 574.081 points (**calc**) |
| Reported loss | around 25 points a month |
| Our estimate | half of the last digit per cut: 3,000 × 0.0005 = 1.5 points a day, 31.5 in a month of 21 trading days (**calc**) |

The estimate has the right size and is a quarter too high. It assumes that every one of the 3,000 updates lost half a digit, and what happened in each one isn't in our source.

**What was changed**: the index was recalculated and corrected over a weekend. **The rule**: never feed a rounded value back into the next calculation. Keep the exact number and round what you show (`DR-19`, `DR-21`). At the stand: they cut the shares, put the cut shares back into the box as if they were everything, and shared again, 3,000 times a day.

This case rests on an encyclopedia that cites two newspapers of November 1983, which we didn't open. A list of rounding disasters at the University of Texas names the same papers, the same cut and the same 1098.892, and about 520 before it. The 3,000 updates a day and the 25 points a month are only in the encyclopedia.

Sources: [[17]](#r17)[[27]](#r27)

<a id="rc-26"></a>
## `RC-26` Balancer, November 2025
<!-- Real Cases |  | How rounding in the customer's favor cost 94.8 million dollars -->
**What people saw.** Balancer is a set of programs on Ethereum and other blockchains, in which people pool their digital coins so that others can swap one kind for another. On November 3, 2025, at 7:46 UTC, somebody began to empty some of these pools. Balancer estimates the theft of its users' funds at 94.8 million dollars. The security company BlockSec counts more than 125 million, together with several projects that run copies of the program.

**What happened inside.** A customer can ask for an exact amount to take **out**, and the program works out what they have to pay **in**. Before that, it scaled the amount out to a common unit and rounded it **down**. Usually that's the careful direction for what goes out. But here the rounded number was the basis for the price, so the payment came out too low as well.

Normally that's worth nothing. BlockSec took one of the attacks apart, and there the attacker first brought one balance down to 9 of the smallest units. Then a swap of 8.918 units was calculated as 8:

![A falling line on logarithmic axes. Cutting a number between 8 and 9 costs up to 11 percent of it, cutting one just above a million a ten-thousandth of a percent](./figures/balancer.svg)
*Figure 16: Cutting costs less than one unit. Whether that matters depends on how many units there are. The line is computed as 1 / (n + 1). The dot is the swap in BlockSec's analysis, checked by sums.py.*

(8.918 - 8) / 8.918 = 10.3 % (**calc**). On an amount of a million units the same cut loses at most 0.0001 %. That's why the pool had to be nearly empty first: only then are such tiny amounts a large part of it. A long series of swaps repeated the gain, each one with amounts chosen so that the most was cut.

**The cause**, in Balancer's own words, was "incorrect rounding" in this path. It needed two more conditions: rates that make the numbers uneven, and a pool that could be brought down to almost nothing. That's why other kinds of pools weren't hit by this attack.

**What was done**: newer pools of the same kind could still be paused, and were within minutes. Balancer counts about 45.7 million dollars as protected or recovered, 19.3 million of it in those paused pools. On November 5 it became impossible to open new pools of this kind. Balancer asks the owners of money in the old ones to move to V3, the newer version, which was running before the attack and has a fixed rounding direction for every single calculation.

**The rule**: "down" isn't a safe direction by itself. Ask for each rounding **who gains**, follow it to the final amount, and let it be the house, never the caller (`RO-07`). And test with the smallest amounts, not only with typical ones. At the stand: Nils takes 8.918 cents out of the box and pays for 8, and he comes back as often as he likes.

Sources: [[18]](#r18)[[19]](#r19)

# Build your own
A small money library in four steps, about 100 lines of Python, and a fifth program that breaks the shop that doesn't use it. Put all files into one folder, open a terminal in that folder and type `python3 step1.py`. The later steps import the earlier ones, so the names have to be right. Python 3.9 or later is enough.

<a id="by-27"></a>
## `BY-27` Money Type in Python
<!-- Build Your Own | From the wrong cent to the right one | See both errors, then count coins with a name on them -->
**Step 1: see it go wrong.** Both troubles of Level 1, in the smallest program that has them.

```python
# Two ways to lose money, in 12 lines. Run: python3 step1.py
print("1. Numbers that the computer can't hold")
print("   0.1 + 0.2        =", 0.1 + 0.2)
print("   0.1 + 0.2 == 0.3 =", 0.1 + 0.2 == 0.3)
print("   int(19.99 * 100) =", int(19.99 * 100), "cents")

print("2. A division that leaves a rest, in whole cents")
box = 1000                                  # 10.00 euros
each = box // 3                             # // cuts off what's behind the point
print("   three times", each, "=", 3 * each, "-> on the table:", box - 3 * each)
each = each + 1
print("   three times", each, "=", 3 * each, "-> missing in the box:", 3 * each - box)
```

```text
$ python3 step1.py
1. Numbers that the computer can't hold
   0.1 + 0.2        = 0.30000000000000004
   0.1 + 0.2 == 0.3 = False
   int(19.99 * 100) = 1998 cents
2. A division that leaves a rest, in whole cents
   three times 333 = 999 -> on the table: 1
   three times 334 = 1002 -> missing in the box: 2
```

The first block is Lea's notebook, the second the cent on the table. Whole numbers cure the first one and not the second.

**Step 2: count coins, and say which.** New: an amount is a whole number with a currency, it's read from text without a float, and it refuses to be mixed.

```python
# An amount that knows its currency. Run: python3 step2.py
from dataclasses import dataclass

DIGITS = {"EUR": 2, "USD": 2, "JPY": 0, "KWD": 3}      # digits behind the point, from ISO 4217

@dataclass(frozen=True)                                # frozen: nobody can change an amount later
class Money:
    minor: int                                         # 12990
    currency: str                                      # "EUR"

    @classmethod
    def parse(cls, text, currency):                    # "129.90" -> 12990, without a float
        digits = DIGITS[currency]
        whole, _, part = text.partition(".")
        if not (whole + part).isdecimal() or len(part) > digits:
            raise ValueError(f"{text} is not an amount in {currency}")
        return cls(int(whole + part.ljust(digits, "0")), currency)

    def __add__(self, other):
        if self.currency != other.currency:
            raise ValueError(f"can't add {self.currency} and {other.currency}")
        return Money(self.minor + other.minor, self.currency)

    def __str__(self):
        digits = DIGITS[self.currency]
        sign, n = "-" * (self.minor < 0), str(abs(self.minor)).rjust(digits + 1, "0")
        return f"{sign}{n[:-digits]}.{n[-digits:]} {self.currency}" if digits else f"{sign}{n} {self.currency}"

if __name__ == "__main__":
    mugs, teapot, tea = (Money.parse(t, "EUR") for t in ("49.90", "65.00", "15.00"))
    total = mugs + teapot + tea
    print("total:", total, "stored as", total.minor)
    for currency in ("EUR", "JPY", "KWD"):
        print("12990 minor units are", Money(12990, currency))
    for wrong in (lambda: total + Money(500, "USD"), lambda: Money.parse("500.00", "JPY"), lambda: Money.parse("1.234,50", "EUR")):
        try:
            wrong()
        except ValueError as error:
            print("refused:", error)
```

```text
$ python3 step2.py
total: 129.90 EUR stored as 12990
12990 minor units are 129.90 EUR
12990 minor units are 12990 JPY
12990 minor units are 12.990 KWD
refused: can't add EUR and USD
refused: 500.00 is not an amount in JPY
refused: 1.234,50 is not an amount in EUR
```

The three lines in the middle are the picture in `CU-05`. The three refusals are the errors that would have been silent: a mixed sum, a yen amount with cents, and a German number in an English field. For negative amounts `parse` refuses the sign on purpose: a refund is a decision of the program, not something that's typed with a minus.

<a id="by-28"></a>
## `BY-28` Allocation in Python
<!-- Build Your Own |  | The rule on the lid in eight lines of code -->
**Step 3: share out the box.** New: `allocate`. It calculates only with whole numbers. `//` cuts, and `%` is what's left by the cut.

```python
# Split an amount so that no cent is lost. Run: python3 step3.py
from step2 import Money

def allocate(total, weights):                           # total >= 0, weights >= 0, not all 0
    s = sum(weights)
    parts = [total * w // s for w in weights]           # 1. cut every part
    rests = [total * w % s for w in weights]            # 2. what each one lost by the cut
    order = sorted(range(len(weights)), key=lambda i: (-rests[i], i))   # most lost first, then the first in the list
    for i in order[:total - sum(parts)]:                # 3. one cent each, until none is left
        parts[i] += 1
    return parts

if __name__ == "__main__":
    print("equal shares:     ", allocate(1000, [1, 1, 1]))
    print("4, 2 and 1 hours: ", allocate(1000, [4, 2, 1]))
    voucher = allocate(1000, [4990, 6500, 1500])
    print("voucher of 10.00: ", voucher, "sum", sum(voucher))
    to_pay = [price - off for price, off in zip([4990, 6500, 1500], voucher)]
    print("left to pay:      ", *(Money(m, "EUR") for m in to_pay), "sum", Money(sum(to_pay), "EUR"))
```

```text
$ python3 step3.py
equal shares:      [334, 333, 333]
4, 2 and 1 hours:  [571, 286, 143]
voucher of 10.00:  [384, 500, 116] sum 1000
left to pay:       46.06 EUR 60.00 EUR 13.84 EUR sum 119.90 EUR
```

The first line is the first evening, the second is the Saturday with the rule on the lid. The third is the voucher, and the tea gets its cent.

<a id="by-29"></a>
## `BY-29` Refunds in Python
<!-- Build Your Own |  | Tax inside a price, and running totals that end at zero -->
**Step 4: give it back.** New: a percentage with a named rule (half goes up), and refunds that round the running total.

```python
# Tax inside a price, and refunds that end at exactly the same tax. Run: python3 step4.py
def tax_inside(gross, percent):                         # 19 % inside 12990 = 12990 * 19 / 119, half goes up
    n, d = gross * percent, 100 + percent
    return (2 * n + d) // (2 * d)

class Payment:
    def __init__(self, captured, percent):
        self.captured, self.percent = captured, percent
        self.refunded = self.tax_back = 0               # running totals

    def refund(self, amount):
        if amount <= 0 or self.refunded + amount > self.captured:
            raise ValueError(f"only {self.captured - self.refunded} left, not {amount}")
        self.refunded += amount
        tax_now = tax_inside(self.refunded, self.percent)   # round the TOTAL that went back ...
        part = tax_now - self.tax_back                      # ... and book what's new
        self.tax_back = tax_now
        return part

if __name__ == "__main__":
    payment, alone = Payment(12990, 19), 0
    print("tax inside 12990:", tax_inside(12990, 19))
    for name, amount in (("mug", 2495), ("mug", 2495), ("teapot", 6500), ("tea", 1500)):
        part = payment.refund(amount)
        alone += tax_inside(amount, 19)
        print(f"{name:7} {amount:5}  tax back {part:5}  in all {payment.tax_back:5}  each one alone {alone:5}")
    try:
        payment.refund(1)
    except ValueError as error:
        print("one more cent:", error)
```

```text
$ python3 step4.py
tax inside 12990: 2074
mug      2495  tax back   398  in all   398  each one alone   398
mug      2495  tax back   399  in all   797  each one alone   796
teapot   6500  tax back  1038  in all  1835  each one alone  1834
tea      1500  tax back   239  in all  2074  each one alone  2073
one more cent: only 0 left, not 1
```

`//` divides and cuts. So that it rounds instead, the program adds half of the divisor before it cuts, and doubles everything first, because half of an odd number isn't whole: `(2 * n + d) // (2 * d)`. For 12 / 5 = 2.4 that's 29 // 10 = 2, and for 5 / 2 = 2.5 it's 12 // 4 = 3. It needs no float. The second mug gets 399, and at the end 2074 have gone back, as many as were in the price. Alone, it would be 2073.

<a id="by-30"></a>
## `BY-30` Break It
<!-- Build Your Own |  | The first order that's wrong in a shop with floats -->
**Step 5: now without all this.** The same shop, written with floats, on 10,000 random orders. How long does it take until the first cent is wrong?

```python
# Break it: a shop that calculates with floats, and the first order that's wrong. Run: python3 step5.py
import random
from step3 import allocate
random.seed(14)
wrong_sum = wrong_cut = wrong_voucher = 0
first = {}
N = 10_000
for number in range(1, N + 1):
    cents = [random.randrange(1, 100) * 100 + random.choice([90, 95, 99, 0, 50]) for _ in range(3)]
    euros = [c / 100 for c in cents]
    total = euros[0] + euros[1] + euros[2]
    if total != sum(cents) / 100:                       # compared with ==
        wrong_sum += 1; first.setdefault("sum", (number, euros, total))
    if int(total * 100) != sum(cents):                  # cut to cents
        wrong_cut += 1; first.setdefault("cut", (number, euros, int(total * 100)))
    parts = [round(10 * e / total, 2) for e in euros]
    if round(sum(parts), 2) != 10:                      # voucher, each part rounded alone
        wrong_voucher += 1; first.setdefault("voucher", (number, euros, parts))
    assert sum(allocate(1000, cents)) == 1000           # ours: never
for name, count in (("sum", wrong_sum), ("cut", wrong_cut), ("voucher", wrong_voucher)):
    number, euros, got = first[name]
    print(f"{name:8} {count:5} of {N} wrong, first order {number}: {euros} -> {got}")
print(f"allocate     0 of {N} wrong")
```

```text
$ python3 step5.py
sum       2121 of 10000 wrong, first order 6: [22.9, 84.9, 16.5] -> 124.30000000000001
cut       1020 of 10000 wrong, first order 12: [14.9, 12.99, 36.9] -> 6478
voucher   2479 of 10000 wrong, first order 2: [95.99, 38.9, 85.0] -> [4.37, 1.77, 3.87]
allocate     0 of 10000 wrong
```

- **The second order** already splits its voucher wrong: 4.37 + 1.77 + 3.87 = 10.01.
- **The sixth** fails if somebody compares its total with `==`.
- **The twelfth** loses a cent when it's cut to whole cents: 6478 instead of 6479.
- **A test with one order** would have passed. The reference order passes the first two checks as well.

Change `random.seed(14)` and see how early your first wrong order comes.

The other programs of this page print the tables of Level 2 and 3: [bits.py](bits.py), [spacing.py](spacing.py), [drift.py](drift.py), [rounding_lab.py](rounding_lab.py), [arithmetic.py](arithmetic.py), [patriot.py](patriot.py) with Python alone, [sums.py](sums.py) for every sum that the text works out by hand, [readers.py](readers.py) with Node.js and jq, [pg_money.py](pg_money.py) and [sum_bench.py](sum_bench.py) with PostgreSQL 17 ([pg.py](pg.py) starts it, [schema.sql](schema.sql) prepares it).

<a id="by-31"></a>
## `BY-31` Exercises
<!-- Build Your Own |  | Four questions from easy to hard, with answers that ran -->
**1. Three currencies.** Three children share 10 dinars of Kuwait, 1,000 yen and 10 euros. What does each get? Use your `Money` and `allocate`. (Save the answers as `ex1.py` to `ex4.py` in the same folder.)

<details><summary>Answer</summary>

```python
# Exercise 1: 10.000 Kuwaiti dinars, 1,000 yen and 10.00 euros for three children
from step2 import Money
from step3 import allocate
for text, currency in (("10.000", "KWD"), ("1000", "JPY"), ("10.00", "EUR")):
    parts = allocate(Money.parse(text, currency).minor, [1, 1, 1])
    print(*(Money(p, currency) for p in parts), sep=" | ")
```

```text
$ python3 ex1.py
3.334 KWD | 3.333 KWD | 3.333 KWD
334 JPY | 333 JPY | 333 JPY
3.34 EUR | 3.33 EUR | 3.33 EUR
```

Yen and euros have the same number of coins here, 1,000, so the shares are 334, 333 and 333. The dinar has a digit more: 10,000 fils, shared as 3,334, 3,333 and 3,333. The odd coin is one fils, one yen or one cent.

</details>

**2. "The last line takes the rest."** A colleague rounds each part (half goes up) and gives the last line whatever is left. It always adds up. Find an order for which it's absurd.

<details><summary>Answer</summary>

```python
# Exercise 2: "the last line takes the rest", with a voucher of 1.00 over 200 equal lines
from step3 import allocate
def last_takes_rest(total, weights):
    s = sum(weights)
    parts = [(2 * total * w + s) // (2 * s) for w in weights[:-1]]     # rounded, half goes up
    return parts + [total - sum(parts)]
bad, good = last_takes_rest(100, [1] * 200), allocate(100, [1] * 200)
print("last takes the rest: sum", sum(bad), " first line", bad[0], " last line", bad[-1])
print("largest remainder:   sum", sum(good), " first line", good[0], " last line", good[-1])
```

```text
$ python3 ex2.py
last takes the rest: sum 100  first line 1  last line -99
largest remainder:   sum 100  first line 1  last line 0
```

Each of 200 equal lines should get half a cent. Rounded up that's one cent for 199 lines, 199 cents in all, so the last one gets 100 - 199 = -99. A discount that makes one line dearer.

</details>

**3. A credit note.** The invoice shared 10.00 over three equal lines. The credit note calls `allocate(-1000, ...)`. Does it give back to each line what the line had?

<details><summary>Answer</summary>

```python
# Exercise 3: a credit note is the mirror image of its invoice
from step3 import allocate
def allocate_signed(total, weights):
    parts = allocate(abs(total), weights)
    return parts if total >= 0 else [-p for p in parts]
three = [1, 1, 1]
print("invoice:           ", allocate_signed(1000, three))
print("credit note:       ", allocate_signed(-1000, three))
print("minus sign inside: ", allocate(-1000, three), "<- another child pays the odd cent back")
```

```text
$ python3 ex3.py
invoice:            [334, 333, 333]
credit note:        [-334, -333, -333]
minus sign inside:  [-333, -333, -334] <- another child pays the odd cent back
```

No. In Python `//` rounds down, also below zero, so -333.33 becomes -334, and the extra cents then go to the first two lines. Share out the amount without its sign, and put the sign back. In Java and Go, `/` cuts toward zero: three times -333 is -999, no cent seems to be left to hand out, and one stays missing. In a real shop, don't calculate the credit note at all: read what was stored for the invoice.

Sources: [[24]](#r24)[[25]](#r25) for Java and Go

</details>

**4. A price of 0.0004 euros.** A customer makes 12,345,678 calls in a month. What's on the invoice if you round once, and what if you round each call?

<details><summary>Answer</summary>

```python
# Exercise 4: a price of 0.0004 euros per call, 12,345,678 calls in a month
calls, micro = 12_345_678, 400                         # 400 millionths of a euro per call
exact = calls * micro                                  # millionths of a euro
once = (2 * exact + 10_000) // 20_000                  # to cents, once, half goes up
each = calls * ((2 * micro + 10_000) // 20_000)        # to cents, for every call
print("rounded once:", once, "cents, rest", exact - once * 10_000, "millionths")
print("rounded per call:", each, "cents")
```

```text
$ python3 ex4.py
rounded once: 493827 cents, rest 1200 millionths
rounded per call: 0 cents
```

4,938.27 EUR against nothing at all. The rest of 1,200 millionths is 0.0012 EUR.

</details>

# Reference
To look things up: the mistakes, the formulas, the words and the sources.

<a id="rf-32"></a>
## `RF-32` Common Mistakes
<!-- Reference | Look things up | What people believe about money in programs, and why it's wrong -->
| What people say | What's true |
|---|---|
| "Integers solve the problem" | they solve the notebook, not the coin on the table. 1000 / 3 leaves a rest in every number system |
| "We use decimals, so it's exact" | exact for tenths, not for thirds. A decimal type needs the same rounding rule |
| "We round at the end" | that helps one short sum. It doesn't help a comparison with `==`, a cut to cents, or a total over a day |
| "A double has 15 digits, that's plenty" | for one amount, yes. After 1,446,655 payments of 129.90 the total shows a wrong cent |
| "Round it properly, then the float is harmless" | a calculated half may not be a half inside: 1.005 × 100 rounds to 100 |
| "Multiply by 100" | wrong for 26 currency codes, and with a cut it loses a cent on 4.6 % of the amounts below 1,000.00 |
| "Half even is the fair one" | on average, for evenly spread amounts. Shop prices aren't: +21.21 EUR per million orders |
| "Rounding down is the safe direction" | ask who gains at the end. At Balancer, down meant that the caller paid too little |
| "It's only a cent" | per order. At 2,000,000 orders a day, always cutting costs 9,911 EUR a day |
| "The database has a type called money" | its digits and its currency are a setting of the session, not a part of the value |

Sources: **calc**, from the topics above.

<a id="rf-33"></a>
## `RF-33` Formulas
<!-- Reference |  | The whole-number formulas, each with the reference order -->
| What | Formula | Example |
|---|---|---|
| Round n / d, half up, n ≥ 0 | (2n + d) // 2d | 2.9 % of 12990: n = 12990 × 29, d = 1000, gives 377 |
| Share of a part | total × weight // sum of weights | 1000 × 1500 // 12990 = 115 |
| Rest of a part | total × weight mod sum of weights | 6,150, and 6,150 / 12990 = 0.4734 |
| Tax inside a price | price × rate / (100 + rate) | 12990 × 19 / 119 = 2074.03, gives 2074 |
| Basis points | amount × points / 10,000 | 2.9 % = 290 points |
| Tax in a refund | rounded(total returned) - already booked | 797 - 398 = 399 |
| Gap of a float at x | 2^(floor(log₂ x) - 52), in 32 bits - 23 | 2^(18 - 23) = 0.03125 at 262,144 |
| Loss by always cutting | payments × half a cent | 2,000,000 × 0.005 = 10,000 EUR, simulated 9,911 |

Sources: **calc**

<a id="rf-34"></a>
## `RF-34` Glossary
<!-- Reference |  | Terms with an everyday image -->
| Term | Meaning | Image |
|---|---|---|
| Minor unit | the smallest unit a currency is counted in | the smallest coin |
| Exponent | how many digits stand behind the point | where the point sits on the price tag |
| Tie | a value exactly in the middle of two results | a coin on its edge |
| Allocation | splitting an amount so that the parts add up | sharing the cash box |
| Largest remainder | the odd units go to the parts that lost most by the cut | the rule on the lid |
| Drift | the sum of all rounding errors | a clock that loses a second a day |
| Double | a float of 64 bits, with 53 binary digits | a notebook with a longer line |
| Basis point | one hundredth of a percent | a centimeter on a 100-meter track |
| Truncation | cutting off the digits behind a place | scissors, not a pencil |

Sources: [[1]](#r1) for the minor unit, the rest is common usage.

<a id="rf-35"></a>
## `RF-35` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | SIX, maintenance agency of ISO 4217, List One, published 17 September 2026 [link](https://www.six-group.com/dam/download/financial-information/data-center/iso-currrency/lists/list-one.xml) | `read` |
| <a id="r2"></a>2 | Stripe Docs, "Supported currencies", opened December 2026 [link](https://docs.stripe.com/currencies?locale=en-US) | `read` |
| <a id="r3"></a>3 | Adyen Docs, "Currency codes and minor units", opened December 2026 [link](https://docs.adyen.com/development-resources/currency-codes) | `read` |
| <a id="r4"></a>4 | Stripe API reference, "The PaymentIntent object", opened December 2026 [link](https://docs.stripe.com/api/payment_intents/object.md) | `read` |
| <a id="r5"></a>5 | PostgreSQL 17 manual, 8.1 Numeric Types [link](https://www.postgresql.org/docs/17/datatype-numeric.html) | `read` |
| <a id="r6"></a>6 | RFC 8259, *The JavaScript Object Notation (JSON) Data Interchange Format*, section 6, 2017 [link](https://www.rfc-editor.org/rfc/rfc8259.txt) | `read` |
| <a id="r7"></a>7 | Python 3.14 documentation, Built-in Functions, `round` [link](https://docs.python.org/3.14/library/functions.html) | `read` |
| <a id="r8"></a>8 | ECMAScript 2027 draft, 21.3.2.29 Math.round [link](https://tc39.es/ecma262/multipage/numbers-and-dates.html) | `read` |
| <a id="r9"></a>9 | HM Revenue & Customs, VAT Notice 700, section 17.5 [link](https://www.gov.uk/guidance/vat-guide-notice-700) | `read` |
| <a id="r10"></a>10 | Court of Justice of the EU, C-484/06 Koninklijke Ahold, judgment of 10 July 2008, paragraphs 33 to 43 [link](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:62006CJ0484) | `read` |
| <a id="r11"></a>11 | Council Regulation (EC) No 1103/97, articles 4 and 5, in force according to the EU's register in December 2026 [link](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:31997R1103) | `read` |
| <a id="r12"></a>12 | PostgreSQL 17 manual, 8.2 Monetary Types [link](https://www.postgresql.org/docs/17/datatype-money.html) | `read` |
| <a id="r13"></a>13 | Python 3.14 tutorial, 15. Floating-Point Arithmetic: Issues and Limitations [link](https://docs.python.org/3.14/tutorial/floatingpoint.html) | `read` |
| <a id="r14"></a>14 | PostgreSQL 17.10, source file `numeric.c`, the format of a numeric [link](https://raw.githubusercontent.com/postgres/postgres/REL_17_10/src/backend/utils/adt/numeric.c) | `read` |
| <a id="r15"></a>15 | Google, `google/type/money.proto` [link](https://raw.githubusercontent.com/googleapis/googleapis/d4a9d154833094f4e365c3a8f194a2bf165d7480/google/type/money.proto) | `read` |
| <a id="r16"></a>16 | US General Accounting Office, *Patriot Missile Defense: Software Problem Led to System Failure at Dhahran, Saudi Arabia*, IMTEC-92-26, February 1992 [link](https://www.gao.gov/assets/imtec-92-26.pdf) | `read` |
| <a id="r17"></a>17 | Wikipedia, "Vancouver Stock Exchange", which cites the Wall Street Journal and the Toronto Star of November 1983 [link](https://en.wikipedia.org/wiki/Vancouver_Stock_Exchange) | `read` |
| <a id="r18"></a>18 | Balancer, "Nov 3 Exploit Post-Mortem", 18 November 2025 [link](https://medium.com/balancer-protocol/nov-3-exploit-post-mortem-51dcbeb6b020) | `read` |
| <a id="r19"></a>19 | BlockSec, "In-Depth Analysis: The Balancer V2 Exploit", November 2025 [link](https://blocksec.com/blog/in-depth-analysis-the-balancer-v2-exploit) | `read` |
| <a id="r20"></a>20 | Department of Finance Canada, "Government of Canada and Royal Canadian Mint Bid Farewell to the Canadian Penny", February 2013 [link](https://www.canada.ca/en/news/archive/2013/02/government-canada-royal-canadian-mint-bid-farewell-canadian-penny.html) | `read` |
| <a id="r21"></a>21 | Java SE 21 documentation, class `BigDecimal` [link](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/math/BigDecimal.html) | `read` |
| <a id="r22"></a>22 | Protocol Buffers documentation, "ProtoJSON Format", opened December 2026 [link](https://protobuf.dev/programming-guides/json/) | `read` |
| <a id="r23"></a>23 | Dougall Johnson, "Firestorm SIMD and FP Instructions", measurements of the Apple M1 [link](https://dougallj.github.io/applecpu/firestorm-simd.html) | `read` |
| <a id="r24"></a>24 | Java Language Specification SE 21, 15.17.2 Division Operator [link](https://docs.oracle.com/javase/specs/jls/se21/html/jls-15.html) | `read` |
| <a id="r25"></a>25 | The Go Programming Language Specification at tag go1.27.0, Arithmetic operators [link](https://raw.githubusercontent.com/golang/go/go1.27.0/doc/go_spec.html) | `read` |
| <a id="r26"></a>26 | Python documentation, "What's New In Python 3.12", `sum()` [link](https://docs.python.org/3/whatsnew/3.12.html) | `read` |
| <a id="r27"></a>27 | Arbogast, "Disasters due to rounding error", University of Texas at Austin [link](https://web.ma.utexas.edu/users/arbogast/misc/disasters.html) | `read` |
