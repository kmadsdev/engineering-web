<!-- NW-13.32 | deep | M -->
# Cost Allocation & Showback
`NW-13.32` [Cloud](../../README.md) › Cloud Cost › FinOps · about 61 minutes

A company gets one bill for everything it runs in a cloud, and dozens of teams caused it. Cost allocation finds out who caused which part, and showback puts the answer in front of the people who can change it. After this page you can split a real bill to the cent, choose a fair rule for what belongs to nobody, and explain to a team lead why the number is right.

**Needs**: [Resource Tagging](../../accounts-access/resource-tagging/README.md), [Landing Zones & Account Structure](../../accounts-access/landing-zones-account-structure/README.md). **Leads to**: [Unit Economics](../unit-economics/README.md), [Budgets & Anomaly Alerts](../budgets-anomaly-alerts/README.md), [Savings Plans & Reserved Capacity](../savings-plans-reserved-capacity/README.md).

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
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">One Bill for Four</a></td><td>Why splitting a bill by four can be quick, polite and wrong</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Room, Name & Rule</a></td><td>How four people find a split that all of them accept</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">From the House to a Cloud</a></td><td>Which part of a cloud bill is the room, the name and the pot</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 17 minutes</td></tr>
    <!-- Allocation -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Allocation</h3>
    <h8>From a line to a team</h8></td>
    <td nowrap><code>AL-04</code></td><td><a href="#al-04">Path of a Bill Line</a></td><td>Which steps lead from the provider's meter to a team's page</td></tr>
    <tr><td nowrap><code>AL-05</code></td><td><a href="#al-05">Accounts & Tags</a></td><td>How a machine gets an owner, and why old machines stay nameless</td></tr>
    <tr><td nowrap><code>AL-06</code></td><td><a href="#al-06">Shared Cost Keys</a></td><td>Three rules for a pot of $234,914, and who gets poorer with each</td></tr>
    <tr><td nowrap><code>AL-07</code></td><td><a href="#al-07">Billed & Amortized Cost</a></td><td>Why the invoice's number is the wrong one to show a team</td></tr>
    <!-- Team Accountability -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Team Accountability</h3>
    <h8>Numbers that change something</h8></td>
    <td nowrap><code>TA-08</code></td><td><a href="#ta-08">Showback vs Chargeback</a></td><td>What changes when a team sees its cost, and what when it pays</td></tr>
    <tr><td nowrap><code>TA-09</code></td><td><a href="#ta-09">Team Cost Report</a></td><td>The six lines that a team can act on</td></tr>
    <tr><td nowrap><code>TA-10</code></td><td><a href="#ta-10">Allocation Coverage</a></td><td>How the owned share of a bill grows, and when to stop</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 25 minutes</td></tr>
    <!-- One Hour -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>One Hour</h3>
    <h8>In slow motion</h8></td>
    <td nowrap><code>HR-11</code></td><td><a href="#hr-11">Path of One Machine Hour</a></td><td>What happens to one hour between ten in the evening and Max's coffee</td></tr>
    <tr><td nowrap><code>HR-12</code></td><td><a href="#hr-12">Billing Row Format</a></td><td>A real public row, field by field, and a zero that only rounding made</td></tr>
    <tr><td nowrap><code>HR-13</code></td><td><a href="#hr-13">Late Rows & Month Close</a></td><td>Why yesterday's number changes today, and when a month may be booked</td></tr>
    <tr><td nowrap><code>HR-14</code></td><td><a href="#hr-14">FOCUS Specification</a></td><td>One set of column names for the bills of several providers</td></tr>
    <!-- Splitting What's Shared -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Splitting What's Shared</h3>
    <h8>Pods, promises and arguments</h8></td>
    <td nowrap><code>SP-15</code></td><td><a href="#sp-15">Kubernetes Cost Allocation</a></td><td>Three fair ways to divide one machine, and what each one rewards</td></tr>
    <tr><td nowrap><code>SP-16</code></td><td><a href="#sp-16">Commitment Discount Sharing</a></td><td>Who gets the cheap price, those who planned or those who were lucky</td></tr>
    <tr><td nowrap><code>SP-17</code></td><td><a href="#sp-17">Allocation Disputes</a></td><td>When a team says the number is wrong, and is right</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>What happened to others</h8></td>
    <td nowrap><code>RC-18</code></td><td><a href="#rc-18">Troy Hunt, 2021: 31 Days Unseen</a></td><td>How a file that grew past a limit cost AU$11,000</td></tr>
    <tr><td nowrap><code>RC-19</code></td><td><a href="#rc-19">Netflix, 2020: Cost Next to the Table</a></td><td>What owners of data did when they saw its cost</td></tr>
    <tr><td nowrap><code>RC-20</code></td><td><a href="#rc-20">Airbnb, 2020: Cost of the Caller</a></td><td>Why the second version of the numbers asked who calls, and not who runs</td></tr>
    <tr><td nowrap><code>RC-21</code></td><td><a href="#rc-21">AWS, July 2026: Estimates in the Trillions</a></td><td>How a failed table of units blew up the estimates, and an alarm that called nobody</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 8 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>Python, no packages</h8></td>
    <td nowrap><code>BY-22</code></td><td><a href="#by-22">Bill Splitter in Four Steps</a></td><td>How to turn twelve lines of a bill into four numbers that add up</td></tr>
    <tr><td nowrap><code>BY-23</code></td><td><a href="#by-23">Break It</a></td><td>One wrong letter that no sum can find, and one cent that stops everything</td></tr>
    <tr><td nowrap><code>BY-24</code></td><td><a href="#by-24">Exercises</a></td><td>One more night in the pool, the split in SQL, and a credit that comes too late</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 3 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Corrections, terms, sources</h8></td>
    <td nowrap><code>RF-25</code></td><td><a href="#rf-25">What People Get Wrong</a></td><td>Eight sentences that sound right, and what's true instead</td></tr>
    <tr><td nowrap><code>RF-26</code></td><td><a href="#rf-26">Formulas & Glossary</a></td><td>The sums of the page, and its terms with their place in the house</td></tr>
    <tr><td nowrap><code>RF-27</code></td><td><a href="#rf-27">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
Four people, a holiday house and one bill. No computer needed.

<a id="id-01"></a>
## `ID-01` One Bill for Four
<!-- The Idea | A scene | Why splitting a bill by four can be quick, polite and wrong -->
Rosa, Paul, Max and Olga share a holiday house by a lake. Rosa, Paul and Max stay four weeks. Olga has to work and comes for one. Everybody has a room, the fridge is for all, and there's a pool with a heater.

![An open refrigerator in a dark kitchen. Green bottles stand in the door, fruit and vegetables lie in the lower drawers, jars, plates and a cheese on the shelves. Nothing has a name on it](./figures/fridge.jpg)
*Figure 1: A shared fridge. Whose bottles are these, and who pays for them? Without a name on them, nobody can say. Photo: W.carter, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:Open_refrigerator_with_food_at_night.jpg). Scaled down.*

On the last evening the bill arrives: 1,200 for everything. Paul divides by four and is done in ten seconds.

![Four pictures. In the first week Max turns the pool on because all pay it anyway: a night costs 10 and him 2.50. On the last evening Paul says 300 each. Olga objects that she was there for one week. Rosa asks who heated the pool, and nobody wrote it down](./figures/quarrel.svg)
*Figure 2: The quarrel starts on the last evening, but its cause is in the first picture. Max decides about 10 and pays 2.50.*

Nobody cheated. Max turned the heater on for 24 nights, because it felt free. **When everybody pays the same share, whoever uses more sends most of the cost to the others, and nobody sees it happen.** Splitting by four does have one advantage: it takes ten seconds. A better way has to be worth the extra work.

<a id="id-02"></a>
## `ID-02` Room, Name & Rule
<!-- The Idea |  | How four people find a split that all of them accept -->
Look at what's in the 1,200, and it falls into three kinds.

![The house cut open. Upstairs are four rooms, three used for four weeks and one for one week, together 520. The fridge holds 180 of food with a name on it and 60 without. The hallway with light, net and cleaning costs 200. The pool heater has its own meter and shows 24 nights, 240](./figures/house.svg)
*Figure 3: Rooms, named food and the metered pool have an owner: 940 of the 1,200. The food without a name and the hallway belong to everybody, and that's 260.*

1. **What's in your room is yours.** A room costs 50 a week. Because the house was booked for a whole month, the owner takes 20 % off, so it's 40. Olga pays one week, the others four.
2. **What has your name on it is yours.** That's the food with a label. The pool heater has its own meter, and Max is the one who turns it on, so his name is on that too.
3. **The rest goes into a pot, and the pot needs a rule.** Food without a name costs 60. Light, internet and cleaning cost 200. Nobody can say who used how much of the hallway lamp.

| | Rosa | Paul | Max | Olga | Together |
|---|---:|---:|---:|---:|---:|
| room, at 40 a week | 160 | 160 | 160 | 40 | 520 |
| food with a name | 80 | 60 | 30 | 10 | 180 |
| pool, 24 nights at 10 | | | 240 | | 240 |
| **own cost** | **240** | **220** | **430** | **50** | **940** |
| pot by heads, 65 each | 65 | 65 | 65 | 65 | 260 |
| *sum by heads* | *305* | *285* | *495* | *115* | *1,200* |
| pot by weeks, 20 a week | 80 | 80 | 80 | 20 | 260 |
| **sum by weeks** | **320** | **300** | **510** | **70** | **1,200** |

Both rules add up to 1,200, so arithmetic can't say which one is right. By heads, Olga pays more for the pot than for her room and her food. By weeks, she pays for the time she was there. The four agree on weeks. With the split by four, Olga would have paid 300 instead of 70. Paul pays 300 either way, which may be why he liked it.

Next summer they do it differently.

![Three pictures. On the first day the rules hang on the fridge: your room is yours, a name on it is yours, the rest goes by weeks. On the first Sunday a list shows Rosa 80, Paul 75 and Max 128, and Max sees that it's the pool. On the last evening the bill of 1,200 is split into 320, 300, 510 and 70, and Olga finds it fair](./figures/rules.svg)
*Figure 4: The rule comes before the bill, and the list comes every Sunday. Max can still decide whether warm water is worth 10 a night to him.*

The list on Sunday changes more than the split on the last evening. After the month, all Max can do is pay. After the first week, he can turn a knob. Perhaps he keeps the pool warm and gladly pays for it. That's fine too: now it's a decision.

<a id="id-03"></a>
## `ID-03` From the House to a Cloud
<!-- The Idea |  | Which part of a cloud bill is the room, the name and the pot -->
Companies rent computers by the hour from a cloud provider, a firm that owns huge halls full of them. Any engineer can start one in a minute, without asking anybody for money. Once a month one bill arrives for all of them. It has a line for each hour of each machine and each disk, often millions of lines, and most of them were caused by somebody who will never see the bill.

The company has the same three questions as the house. Whose room is it in? Is there a name on it? And what do we do with the rest?

![Above, four accounts like rooms, each with the machines of one team: Search, Payments, Checkout and Mail. Below, one account shared by all, with load-test machines labeled team Checkout, a disk labeled team Search, a disk without a name, and the network for everybody](./figures/rooms.svg)
*Figure 5: The same house as a cloud. The rooms are above, the fridge and the hallway below. The two white boxes are the pot.*

| Word | In the house | In plain words |
|---|---|---|
| **Account** | a room | a separate part of the cloud. If only one team uses it, everything in it is theirs |
| **Tag** | the name on the food | a small label on a machine or a disk, such as "team: Checkout" |
| **Untagged** | food without a name | something that costs money, and nobody knows whose it is |
| **Shared cost** | light and cleaning | something that all teams use and that can't be divided by looking at it |
| **Key** | by weeks or by heads | the rule that splits the shared cost |
| **Showback** | the list on Sunday | each team sees what it costs, and no money moves |
| **Chargeback** | paying your share at the end | the money really leaves the budget of the team |
| **Commitment** | booking the whole month | promising to rent for a long time, and paying less per hour for it |

**Where the picture stops being true.** The house has twelve lines on its bill, a company has millions, so programs do the work and a wrong rule is wrong a million times. In the house you can ask who ate the cheese. A machine can't tell you who started it, unless that was written down at the time. And in the cloud the bill may still change after it was split, because the provider corrects itself or gives money back.

**Where you've met it.** Perhaps you've shared a flat with one electricity meter for everybody. Many apartment houses divide the heating the same way as the four: one part by a meter in each flat, the rest by floor area. And if you've ever split a restaurant bill evenly after ordering only a soup, you were Olga.

**In one breath**: one bill comes for everybody, so you first give each person what's in their room and what has their name on it. What's left goes into a pot, and all agree on a rule for the pot before the bill comes. Then you show everybody their number while they can still change it.

Who finds the owner of millions of lines, which rule is fair when the pot holds almost a quarter of a million-dollar bill, and does a team really behave differently when it sees its number?

# Level 2: How it works
The house grows: 14 teams instead of four people, and 38 million lines instead of twelve.

The company is **Marola**, which sells tickets for concerts. Its programs run on rented computers. The four from the house now each lead a team: **Rosa** leads Search, **Paul** leads Payments, **Max** leads Checkout, where tickets are paid, and **Olga** leads Mail, a very small one. The words for this level:

- **AWS**, **Azure** and **Google Cloud**: the three largest cloud providers, from Amazon, Microsoft and Google. Prices and names on this page are mostly AWS's, the ideas hold for all.
- **Machine**: a rented computer, also called an instance or a VM (virtual machine). Its size is counted in **vCPU**, lanes of a processor. Ours has 4.
- **Resource**: anything you can rent and that has its own name in the bill: a machine, a disk, a database.
- **Row**: one line of the detailed bill, usually one resource in one hour with one kind of price. The table with all rows is the **export**. It arrives as a folder of files.
- **Load test**: machines that pretend to be thousands of customers, to see whether the shop holds. Max's team runs one on most nights, 24 of them in December, for ten hours. It's the pool heater.
- **List price**: the price without any discount. $1 has 100 cents, and all sums here are in US dollars.
- **Amortized cost**: a price that contains your share of something that was paid for the whole month or year, like the 40 instead of 50 for a room.
- **Platform team**: the engineers who run what all other teams use.

## Reference bill
In the last column, **set** is a value chosen for this page, **calc** is computed here, and **list** is the provider's price list.

| Parameter | Value | Origin |
|---|---|---|
| Marola's bill | $1,000,000 a month at list price | set |
| Rows in the export | 38 million a month | set |
| Accounts | 60, some used by one team, some by many | set |
| Teams, engineers | 14 and 60 | set |
| Found by account | $499,774 = 50.0 % | calc |
| Found by tag | $265,312 = 26.5 % | calc |
| The pot, without an owner | $234,914 = 23.5 % | calc |
| of that, support contract | $61,000 = 6.1 % | set, close to AWS's prices [[27]](#r27) |
| Own cost of Checkout | $137,715, the largest of the 14 teams | calc |
| Own cost of Office | $7,651, the smallest | calc |
| Machine | 4 vCPU, $0.192 an hour | list |
| The same with a commitment | 28 % off = $0.13824 an hour | set, calc |
| Load test of Checkout | 400 machines, 10 hours a night, 24 nights in December | set |
| Its cost at list price | 400 x 10 x 0.192 = $768 a night, $18,432 a month | calc |
| Nightly job | export there at 03:10, job starts at 03:15, page ready at 03:18 | set |
| An hour of an engineer | $100 | set |

The pool cost 10 a night, the load test costs $768. The shares of the lines are set in `allocate.py`, which prints all tables about the 14 teams.

<a id="al-04"></a>
## `AL-04` Path of a Bill Line
<!-- Allocation | From a line to a team | Which steps lead from the provider's meter to a team's page -->
In the house, Rosa went through the bill with a pencil. At Marola a program does it every night, and it asks the same questions in the same order.

![On the left the provider with its meters and the billing export of 38 million rows a month. In the middle the nightly job: account, tag, key and test, where a row goes on to the next step only if it has no owner. On the right the readers: a team page, daily, for showback, and accounting, in cents, for chargeback](./figures/parts.svg)
*Figure 6: Account, tag, key: room, name and rule. The fourth box is the one that makes people trust the other three.*

1. **Meters** count what each resource does: hours, gigabytes, requests.
2. The provider multiplies that by prices and delivers the **export**, a table in files. AWS refreshes it at least once a day until the month is final [[2]](#r2).
3. **Account**: if only one team uses the account of a row, that team is the owner.
4. **Tag**: otherwise the job reads the tag `team` on the row and compares it with the list of teams.
5. **Key**: what still has no owner goes into the pot, and the pot is split by a rule.
6. **Test**: the sum of all teams must equal the sum of the export. If a cent is missing, nothing is published.
7. The **team page** shows each lead their number. Accounting gets the same numbers.

Each step is cheaper and more exact than the one after it. An account can't be misspelled and nobody has to remember it. A tag is written by people. A key is a guess that all agreed on. So the goal isn't a cleverer key, but a smaller pot.

Sources: [[2]](#r2)

<a id="al-05"></a>
## `AL-05` Accounts & Tags
<!-- Allocation |  | How a machine gets an owner, and why old machines stay nameless -->
Your room has your things in it. That works as long as nobody else puts anything there. A **cloud account** is such a room, and a separate account per team finds half of Marola's money without a single label.

The other half stands in shared accounts. There, each resource needs a tag, which has two parts: `team = checkout`. AWS calls the left part the tag key. To keep it apart from the key that splits the pot, this page says **tag name**.

```mermaid
flowchart LR
  R["one row"] --> A{"Account of<br/>one team?"}
  A -->|"yes, 50.0 %"| T["That team"]
  A -->|no| G{"Tag on the<br/>list of teams?"}
  G -->|"yes, 26.5 %"| T
  G -->|"no, 23.5 %"| P["Pot"]
  P -->|"split by key"| T
```
*Figure 7: The question is "on the list of teams", not "is there a tag". A misspelled name is a tag too.*

Five things surprise people who start with tags on AWS:

- **A tag has to be activated before the bill knows it.** Engineers see it on the machine at once. The export shows it only after somebody has switched the tag name on in the company's main account, the one that gets the invoice. That's usually the platform team or finance. It's called activating, and that can take up to 24 hours [[3]](#r3).
- **The past stays nameless.** You can ask for up to 12 past months to be computed again, but that only decides if the tag name `team` is shown for those months. It adds no label to anything. A disk that was tagged in June stays untagged in May [[4]](#r4).
- **Some rows have no resource at all**: a support contract, a tax, a credit. A tag on a machine or a disk can't reach them. AWS also knows tags on whole accounts, and those do reach the credits and refunds of an account [[28]](#r28). In the house that's a name on the door: it helps where a room has one owner, and not with what was bought for all.
- **A name on the machine isn't a name on its disk.** Disks and their backups are resources of their own and need the tag too. When AWS starts a whole group of machines, it can copy the group's tags to the machines, but it doesn't copy them to the disks. The tags for the disks have to stand in the template from which the machines are started [[29]](#r29).
- **Spelling decides.** `checkout`, `Checkout` and `chekout` are three owners for a program.

The last one can be stopped where the resource is made. This **tag policy**, a rule file for all accounts of the company, says how the tag name is written, which values exist, and for which kinds of resources a wrong value is refused [[5]](#r5):

```json
{
  "tags": {
    "team": {
      "tag_key":      { "@@assign": "team" },
      "tag_value":    { "@@assign": ["checkout", "search", "payments", "mail"] },
      "enforced_for": { "@@assign": ["secretsmanager:ALL_SUPPORTED"] }
    }
  }
}
```

The braces and quotes are JSON, a usual way to write down names and their values for a program. The form comes from AWS's own example, and so does the last line: it enforces the rule for Secrets Manager, AWS's store for passwords. A real policy lists more services there. The tag name and the values are Marola's. `@@assign` means "set exactly this". As printed here, the policy checks only tags that somebody sets, and a machine without any tag passes. A second field, `report_required_tag_for`, lists the kinds of resources that must have the tag. Tools that create resources from a file, such as CloudFormation and Terraform, can then warn or stop before anything is created [[5]](#r5). A machine that somebody starts by hand still gets through. [Resource Tagging](../../accounts-access/resource-tagging/README.md) goes on from there.

Sources: [[3]](#r3)[[4]](#r4)[[5]](#r5)[[28]](#r28)[[29]](#r29)

<a id="al-06"></a>
## `AL-06` Shared Cost Keys
<!-- Allocation |  | Three rules for a pot of $234,914, and who gets poorer with each -->
Olga paid 65 for the pot by heads and 20 by weeks, and her own things cost 50. Marola's smallest team, Office, meets the same rule at a larger size.

![Two bars per team. Split by heads, the pot adds 12 percent to Checkout's own cost, 110 percent to Mail's and 219 percent to Office's. Split by own cost it adds 30.7 percent to every team](./figures/keys.svg)
*Figure 8: A split by heads is a tax on small teams. For Office it adds more than twice what the team itself costs. Eight of the 14 teams, computed by allocate.py.*

By hand: the pot by heads is 234,914 / 14 = $16,779.57 for each team. For Checkout that's 16,780 / 137,715 = 12 %, for Office 16,780 / 7,651 = 219 %.

```text
$ python3 allocate.py
found by  account 499,774.00 (50.0 %)  tag 265,312.00 (26.5 %)  shared 234,914.00 (23.5 %)
team            own cost          even  proportional         fixed
checkout      137,715.48    154,495.06    180,000.00    184,698.28
orders        107,112.04    123,891.62    140,000.00    154,094.84
search         91,810.32    108,589.89    120,000.00    103,556.02
seating        76,508.60     93,288.17    100,000.00     88,254.30
payments       61,206.88     77,986.45     80,000.00     72,952.58
web            53,556.02     70,335.59     70,000.00     65,301.72
mobile         45,905.16     62,684.73     60,000.00     57,650.86
data           45,905.16     62,684.73     60,000.00     57,650.86
partners       38,254.30     55,033.87     50,000.00     50,000.00
fraud          30,603.44     47,383.01     40,000.00     42,349.14
tickets        30,603.44     47,383.01     40,000.00     42,349.14
boxoffice      22,952.58     39,732.15     30,000.00     34,698.28
mail           15,301.72     32,081.29     20,000.00     27,047.42
office          7,650.86     24,430.43     10,000.00     19,396.56
sum           765,086.00  1,000,000.00  1,000,000.00  1,000,000.00
...
```

| Key | What it says | Take it for | Its weakness |
|---|---|---|---|
| by heads, "even" | each team the same | almost nothing | punishes small teams |
| by own cost, "proportional" | who uses much pays much | support, small services, everything that grows with the bill | your share changes when others change |
| fixed, here 20 % each for Checkout and Orders and 5 % for the others | agreed once a year | budgets that have to be planned | wrong as soon as teams change |
| by a measured use, such as gigabytes or requests | the meter at the pool | logs, databases, traffic | somebody has to build the meter |

"By weeks" in the house was a measured use: time in the house. **If you can measure who uses a shared thing, do that first, and spread only the rest by own cost.** AWS's support contracts, for example, are priced by the size of the bill. The one for large companies, Enterprise Support, costs 10 % of the first $150,000 a month, 7 % of the next $350,000, 5 % up to a million and 3 % above that [[27]](#r27). For Marola's other $939,000 that's 15,000 + 24,500 + 21,950 = $61,450, close to the $61,000 of the reference bill. So a team that runs more also causes more of the support, and own cost is a good key for it.

You don't have to program all this. AWS's **Cost Categories** put accounts and tags into groups by rules that you write, and split a shared group over the others evenly, in proportion or by fixed shares [[26]](#r26). A program of your own is needed for measured use, and for a rule that AWS doesn't have.

Leave a small pot alone if it isn't worth a rule. And a pot that nobody owns should still have a name on it: the platform team shows it as a line of its own, with its trend, or it grows in silence.

Sources: [[26]](#r26)[[27]](#r27)

<a id="al-07"></a>
## `AL-07` Billed & Amortized Cost
<!-- Allocation |  | Why the invoice's number is the wrong one to show a team -->
The house was booked for a month and became cheaper. Suppose the owner had taken the money for all rooms on the first day. Would the first day have cost 520, and the others nothing?

On a cloud bill it looks just like that. Marola has promised to rent a machine for a year, at 28 % off, and pays for it month by month. AWS calls one kind of such a promise a **savings plan**: you commit to a fixed amount per hour and pay less for what it covers. AWS puts the fee for the month on its first day [[1]](#r1). The hours themselves then cost nothing extra. The amortized cost spreads the fee over the hours that used it. Added up by day:

```text
$ python3 hour.py types
 day   unblended   amortized
   1      102.85        3.32
   2        0.00        3.32
  31        0.00        3.32
 sum      102.85      102.85
```

By hand: 0.192 x 0.72 = $0.13824 an hour, times 744 hours in December = $102.85, divided by 31 days = $3.32.

| Name of the cost | What it answers | Who needs it |
|---|---|---|
| **Billed** (AWS: unblended) | what's on the invoice, on the day it was booked | accounting |
| **Amortized** (also: effective) | what this hour really cost, with its share of the promise | teams, trends, unit prices |
| **List** | what it would cost without any promise | comparing designs, planning new things |

Show teams the amortized cost. With the billed one, each team has a terrible first of the month and a free rest. For a promise that's paid month by month, both sums are equal over the whole month. If a year is paid ahead, the invoice has it once and the amortized cost has a slice of it in each month. "Unblended" is AWS's word for the price that was really charged to one account. There's also a **blended** cost, which gives every account the company's average price for the same thing [[1]](#r1). With it, Paul's discount makes everybody's number a little lower and his own higher, so don't show it to teams.

Sources: [[1]](#r1)

<a id="ta-08"></a>
## `TA-08` Showback vs Chargeback
<!-- Team Accountability | Numbers that change something | What changes when a team sees its cost, and what when it pays -->
Max on Sunday sees "128, and it's the pool". Nobody takes money from him yet. That's **showback**. When the 510 leave his wallet, it's **chargeback**. This work is called **FinOps**, from finance and operations. Its trade group, the FinOps Foundation, sees the difference in exactly that: with chargeback, the expense goes to an official budget. It calls showback necessary everywhere, and chargeback a question of how a company keeps its books [[10]](#r10).

| | Showback | Chargeback |
|---|---|---|
| What happens | each team sees its number | the number is booked against its budget |
| A wrong number costs | an awkward meeting | a dispute, a correction in the books |
| How exact it must be | good enough to act on | to the cent, and explainable a year later |
| How often | daily | monthly, after the provider's month is final |
| Team without a budget of its own | works | makes no sense |

Why should seeing it change anything? Because it puts cost next to the person who decides. Look at one more night:

| Who pays one more night of the load test, $768 at list price | Checkout | The 13 others |
|---|---:|---:|
| nobody split anything: the company pays | 0 | 0 |
| in the pot, by heads | $54.86 | $713.14 |
| own cost of Checkout | $768.00 | 0 |

In the first two rows Max decides about $768 and feels nothing, or a fourteenth. Only the last row gives him a reason to ask whether the test has to run every night. How much teams really change is hard to prove, because nobody runs the same company twice. The [cases of Netflix](#rc-19) and [Airbnb](#rc-20) show what two companies saw.

**Start with showback.** Run it for a few months, until the disputes are about engineering and no longer about the numbers. Then decide whether money has to move at all.

Sources: [[10]](#r10)

<a id="ta-09"></a>
## `TA-09` Team Cost Report
<!-- Team Accountability |  | The six lines that a team can act on -->
"You cost 510" helps nobody. "The pool is 240 of it" does. Here is the page of Checkout, with the numbers of the house, as the program in [Build your own](#by-22) prints it. The room is now called `servers`, and the pool `load-test servers`:

```text
$ python3 step4.py checkout
CHECKOUT, this month: $510.00, last month $290.00, +220.00
  per order: 12.00 cents (4,250 of them)
  load-test servers          240.00  found by tag
  servers                    200.00  found by account
  storage                     30.00  found by tag
  discount on servers        -40.00
  your share of the pot       80.00  4 of 13 weeks
```

Each line answers a question that a team lead would ask next:

- **The number and its change.** 220 more than last month. A total without a comparison says nothing.
- **The price of one piece**, here an order. If the team costs twice as much and sells three times as much, all is well. [Unit Economics](../unit-economics/README.md) goes on from here.
- **The largest causes, by name.** The load test alone is 240, more than the whole increase.
- **How the owner was found.** "By tag" tells Max where to look if a line isn't his.
- **The discount on a line of its own.** The servers cost 200 at list price, and booking the month took off 40. That's the 160 of the room.
- **The pot on a line of its own**, with its rule. He can't lower it, and he should see that.

**Daily, and with somebody who looks.** An invoice shows one night of the load test up to a month later. A daily page shows it the next morning. Put a limit next to it that calls somebody when a day is far above the days before: [Budgets & Anomaly Alerts](../budgets-anomaly-alerts/README.md). The [case of Troy Hunt](#rc-18) shows a month without one.

<a id="ta-10"></a>
## `TA-10` Allocation Coverage
<!-- Team Accountability |  | How the owned share of a bill grows, and when to stop -->
On the first day of the holiday, labels are easy. In the third week, with a full fridge, somebody has to ask "whose cheese is this?" thirty times. A company usually starts in the third week.

The share of the bill that has an owner is called **coverage**. Say Marola has only its accounts at first, which find 50.0 %. A new rule says that nothing new is created without a tag. Old machines and disks stay as they are, until they're replaced. If a tenth of them is replaced each month:

![Two rising curves over twelve months, both starting at 50 percent. With the rule for new things only, coverage reaches 76.9 percent in month 9. If people also name owners for the most expensive half of what's left in month 3, it jumps to 77.9 percent there. A line at 93.9 percent marks the ceiling](./figures/coverage.svg)
*Figure 9: One month of asking around is worth half a year of waiting. Computed by coverage.py from set values.*

By hand: 6.1 % is the support contract, which is there for all teams, so 100 - 50.0 - 6.1 = 43.9 % can be won. After nine months 0.9⁹ = 38.7 % of that is still old, so coverage is 93.9 - 43.9 x 0.387 = 76.9 %. That's about where the reference bill stands.

**Where to start**: sort the rows without an owner by cost, and ask about the most expensive ones first. Often a few resources carry most of the money.

**When to stop**: 1 % of Marola's bill is $10,000 a month. Knowing its owner saves nothing yet. If the owner then finds a tenth of it to be waste, that's $1,000 a month, or 10 hours of an engineer. If the last percent costs more than that to keep labeled each month, leave it in the pot.

Next question: what exactly stands in one of the 38 million rows, and what happens to it between ten in the evening and Max's coffee?

# Level 3: Under the hood
One hour of one machine on its way to Max, the real row behind it, and the places where a correct sum still tells a wrong story.

<a id="hr-11"></a>
## `HR-11` Path of One Machine Hour
<!-- One Hour | In slow motion | What happens to one hour between ten in the evening and Max's coffee -->
In the house, Max turned the heater on in the evening and saw it on Sunday's list. Here is the same evening at Marola. It's December 8, the load test starts at 22:00, and we follow the first hour of one of its 400 machines.

![Slow motion in nine steps along a chain of eight boxes: machine, export, account, tag, commitment, key, test, page. A machine runs from 22:00 on December 8. At 23:00 a usage record leaves it. At 03:10 the export has a row for the hour at list price 0.192. The account table finds no owner, the tag names checkout, a commitment lowers the price to 0.13824, the share of the pot makes it 0.18069. At 03:18 the page is published, at 08:40 Max opens it](./figures/hour.svg)
*Figure 10: The sums take three minutes. The hour waits four hours for the export and five more for a person.*

| Time | Where | What happens | Amount, $ |
|---|---|---|---:|
| Dec 8, 22:00 | machine | the load test runs, and nobody watches it | |
| 23:00 | provider | the hour is full, a usage record goes to the metering | |
| Dec 9, 03:10 | export | a new version of the table has a row for this hour | 0.19200 |
| 03:15:20 | account | 111122223333 is used by many teams, so it names no owner | 0.19200 |
| 03:15:40 | tag | `team = checkout`, and that's on the list of teams | 0.19200 |
| 03:16:00 | commitment | the hour was covered by one, so the real price counts | 0.13824 |
| 03:16:20 | key | the share of the pot is added, 30.70 cents per dollar | 0.18069 |
| 03:18:00 | test | all teams together equal the export, the page is published | |
| 08:40:00 | Max | sees the load test as the largest cause of the night | |

The durations are **set**. `pipeline.py` computes the times and the amounts:

```text
$ python3 pipeline.py
Dec 08 22:00:00  a load-test machine starts its hour in account 111122223333
Dec 08 23:00:00  the hour is full, a usage record goes to the provider's metering
Dec 09 03:10:00  the new export is there, with a row for this hour: list price 0.192
Dec 09 03:15:00  our job starts and loads the whole month again
Dec 09 03:15:20  account table: None, many teams use this account
Dec 09 03:15:40  tag team = checkout: on the list of teams
Dec 09 03:16:00  a commitment covered this hour: take 0.13824, not 0.192
Dec 09 03:16:20  share of the pot: 0.13824 x 0.3070 = 0.04245
Dec 09 03:18:00  full cost 0.18069. All teams + rest = the export's total: publish
Dec 09 08:40:00  Max opens Checkout's page
seen after 10.7 hours. One night of 400 machines x 10 h:
  list $768.00, with the commitment $552.96, with its share of the pot $722.74
```

By hand: the pot is 234,914 / 765,086 = 0.3070 of what all teams cost by themselves. So 0.13824 x 0.3070 = 0.04245, and together 0.18069. The rate comes from Marola's month at list price. On a real bill it's computed anew every night from amortized costs, in the same way.

- **The slowest part is outside your reach.** AWS promises a refresh at least once a day, and different services report at different speeds [[2]](#r2). Tuning the job from three minutes to one changes nothing for Max.
- **One night late costs one night.** A night costs $768 at list price, and $552.96 if the commitment covers all of it. A page that's a day old limits the damage to about two nights. An invoice in January would show all 24.
- **Order matters.** The owner is found before the pot is split, because the split by own cost needs the own cost of all teams. So the job runs twice over the rows: once to collect, once to spread.

Sources: [[2]](#r2)

<a id="hr-12"></a>
## `HR-12` Billing Row Format
<!-- One Hour |  | A real public row, field by field, and a zero that only rounding made -->
The bill of the house had twelve lines with three things on each: what, how much, how many. A cloud's row has the same three and dozens of others around them. Here is one from the sample data that the makers of the FOCUS standard publish. It has the form of an AWS export, in version 1.0 of the standard, and its names and IDs have visibly been changed [[12]](#r12). Empty fields and a running number are left out:

```json
{
 "AvailabilityZone": "us-west-2b",
 "BilledCost": "0.00000000000",
 "BillingAccountId": "1234567890123",
 "BillingAccountName": "SunBird",
 "BillingCurrency": "USD",
 "BillingPeriodEnd": "2024-10-01 00:00:00",
 "BillingPeriodStart": "2024-09-01 00:00:00",
 "ChargeCategory": "Usage",
 "ChargeDescription": "$0.0464 per On Demand Linux t2.medium Instance Hour",
 "ChargeFrequency": "Usage-Based",
 "ChargePeriodEnd": "2024-09-04 05:00:00",
 "ChargePeriodStart": "2024-09-04 04:00:00",
 "CommitmentDiscountCategory": "Spend",
 "CommitmentDiscountId": "arn:aws:savingsplans::961082193871:savingsplan/493f5705-db1c-4867-8e5c-ee9a66fa6d3f",
 "CommitmentDiscountStatus": "Used",
 "CommitmentDiscountType": "Savings Plan",
 "ConsumedQuantity": "1.000000000000000",
 "ConsumedUnit": "Hours",
 "ContractedCost": "0.00000000000",
 "ContractedUnitPrice": "0.00000000000",
 "EffectiveCost": "0.00000000000",
 "InvoiceIssuerName": "Amazon Web Services, Inc.",
 "ListCost": "0.04640000000",
 "ListUnitPrice": "0.0464",
 "PricingCategory": "Committed",
 "PricingQuantity": "1.00000000000",
 "PricingUnit": "Hours",
 "ProviderName": "AWS",
 "PublisherName": "Amazon Web Services, Inc.",
 "RegionId": "us-west-2",
 "RegionName": "US West (Oregon)",
 "ResourceId": "i-0lbaaa6a98751b841",
 "ResourceType": "instance",
 "ServiceCategory": "Compute",
 "ServiceName": "Amazon Elastic Compute Cloud",
 "SkuId": "2ES9C4RF3WGQZAQN",
 "SkuPriceId": "2ES9C4RF3WGQZAQN.JRTCKXETXF.6YS6EN2CT7",
 "SubAccountId": "69918885631",
 "SubAccountName": "Odyssey Horizon",
 "Tags": {
  "application": "DirectCenterCentral",
  "environment": "dev",
  "business_unit": "KarachiArchitecture"
 }
}
```

| Field | Question of the house | In this row |
|---|---|---|
| `SubAccountId` | whose room? | the account that used the machine. `BillingAccountId` is the one that pays |
| `Tags` | whose name? | three tags: application, environment, business unit |
| `ResourceId` | which thing exactly? | one machine. Support, taxes and credits have none |
| `ChargePeriodStart`, `End` | when? | one hour, start included, end not |
| `PricingQuantity`, `ListUnitPrice` | how much, at what price? | 1 hour x $0.0464 |
| `BilledCost` | what's on the invoice for it? | 0, because a savings plan covered the hour. That's AWS's name for one kind of commitment |
| `CommitmentDiscountId`, `Status` | who booked the month? | the savings plan. The number in the middle of its name is the account that bought it |
| `EffectiveCost` | what did it really cost? | 0, and that can't be right |

**Look at the last line.** The standard says that the effective cost contains the hour's share of what was paid for the commitment [[11]](#r11). A covered hour is cheap, but never free. So does AWS get it wrong? Look at the rows without any commitment. There, a machine hour for $1.14 has an effective cost of 1, one for $1.624 has 2, and whatever costs less than 50 cents has 0. In all 938 such AWS rows of the sample, the column is the billed cost rounded to whole dollars (**calc**, counted in the file). The savings plan has nothing to do with the 0. The cents were lost on the way into the sample.

At first glance nothing looks broken. But a team page built on this column would show Max a load test for nothing. **So compare a column with a second one before you trust it.** Here the AWS rows add up to $18.01 billed and $13.00 effective. In your own export, also check that the covered rows have an effective cost above zero.

The sample has a second lesson. Of its 942 AWS rows, 289 carry no tag at all, which is 31 %. That's a share of the rows and not of the money.

In AWS's own format, the Cost and Usage Report 2.0, the hour of our load test is three rows. The names are AWS's [[1]](#r1)[[6]](#r6), the amounts are Marola's:

| `line_item_line_item_type` | Start | `line_item_unblended_cost` | `savings_plan_savings_plan_effective_cost` |
|---|---|---:|---:|
| `SavingsPlanCoveredUsage` | Dec 8, 22:00 | 0.19200 | 0.13824 |
| `SavingsPlanNegation` | Dec 8, 22:00 | -0.19200 | |
| `SavingsPlanRecurringFee` | Dec 1, 00:00 | 102.85 for the whole month | |

The first two cancel each other, and the money is in the third. That gives a rule for the amortized cost of savings plans:

1. Take the effective cost of the covered rows. It already contains a share of the monthly fee and of anything paid ahead.
2. Leave out the negation, the monthly fee and the `SavingsPlanUpfrontFee`. Whoever adds them too counts the commitment twice.
3. Add the part of the promise that nobody used, as a cost of its own. It's in no covered row. AWS gives the total and the used commitment on the fee's row [[6]](#r6).
4. Take the unblended cost of everything else.

Reserved instances, the older kind of commitment, have other row types (`DiscountedUsage`, `RIFee`) and columns of their own, so they need their own rule.

At the end of 2026 AWS added the result as a ready column. `cost_analytics_effective_cost` covers both kinds of commitment and shows the unused part on the row of the monthly fee, but it has to be switched on for the export [[21]](#r21)[[30]](#r30). The rule is still worth knowing: with it, you can check the column.

Sources: [[1]](#r1)[[6]](#r6)[[11]](#r11)[[12]](#r12)[[21]](#r21)[[30]](#r30)

<a id="hr-13"></a>
## `HR-13` Late Rows & Month Close
<!-- One Hour |  | Why yesterday's number changes today, and when a month may be booked -->
A week after the holiday, the owner of the house writes: the electrician came twice for nothing, here are 40 back. Whose 40 are they, if everybody has already paid?

Every cloud bill does this. The export of a month is an estimate that gets better, then final, and may still change.

```mermaid
stateDiagram-v2
  [*] --> Estimated: first row of the month
  Estimated --> Estimated: refreshed at least daily,<br/>late rows arrive
  Estimated --> Final: invoice issued
  Final --> Corrected: refund or credit
  Corrected --> Corrected: another one
```
*Figure 11: "Final" means that the usage is complete. It doesn't mean that the table never changes again.*

AWS finalizes the usage charges after it has issued the invoice, and says that it may still update the report for refunds, credits or support fees [[1]](#r1)[[2]](#r2). The support fee depends on the finished month, so it only appears on the sixth or seventh of the next one [[2]](#r2). Until then the pot is too small, unless the job puts in an estimate. Four rules follow for the nightly job:

- **Replace the month, never append.** Each refresh of the report contains the whole month so far. A job that adds the new file to the old one shows double the cost, and it looks like growth.
- **Keep what you've shown.** Store each night's result with its date. Then "yesterday it said 505" has an answer.
- **Show the last two days in gray.** They're incomplete. Otherwise every chart ends in a drop, and somebody celebrates a saving.
- **After the month is booked, corrections go into the next one.** The team page may change backwards. The books may not. Exercise 3 does this with the 40.

**The test before publishing** has five parts, and each one catches what the others can't:

| Test | Catches | Doesn't catch |
|---|---|---|
| teams + rest = loaded rows, to the cent | rows lost or doubled inside the job, bad rounding | a cost at the wrong team, a file loaded twice |
| loaded rows = the provider's own total for the month so far, daily | a file loaded twice or not at all | a wrong price at the provider |
| billed total = invoice, once a month | wrong treatment of fees and credits | anything before the month ends |
| every tag value is on the list of teams | `chekout` | a valid name on the wrong machine |
| no price per unit far from last week's | a wrong unit, a wrong price | slow growth |

The [case of AWS's own estimates](#rc-21) is about the last line.

Sources: [[1]](#r1)[[2]](#r2)

<a id="hr-14"></a>
## `HR-14` FOCUS Specification
<!-- One Hour |  | One set of column names for the bills of several providers -->
If the four from the house rent a second one in another country, the bill comes in another language. `line_item_unblended_cost` at AWS is `costInBillingCurrency` in one of Azure's formats [[31]](#r31) and `cost` at Google [[32]](#r32). **FOCUS** is an open standard with one name for each: `BilledCost`.

| Version | When | What it added for this page |
|---|---|---|
| 1.0 | June 2024 | `BilledCost`, `EffectiveCost`, `SubAccountId`, `Tags` |
| 1.3 | December 2025 | columns for split costs: which method, which part went to whom |
| 1.4 | June 2026 | tables for billing periods and invoices, next to the one for costs |
| 1.5 | December 2026 | 27 more columns |

The split columns matter for pods and other shared things: a row can now say `AllocatedResourceId` (who got this part) and `AllocatedMethodId` (by which rule). A row with a method but without a receiver is the rest that nobody got [[11]](#r11).

**The providers are behind the standard.** In December 2026, AWS exports FOCUS 1.2 and 1.0 with some columns of its own [[22]](#r22), Azure 1.0 and a preview of 1.2 [[23]](#r23), and Google has a table that it marks as a preview [[24]](#r24). So the split columns of 1.3 aren't in their exports yet. With a single provider, its own format says more. With two or more, FOCUS saves you the dictionary.

Sources: [[11]](#r11)[[22]](#r22)[[23]](#r23)[[24]](#r24)[[31]](#r31)[[32]](#r32)

<a id="sp-15"></a>
## `SP-15` Kubernetes Cost Allocation
<!-- Splitting What's Shared | Pods, promises and arguments | Three fair ways to divide one machine, and what each one rewards -->
In a block of flats, each flat has a meter. The power company doesn't have to guess.

![Two rows of old electricity meters in an open gray cabinet, five above and four below, with bundles of cables between them. Each has its own dial and number](./figures/meters.jpg)
*Figure 12: Electricity meters in a back yard in Havana, one for each customer. Under Kubernetes the cloud provider sees only the cable that goes into the house. Photo: Marc-Lautenbacher, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:Electricity_meters_in_Havana,_Cuba.jpg). Scaled down.*

**Kubernetes** is a program that packs the services of many teams onto the same machines. Each running piece is a **pod**. A pod says how much it wants to have reserved, its **request**, and then uses less or more than that. The provider's bill knows only the machine: $0.192 an hour, and no team.

Take one machine with 4 vCPU. A pod of Checkout asked for 2 and uses 0.5. A pod of Search asked for 0.5 and uses 1.5.

![Three bars of the same height, 0.192 dollars. By request, Checkout has 0.096, Search 0.024 and 0.072 is idle. By use, Checkout has 0.024, Search 0.072 and 0.096 is idle. By the larger of both, Checkout has 0.096, Search 0.072 and 0.024 is idle](./figures/node.svg)
*Figure 13: One hour, one machine, three answers. Computed by hour.py cluster, for CPU only.*

```text
$ python3 hour.py cluster
divide by       checkout    search      idle  checkout with idle
request           0.0960    0.0240    0.0720              0.1536
use               0.0240    0.0720    0.0960              0.0480
the larger        0.0960    0.0720    0.0240              0.1097
```

By hand, for the larger of both: one vCPU costs 0.192 / 4 = $0.048 an hour. Checkout gets max(2, 0.5) x 0.048 = 0.096, Search max(0.5, 1.5) x 0.048 = 0.072, and 0.024 is left idle. If the idle part is spread in proportion, Checkout pays 0.096 / 0.168 of the machine = $0.1097.

- **By request** rewards teams that ask for too little and live off their neighbors, like Search here.
- **By use** makes reserving free. Checkout blocks two lanes and pays for half a one.
- **By the larger of both** makes both cost something: a reservation, because nobody else can have it, and use beyond it. OpenCost, the open standard for this, defines it so [[13]](#r13).

**Who pays for idle?** If it's spread over the teams, their prices go up when the platform team orders too many machines, and they can't do anything about it. If the platform team keeps it as its own line, the team that chooses the machines also sees what they waste. OpenCost keeps idle cost separate and names three ways to share it: evenly, in proportion, or by a measured use [[13]](#r13). For a platform that has to improve, show it to the platform team.

**What AWS does.** Its "split cost allocation data" adds rows per pod to the export. It weighs one vCPU like 9 GB of memory [[9]](#r9), and spreads the unused part over the pods in proportion, so idle doesn't show up as nobody's. It takes the larger of both if you connect a service that measures use. You can also choose requests alone, and then pods without a request get no cost [[25]](#r25). The row of the machine stays in the table too, so don't add both.

And it's large: two new rows for each pod and hour [[8]](#r8). Marola's 22,000 pods make 22,000 x 2 x 744 = 32.7 million rows in December, next to the 38 million that it had.

Since the end of 2026 AWS can also split some things that were always in the pot: storage by folder names, and traffic through shared network gateways, both with a setting that has to be turned on first [[21]](#r21).

Sources: [[8]](#r8)[[9]](#r9)[[13]](#r13)[[21]](#r21)[[25]](#r25)

<a id="sp-16"></a>
## `SP-16` Commitment Discount Sharing
<!-- Splitting What's Shared |  | Who gets the cheap price, those who planned or those who were lucky -->
The house was cheaper because three of the four stayed the whole month. Should Olga get the price of 40, or pay the 50 that a single week costs? The four gave it to her. With companies it's an argument about real money.

Paul's team, Payments, has promised to rent 10 machines for a year. In this hour it uses 6. Max's team promised nothing and uses 8.

![Two groups of machines. Payments bought 10 and runs 6, all at the cheap price. Four cheap hours are left and go to Checkout, whose machines 7 to 10 get the cheap price. Its machines 11 to 14 pay the list price](./figures/discount.svg)
*Figure 14: Paul planned, and Max is lucky. The provider hands the rest to whoever is running.*

```text
$ python3 hour.py commitment
rule                                payments  checkout      sum
sharing off, 4 stay unused            1.3824    1.5360   2.9184
as the provider applies it            0.8294    1.3210   2.1504
one price for all                     0.9216    1.2288   2.1504
```

By hand: 10 x 0.13824 + 4 x 0.192 = $2.1504 for all 14 machines, or 0.1536 for each.

- **Sharing off**: Payments pays for four machines that nobody uses. The company loses 2.9184 - 2.1504 = $0.77 in this hour.
- **As the provider applies it**: the commitment covers its owner first, then other accounts. AWS lets a company choose who comes next: everybody, first a group and then everybody, or a group alone [[7]](#r7). It's the cheapest for the company, but Max's price jumps from hour to hour, depending on how busy Paul is.
- **One price for all**: a central team buys all commitments, and each team pays the average. The luck between two teams is gone. But the average still moves with everybody: if Payments runs all its 10 machines, the average is (10 x 0.13824 + 8 x 0.192) / 18 = $0.1621, and Max pays more for the same 8. For a number that changes only with the team's own use, the central team sets a price for the year and shows the difference as a line of its own.

**A trap for savings.** Suppose the hour of Max's load test was covered, and he stops the test. If nobody else needs a machine at night, the promise still has to be paid, and the company saves nothing. Checkout's page falls, and the unused commitment rises by the same amount. In the long run, after the next commitment is bought smaller, a night saves at most 400 x 10 x 0.13824 = $552.96, and less if daytime machines need the same promise. The $768 of the list price is saved only if no commitment covered the test. [Savings Plans & Reserved Capacity](../savings-plans-reserved-capacity/README.md) is about how much to promise.

Sources: [[7]](#r7)

<a id="sp-17"></a>
## `SP-17` Allocation Disputes
<!-- Splitting What's Shared |  | When a team says the number is wrong, and is right -->
"You turned off the heater, so why do I pay more?" In the house this can't happen, because weeks don't change when Max saves. With a key by own cost it does.

Say Max stops the load test, and nothing else changes:

```text
$ python3 allocate.py
...
checkout stops its load test, 400 machines x 240 h x 0.192 = 18,432.00. Its bill falls by:
  even              18,432.00   the other 13 teams pay 0.00 more
  proportional      23,187.28   the other 13 teams pay 4,755.28 more
  fixed             18,432.00   the other 13 teams pay 0.00 more
test with one lost cent: STOP: -1 cents off
```

By hand: before, Checkout has 18 % of all own cost, so it carries 18 % of the pot, $42,284.52. Afterwards it has 119,283.48 / 746,654.00 = 15.98 %, and carries $37,529.24. The pot is as large as before, so the other 13 teams pay the difference of $4,755.28. Their engineers did nothing, and their number went up. **Show own cost and pot as two lines, and this question answers itself.** Or fix the key for a year.

Many disputes are one of these:

| What the team says | What's usually behind it | What to do |
|---|---|---|
| "That machine isn't ours." | copied from a template with an old tag | fix the tag, and move the cost from today on |
| "We did nothing and pay more." | the key, or a discount that went elsewhere | show the pot and the price as separate lines |
| "Yesterday it was less." | late rows | show the date of the data, gray out the last two days |
| "Our own sum is different." | billed against amortized, or another time zone: AWS's hours are UTC | name the kind of cost on the page |
| "We can't influence this." | a cost that somebody else decides | move it to those who do, or to the platform team |

Treat a dispute like a bug: it has a number, somebody who works on it, and an answer within days. A team that was right once and heard nothing won't open the page again. Keep the rule and its date on the page too, because a rule that nobody can look up seems like an opinion.

<a id="rc-18"></a>
## `RC-18` Troy Hunt, 2021: 31 Days Unseen
<!-- Real Cases | What happened to others | How a file that grew past a limit cost AU$11,000 -->
**What he saw.** Troy Hunt runs Have I Been Pwned, a site that tells people if their data was in a known leak. In January 2022 he opened a bill from Microsoft's cloud that was far too high. It had cost him more than AU$11,000 over the normal amount, about AU$350 a day for a month [[16]](#r16).

| Day | What happened |
|---|---|
| December 20, 2021 | traffic out of one storage account jumps |
| January 10, 2022 | the invoice for December arrives |
| January 20 | he looks at it, because illness at home came in between |
| by January 24 | he has found one storage account with 98 % of the traffic cost, understood the cause and taken the download links off |

**What happened inside.** The site also offers a large file for download, with the hashes of leaked passwords, a kind of fingerprint. Another company, Cloudflare, keeps copies of it near the readers, so Microsoft's storage sends it only rarely. But on his plan Cloudflare kept only files up to **15 GB**. The new version of the file was larger, about 18 GB. From then on every download came from the storage, at AU$0.1205 per GB. That's 18 x 0.1205 = AU$2.17 for each download, and about 160 of them a day make AU$350 (**calc**).

**What was changed.** He took the direct links off and left only a way of downloading that doesn't touch his storage. He set an alert on the outgoing traffic, which went off at once, and a budget that sends a mail when half of it is spent. Cloudflare later raised the limit.

Everything here had an owner. There was only one person. **What was missing was the list on Sunday**: the pool was hot for a month, and the first one to look at the meter was the bill. The rule is in [Team Cost Report](#ta-09): daily, with a limit that calls somebody.

Sources: [[16]](#r16)

<a id="rc-19"></a>
## `RC-19` Netflix, 2020: Cost Next to the Table
<!-- Real Cases |  | What owners of data did when they saw its cost -->
**The problem.** Netflix keeps its data in many shared systems, with thousands of tables, jobs and topics, owned by teams all over the company. The cloud bill knows the systems, not the tables. Engineers create data freely, and nobody told them what it costs.

**What they built.** A program works out the cost of each table and job [[17]](#r17). That's the meter at the pool, built by hand. A dashboard shows the result by team.

| | What's measured | How it becomes money |
|---|---|---|
| storage | a list of all files with their sizes, and the table that each file belongs to | bytes of the table x the storage price on the bill |
| computing | the resource that runs out first in this system, for example CPU, for each job | the system's cost, divided by each job's use of it |

**What it changed.** The system also looks at how old the data is that people really read, and recommends when old data can be deleted. The owner decides. Dashboard and recommendations together contributed to a decrease of **more than 10 %** in the storage of the data warehouse. Netflix learned to be careful with people's attention: a mail goes out once a month, and only to teams where there's something substantial to save.

In 2024 Netflix described the next version [[18]](#r18). Each thing now gets exactly one owner, or its cost is distributed if several teams use it, and the rules are open, so that a team can see why something stands under its name. How much money either version saved isn't in the reports.

In the house: they wrote the price on each jar, and people threw away what they didn't eat. Nobody had to pay for that to happen.

Sources: [[17]](#r17)[[18]](#r18)

<a id="rc-20"></a>
## `RC-20` Airbnb, 2020: Cost of the Caller
<!-- Real Cases |  | Why the second version of the numbers asked who calls, and not who runs -->
**The problem.** Airbnb's cloud bill grew, and its data couldn't say who caused what [[19]](#r19).

**What they built.** Most resources are created from templates that attach them to a project, and other tools connect projects to teams. On top of the raw AWS report they built one clean table of their own. The first version was, in their words, "quick and dirty": it showed what each system cost directly, and was good enough to find waste for the first 9 to 12 months. The second version asked who **uses** each system. That changed the advice. The best way for a team to save may not be to tune its own service, but to talk to the team that calls it too often. A small group looks at the whole bill every week.

**What it changed.** The dashboard became the most viewed one in the company. In the first nine months of 2020, hosting cost $63.5 million less than a year before.

**Read that number with care.** It's in the prospectus for the stock market too, as one part of a cost of revenue that fell by $236.4 million, or 26 % [[20]](#r20). 

| Change against the first nine months of 2019 | $ million |
|---|---:|
| payment processing | -185.6 |
| **data hosting** | **-63.5** |
| writing off software and bought technology | +12.7 |
| cost of revenue | -236.4 |

Fewer trips explain the payments. For hosting, the prospectus names two causes: better management of contracts, and better use of the rented services. The second is what a cost page can influence. How much of the 63.5 million came from it isn't in either text.

In the house: suppose Rosa had asked Max every evening to heat the pool. A list with only Max's name on it would lead to the wrong talk.

Sources: [[19]](#r19)[[20]](#r20)

<a id="rc-21"></a>
## `RC-21` AWS, July 2026: Estimates in the Trillions
<!-- Real Cases |  | How a failed table of units blew up the estimates, and an alarm that called nobody -->
**What people saw.** On July 17, 2026, customers all over the world opened their cost pages and saw millions, billions or trillions of dollars. One account that normally costs under $5 a month showed $1.7 billion [[15]](#r15). At other companies the error was a sharp rise that could still be true [[14]](#r14).

![Three columns: bill computation, customers, AWS engineers. At 0 hours wrong estimates reach customers. At 0.13 hours an alarm goes off, but nobody is called. At 4.7 hours customers reach the engineers. At 12.8 hours the engineers stop the estimates, at 16.4 hours the cause is found](./figures/aws.svg)
*Figure 15: The alarm worked after eight minutes, and nobody heard it. Hours since July 16, 19:38 Pacific time. The steps are evenly spaced, not to scale. Times from AWS's status page, as quoted by The Stack and InfoQ.*

| Pacific time | Hours | What happened |
|---|---:|---|
| July 16, 19:38 | 0 | the first wrong estimates are shown, also in the Cost and Usage Report |
| 19:46 | 0.1 | alarms notice the costs, but don't stop the computation and don't call the engineers |
| July 17, 00:19 | 4.7 | customers call, and AWS starts to look |
| 08:24 | 12.8 | undoing the change didn't help, so the estimates are frozen. Budget alerts are turned off too |
| 12:00 | 16.4 | the cause is known |
| July 18, 06:00 | 34.4 | the wrong display ends |

**What happened inside.** The bill multiplies usage by a price, and the two must have the same unit. A table converts them, for instance bytes into gigabytes. A change of configuration made the updates of that table fail, and the costs came out far too high [[14]](#r14). AWS hasn't said which units were affected. It has written no summary of this incident either: its list of such reports ends in October 2025 [[33]](#r33). What's known comes from its status page, as the two news sites quoted it. To get a feeling for the size: if a price per GB meets a number in bytes, the result is 1,000,000,000 times too high, and $5 become 5 billion.

**What was changed.** AWS says it has corrected its alarms, so that they stop the computation at once and call the engineers, and announced a thorough review. The invoices themselves were never affected [[15]](#r15).

One customer saw $369 million for a personal project, took it for real for ten minutes, and removed all workloads [[15]](#r15). So think before you let a program turn things off because of a cost. And test the export before you show it: a price per unit that's far from last week's stops the job. In the house: the bill says 1,200 billion, and Paul divides it by four.

Sources: [[14]](#r14)[[15]](#r15)[[33]](#r33)

# Build your own
The bill of the house as the bill of four teams, in about 100 lines of Python. It splits to the cent, and then we break it with one letter.

<a id="by-22"></a>
## `BY-22` Bill Splitter in Four Steps
<!-- Build Your Own | Python, no packages | How to turn twelve lines of a bill into four numbers that add up -->
You need Python 3.9 or later. Save the programs as `step1.py` to `step4.py` in one folder, open a terminal there, and type the line after the `$`.

**Step 1: whose line is it?** The twelve lines have the numbers of the house. Rooms are `servers` at 50 for a unit, the pool is `load-test servers`. Two lines have no owner by nature: the discount and the network. One has lost its label.

```python
# Whose line is it? First the account, then the tag. What has no owner goes into the pot.
import csv, io

BILL = """account,tag,what,units,dollars
search,,servers,4,200.00
payments,,servers,4,200.00
checkout,,servers,4,200.00
mail,,servers,1,50.00
common,,discount for servers,,-130.00
common,checkout,load-test servers,24,240.00
common,search,storage,,80.00
common,payments,storage,,60.00
common,checkout,storage,,30.00
common,mail,storage,,10.00
common,,storage,,60.00
common,,network and support,,200.00
"""
TEAMS = ["search", "payments", "checkout", "mail"]
INVOICE = 120000                                    # what the provider wants, in cents

def read(text=BILL):
    rows = list(csv.DictReader(io.StringIO(text)))
    for r in rows: r["cents"] = round(float(r["dollars"]) * 100)
    return rows

def owner(row):
    if row["account"] in TEAMS: return row["account"]   # the room
    if row["tag"] in TEAMS: return row["tag"]           # the name on the food
    return None                                         # nobody

def collect(rows):
    own, pot = dict.fromkeys(TEAMS, 0), []
    for r in rows:
        if owner(r): own[owner(r)] += r["cents"]
        else: pot.append(r)
    return own, pot

def check(cents):
    if cents != INVOICE: raise SystemExit(f"STOP: {cents - INVOICE:+d} cent against the invoice")

if __name__ == "__main__":
    own, pot = collect(read())
    for t in TEAMS: print(f"{t:9}{own[t] / 100:9.2f}")
    for r in pot: print(f"  pot: {r['what']:21}{r['cents'] / 100:9.2f}")
    check(sum(own.values()) + sum(r["cents"] for r in pot))
    print("owners and pot together: 1200.00, as on the invoice")
```

```text
$ python3 step1.py
search      280.00
payments    260.00
checkout    470.00
mail         60.00
  pot: discount for servers   -130.00
  pot: storage                  60.00
  pot: network and support     200.00
owners and pot together: 1200.00, as on the invoice
```

`owner` is the whole idea: account, tag, nobody. The amounts are kept in whole cents, because a computer's decimal fractions can't hold 0.10 exactly. [Money & Precision](../../../apis-backend/correctness-patterns/money-precision/README.md) explains that. The pot holds 60 + 200 - 130 = 130 for now. The discount is still in it.

**Step 2: split the pot.** The function `split` first rounds everybody down. Then it gives the cents that are left to those who lost the most by rounding.

```python
# The pot is split by a key, and no cent gets lost.
from step1 import *

HEADS = {"search": 1, "payments": 1, "checkout": 1, "mail": 1}
WEEKS = {"search": 4, "payments": 4, "checkout": 4, "mail": 1}

def split(cents, key):
    total = sum(key.values())
    part = {t: cents * k // total for t, k in key.items()}         # rounded down
    rest = cents - sum(part.values())                              # so a few cents are left
    for t in sorted(key, key=lambda t: -(cents * key[t] % total))[:rest]:
        part[t] += 1                                               # largest remainder first
    return part

def show(title, *columns):
    print(title)
    for t in TEAMS: print(f"{t:9}" + "".join(f"{c[t] / 100:10.2f}" for c in columns))
    print("sum      " + "".join(f"{sum(c.values()) / 100:10.2f}" for c in columns))

def bill(own, cents, key):
    part = split(cents, key)
    total = {t: own[t] + part[t] for t in TEAMS}
    check(sum(total.values()))
    return total

if __name__ == "__main__":
    own, pot = collect(read())
    cents = sum(r["cents"] for r in pot)
    show("               own  by heads  by weeks", own, bill(own, cents, HEADS), bill(own, cents, WEEKS))
```

```text
$ python3 step2.py
               own  by heads  by weeks
search       280.00    312.50    320.00
payments     260.00    292.50    300.00
checkout     470.00    502.50    510.00
mail          60.00     92.50     70.00
sum         1070.00   1200.00   1200.00
```

Both add up to 1,200. But look at Olga, `mail`. By heads she got a quarter of the discount, 32.50, for a single week. The discount went into the wrong pot.

**Step 3: give the discount to those who earned it.** It was for servers, so it's spread by server weeks: 130 / 13 = 10 for each. Now the pot holds only what's really shared.

```python
# The discount belongs to the servers that earned it, not into the pot.
from step2 import *

def discounted(rows):
    own, pot = collect(rows)
    discount = sum(r["cents"] for r in pot if "discount" in r["what"])
    weeks = {t: 0 for t in TEAMS}
    for r in rows:
        if r["what"] == "servers": weeks[owner(r)] += int(r["units"])
    part = split(discount, weeks)
    return {t: own[t] + part[t] for t in TEAMS}, sum(r["cents"] for r in pot) - discount

if __name__ == "__main__":
    own, cents = discounted(read())
    show("               own  by heads  by weeks   by cost", own,
         bill(own, cents, HEADS), bill(own, cents, WEEKS), bill(own, cents, own))
    print(f"pot: {cents / 100:.2f}")
```

```text
$ python3 step3.py
               own  by heads  by weeks   by cost
search       240.00    305.00    320.00    306.38
payments     220.00    285.00    300.00    280.85
checkout     430.00    495.00    510.00    548.94
mail          50.00    115.00     70.00     63.83
sum          940.00   1200.00   1200.00   1200.00
pot: 260.00
```

These are the two rows from [Room, Name & Rule](#id-02): 305, 285, 495, 115 and 320, 300, 510, 70. The last column splits by own cost, and Max pays the most there, because he has the largest own cost: 260 x 430 / 940 = 118.94 of the pot.

**Step 4: tell each team its story.** A number alone isn't a report. The numbers of pieces and of last month are set.

```python
# What a team gets to see: one number, one price per piece, the largest causes. Run: step4.py [team]
import sys
from step3 import *

PIECES = {"search": (64000, "search"), "payments": (5000, "payment"),
          "checkout": (4250, "order"), "mail": (35000, "mail")}
BEFORE = {"search": 312.00, "payments": 305.00, "checkout": 290.00, "mail": 70.00}      # last month

def report(team, rows):
    own, cents = discounted(rows)
    total = bill(own, cents, WEEKS)[team] / 100
    n, piece = PIECES[team]
    print(f"{team.upper()}, this month: ${total:.2f}, last month ${BEFORE[team]:.2f}, {total - BEFORE[team]:+.2f}")
    print(f"  per {piece}: {total * 100 / n:.2f} cents ({n:,} of them)")
    mine = sorted((r for r in rows if owner(r) == team), key=lambda r: -r["cents"])
    for r in mine[:3]: print(f"  {r['what']:24}{r['cents'] / 100:9.2f}  found by {'account' if r['account'] == team else 'tag'}")
    print(f"  {'discount on servers':24}{(own[team] - sum(r['cents'] for r in mine)) / 100:9.2f}")
    print(f"  {'your share of the pot':24}{total - own[team] / 100:9.2f}  {WEEKS[team]} of {sum(WEEKS.values())} weeks")

if __name__ == "__main__":
    for t in sys.argv[1:] or TEAMS: report(t, read())
```

```text
$ python3 step4.py checkout mail
CHECKOUT, this month: $510.00, last month $290.00, +220.00
  per order: 12.00 cents (4,250 of them)
  load-test servers          240.00  found by tag
  servers                    200.00  found by account
  storage                     30.00  found by tag
  discount on servers        -40.00
  your share of the pot       80.00  4 of 13 weeks
MAIL, this month: $70.00, last month $70.00, +0.00
  per mail: 0.20 cents (35,000 of them)
  servers                     50.00  found by account
  storage                     10.00  found by tag
  discount on servers        -10.00
  your share of the pot       20.00  1 of 13 weeks
```

Mail costs 0.20 cents per mail and nothing has changed. For Olga that's the whole report, and she's done in five seconds.

<a id="by-23"></a>
## `BY-23` Break It
<!-- Build Your Own |  | One wrong letter that no sum can find, and one cent that stops everything -->
**The typo.** Somebody writes `chekout` on the load-test servers. Save this as `break_it.py`:

```python
# One wrong letter in a tag, and a careless rounding. Run: break_it.py typo | round | guard
import sys
from step3 import *

typo = read(BILL.replace("common,checkout,load-test", "common,chekout,load-test"))
own, cents = discounted(typo)
if sys.argv[1] == "typo":
    good = bill(*discounted(read()), WEEKS)
    show("              good      typo", good, bill(own, cents, WEEKS))
if sys.argv[1] == "round":
    part = {t: round(cents * k / 13) for t, k in WEEKS.items()}
    print({t: p / 100 for t, p in part.items()})
    try: check(sum(own.values()) + sum(part.values()))
    except SystemExit as stop: print(stop)
if sys.argv[1] == "guard":
    for r in typo:
        if r["tag"] and r["tag"] not in TEAMS: print(f"unknown team \"{r['tag']}\" on {r['what']}: {r['cents'] / 100:.2f}")
    if cents > 0.25 * INVOICE: print(f"STOP: {cents / INVOICE:.0%} of the bill has no owner, the limit is 25 %")
```

```text
$ python3 break_it.py typo
              good      typo
search       320.00    393.85
payments     300.00    373.85
checkout     510.00    343.84
mail          70.00     88.46
sum         1200.00   1200.00
```

The sum is 1,200.00 in both columns, so the test is happy. But Max's bill has fallen from 510 to 343.84, and the three others pay for his load test. **A sum that's right says nothing about who pays.** This is the mistake that you will meet most often.

**The cent.** With the typo, the pot is 500, and 500 / 13 doesn't come out even. Round each part by itself:

```text
$ python3 break_it.py round
{'search': 153.85, 'payments': 153.85, 'checkout': 153.85, 'mail': 38.46}
STOP: +1 cent against the invoice
```

153.85 three times and 38.46 make 500.01. Here the test does its work. `split` avoids it, and Checkout gets 153.84.

**The guard.** Two more checks find the typo: a list of known teams, and a limit for the pot.

```text
$ python3 break_it.py guard
unknown team "chekout" on load-test servers: 240.00
STOP: 42% of the bill has no owner, the limit is 25 %
```

With the right tag, 260 of 1,200 = 22 % had no owner, so 25 % is a limit that lets the normal month pass.

<a id="by-24"></a>
## `BY-24` Exercises
<!-- Build Your Own |  | One more night in the pool, the split in SQL, and a credit that comes too late -->
Put each answer into the folder of the steps and run it there.

**1. Easy.** What does one more night of the load test, 10.00, cost Checkout: if it has its own line, if it's in the pot by heads, and by weeks?

<details><summary>Answer</summary>

```python
# What does one more night of the load test cost the team that decides about it?
from step2 import *
NIGHT = 1000
print("own meter, checkout pays:", NIGHT / 100)
for name, key in (("heads", HEADS), ("weeks", WEEKS)):
    print(f"in the pot by {name}, checkout pays: {split(NIGHT, key)['checkout'] / 100}")
```

```text
$ python3 ex1.py
own meter, checkout pays: 10.0
in the pot by heads, checkout pays: 2.5
in the pot by weeks, checkout pays: 3.07
```

Ten, or a quarter of it, or 4/13. The first is the only one in which the team that decides also pays. In the last one, the exact share is 3.0769, and the cent that's left over went to other teams.

</details>

**2. Medium.** Real exports are too large for a Python list. Write steps 1 and 2 as one query in SQL, the language of databases, with the pot by weeks. If you don't know SQL, go on to exercise 3.

<details><summary>Answer</summary>

```python
# Steps 1 and 2 as one SQL query, in SQLite.
import sqlite3
from step2 import *
db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE bill(account, tag, what, cents)")
db.execute("CREATE TABLE teams(team, weeks)")
db.executemany("INSERT INTO bill VALUES (?,?,?,?)", [(r["account"], r["tag"], r["what"], r["cents"]) for r in read()])
db.executemany("INSERT INTO teams VALUES (?,?)", WEEKS.items())
SQL = """
WITH owned AS (
  SELECT COALESCE(a.team, t.team) AS team, SUM(b.cents) AS cents
  FROM bill b
  LEFT JOIN teams a ON a.team = b.account
  LEFT JOIN teams t ON t.team = b.tag
  GROUP BY 1)
SELECT o.team, o.cents / 100.0,
       (SELECT cents FROM owned WHERE team IS NULL) * k.weeks / 100.0 / (SELECT SUM(weeks) FROM teams)
FROM owned o JOIN teams k USING (team) ORDER BY 2 DESC"""
rows = db.execute(SQL).fetchall()
for team, own, pot in rows: print(f"{team:9}{own:9.2f}{pot:8.2f}{own + pot:9.2f}")
assert round(sum(own + pot for _, own, pot in rows) * 100) == INVOICE
```

```text
$ python3 ex2.py
checkout    470.00   40.00   510.00
search      280.00   40.00   320.00
payments    260.00   40.00   300.00
mail         60.00   10.00    70.00
```

`COALESCE` takes the first value that isn't empty: the account's team, else the tag's team, else nothing. That's `owner` in one word. The three columns are own cost, share of the pot and sum. They're the numbers of step 2, before the discount has moved. A real job would still need the whole-cent rounding of `split`.

</details>

**3. Hard.** The month is booked. Then a credit of 40.00 arrives for the load test. What do you book, and for whom?

<details><summary>Answer</summary>

```python
# A credit of 40.00 for the load test arrives after the month was reported.
import step1
from step3 import *
old = bill(*discounted(read()), WEEKS)
step1.INVOICE -= 4000                                             # the provider's new total
new = bill(*discounted(read(BILL + "common,checkout,credit,,-40.00\n")), WEEKS)
for t in TEAMS:
    if new[t] != old[t]: print(f"{t}: {old[t] / 100:.2f} was reported, {new[t] / 100:.2f} is right, book {(new[t] - old[t]) / 100:+.2f} next month")
```

```text
$ python3 ex3.py
checkout: 510.00 was reported, 470.00 is right, book -40.00 next month
```

The old month stays as it was, and the difference goes into the next one. Since the credit has an owner, the pot doesn't change, and with a key by weeks only Checkout is touched. With a key by own cost, all four numbers would change, and all four teams would ask why.

</details>

The folder of this page has four more programs: `allocate.py` with the 14 teams, `hour.py` with the machine, the commitment and the first of the month, `coverage.py` with the curves, and `pipeline.py` with the night of December 8.

# Reference
Corrections, formulas, terms and sources, to look things up.

<a id="rf-25"></a>
## `RF-25` What People Get Wrong
<!-- Reference | Corrections, terms, sources | Eight sentences that sound right, and what's true instead -->
| People say | True is |
|---|---|
| "The teams add up to the invoice, so the split is right." | It proves that nothing got lost. A wrong tag moves cost to another team, and the sum stays the same |
| "We'll tag everything, then we're at 100 %." | Support, taxes and credits belong to no resource. And no tag says which team caused a contract for all. At Marola the ceiling is 93.9 % |
| "We tagged it now, so last month will be right." | On AWS a backfill turns a tag name on for the past. It doesn't put a tag on what had none |
| "Splitting evenly is neutral." | It's a rule like any other, and the smallest teams pay for it |
| "Showback saves money." | It shows where money goes. Somebody still has to change something |
| "This covered machine costs nothing, the bill says 0." | The fee is on another line. Take the effective cost, and check that it's above 0 |
| "We stopped it, so we save its cost." | Not if a commitment covered it and nobody else needs the hour |
| "The month is over, the number is final." | After the invoice, refunds and credits can still change it |

<a id="rf-26"></a>
## `RF-26` Formulas & Glossary
<!-- Reference |  | The sums of the page, and its terms with their place in the house -->
| To compute | Formula | Example |
|---|---|---|
| full cost of a team | own cost + pot x its key / sum of keys | 430 + 260 x 4 / 13 = 510 |
| rate of the pot, by own cost | pot / own cost of all | 234,914 / 765,086 = 0.3070 |
| amortized hour | list price x (1 - discount) | 0.192 x 0.72 = 0.13824 |
| coverage after n months | ceiling - (ceiling - start) x (1 - replaced)ⁿ | 93.9 - 43.9 x 0.9⁹ = 76.9 % |
| pod's cost | max(request, use) x price per vCPU hour | max(2, 0.5) x 0.048 = 0.096 |
| rows for pods | pods x 2 x hours | 22,000 x 2 x 744 = 32.7 M |
| one more unit from the pot, by heads | its price / teams | 768 / 14 = 54.86 |

| Term | Meaning | In the house |
|---|---|---|
| Amortized or effective cost | price with its share of what was paid ahead | a week for 40 and not 50 |
| Billed or unblended cost | what the invoice says, on the day it was booked | all rooms paid on day one |
| Blended cost | average price over all accounts of a company | |
| Chargeback | the cost is booked against the team's budget | paying the 510 |
| Commitment | promise to rent for one or more years, for a lower price. AWS: savings plan, reserved instance | booking the month |
| Coverage | share of the bill that has an owner | 940 of 1,200 |
| Export, Cost and Usage Report | the table with all rows of the bill | the bill, line by line |
| FOCUS | open standard for the columns of such a table | one language for all bills |
| Idle cost | the part of a machine that no pod asked for or used | an empty room |
| Key | rule for splitting the pot | heads or weeks |
| Line item | one row of the bill | one line |
| Pot, shared cost | what has no single owner | hallway, food without a name |
| Request | what a pod has reserved for itself | a shelf in the fridge |
| Showback | the team sees its cost, no money moves | the list on Sunday |
| Unit cost | cost for one order, one mail, one search | |

<a id="rf-27"></a>
## `RF-27` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | AWS, "Line item columns" (Cost and Usage Report 2.0), read December 22, 2026 [link](https://docs.aws.amazon.com/cur/latest/userguide/table-dictionary-cur2-line-item.html) | `read` |
| <a id="r2"></a>2 | AWS, "What are AWS Cost and Usage Reports?", read December 23, 2026 [link](https://docs.aws.amazon.com/cur/latest/userguide/what-is-cur.html) | `read` |
| <a id="r3"></a>3 | AWS, "Organizing and tracking costs using AWS cost allocation tags", read December 23, 2026 [link](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/cost-alloc-tags.html) | `read` |
| <a id="r4"></a>4 | AWS, "Backfill cost allocation tags", read December 23, 2026 [link](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/cost-allocation-backfill.html) | `read` |
| <a id="r5"></a>5 | AWS, "Tag policy syntax and examples", read December 23, 2026 [link](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_example-tag-policies.html) | `read` |
| <a id="r6"></a>6 | AWS, "Savings Plans columns" (Cost and Usage Report 2.0), read December 22, 2026 [link](https://docs.aws.amazon.com/cur/latest/userguide/table-dictionary-cur2-savings-plan.html) | `read` |
| <a id="r7"></a>7 | AWS, "Reserved Instances and Savings Plans discount sharing", read December 23, 2026 [link](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/ri-turn-off.html) | `read` |
| <a id="r8"></a>8 | AWS, "Understanding split cost allocation data", read December 23, 2026 [link](https://docs.aws.amazon.com/cur/latest/userguide/split-cost-allocation-data.html) | `read` |
| <a id="r9"></a>9 | AWS, "Example of split cost allocation data", read December 23, 2026 [link](https://docs.aws.amazon.com/cur/latest/userguide/example-split-cost-allocation-data.html) | `read` |
| <a id="r10"></a>10 | FinOps Foundation, "Invoicing & Chargeback", FinOps Framework, read December 23, 2026 [link](https://www.finops.org/framework/capabilities/invoicing-chargeback/) | `read` |
| <a id="r11"></a>11 | FinOps Foundation, FOCUS specification 1.5, changelog and column "Effective Cost", December 2026 [link](https://raw.githubusercontent.com/FinOps-Open-Cost-and-Usage-Spec/FOCUS_Spec/v1.5/CHANGELOG.md), [link](https://raw.githubusercontent.com/FinOps-Open-Cost-and-Usage-Spec/FOCUS_Spec/v1.5/specification/datasets/cost_and_usage/columns/effectivecost.md) | `read` |
| <a id="r12"></a>12 | FinOps Foundation, FOCUS sample data, version 1.0, 1,000 rows [link](https://raw.githubusercontent.com/FinOps-Open-Cost-and-Usage-Spec/FOCUS-Sample-Data/adbdd17a132984d6e8583c149c236d2199c3f5bc/FOCUS-1.0/focus_sample.csv) | `read` |
| <a id="r13"></a>13 | OpenCost, "OpenCost Specification" [link](https://github.com/opencost/opencost/blob/3535a89e5aa7d76f267c4b8bf0187f72f134b383/spec/opencost-specv01.md) | `read` |
| <a id="r14"></a>14 | The Stack, "AWS admits bill error alarms failed to rouse engineering", July 19, 2026, quotes AWS's status page [link](https://www.thestack.technology/aws-admits-bill-error-alarms-failed-to-rouse-engineering/) | `read` |
| <a id="r15"></a>15 | S.-J. Wiggers, "AWS Billing Bug Shows Customers Trillion-Dollar Estimates While Its Own Cost Alarms Fail to Act", InfoQ, July 22, 2026 [link](https://www.infoq.com/news/2026/07/aws-billing-estimates-incident/) | `read` |
| <a id="r16"></a>16 | T. Hunt, "How I Got Pwned by My Cloud Costs", January 24, 2022 [link](https://www.troyhunt.com/how-i-got-pwned-by-my-cloud-costs/) | `read` |
| <a id="r17"></a>17 | Netflix Technology Blog, "Byte Down: Making Netflix's Data Infrastructure Cost-Effective", 2020 [link](https://netflixtechblog.com/byte-down-making-netflixs-data-infrastructure-cost-effective-fee7b3235032) | `read` |
| <a id="r18"></a>18 | J. Han, P. Phadnis, "Cloud Efficiency at Netflix", 2024 [link](https://netflixtechblog.com/cloud-efficiency-at-netflix-f2a142955f83) | `read` |
| <a id="r19"></a>19 | J. Rice, A. Matlin, "Our Journey Towards Cloud Efficiency", The Airbnb Tech Blog, April 6, 2021 [link](https://medium.com/airbnb-engineering/our-journey-towards-cloud-efficiency-9c02ba04ade8) | `read` |
| <a id="r20"></a>20 | Airbnb, prospectus (form 424B4), December 2020, results of operations [link](https://www.sec.gov/Archives/edgar/data/1559720/000119312520315318/d81668d424b4.htm) | `read` |
| <a id="r21"></a>21 | AWS, "Key 2026 re:Invent Launches to Turbocharge Your FinOps Practice" [link](https://aws.amazon.com/blogs/aws-cloud-financial-management/aws-cloud-financial-management-key-2026-reinvent-launches-to-turbocharge-your-finops-practice/) | `read` |
| <a id="r22"></a>22 | AWS, "Data Exports table dictionary", read December 22, 2026 [link](https://docs.aws.amazon.com/cur/latest/userguide/dataexports-table-dictionary.html) | `read` |
| <a id="r23"></a>23 | Microsoft, "FOCUS cost and usage details file schema", read December 22, 2026 [link](https://learn.microsoft.com/en-us/azure/cost-management-billing/dataset-schema/cost-usage-details-focus) | `read` |
| <a id="r24"></a>24 | Google, "Understand the Cloud Billing data tables in BigQuery", read December 22, 2026 [link](https://docs.cloud.google.com/billing/docs/how-to/export-data-bigquery-tables) | `read` |
| <a id="r25"></a>25 | AWS, "Enabling split cost allocation data", read December 23, 2026 [link](https://docs.aws.amazon.com/cur/latest/userguide/enabling-split-cost-allocation-data.html) | `read` |
| <a id="r26"></a>26 | AWS, "Splitting charges within cost categories", read December 23, 2026 [link](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/splitcharge-cost-categories.html) | `read` |
| <a id="r27"></a>27 | AWS, "AWS Support Plan Pricing", read December 23, 2026 [link](https://aws.amazon.com/premiumsupport/pricing/) | `read` |
| <a id="r28"></a>28 | AWS, "Using account tags for cost allocation", read December 23, 2026 [link](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/account-tags-cost-allocation.html) | `read` |
| <a id="r29"></a>29 | AWS, "Tag Auto Scaling groups and instances", read December 23, 2026 [link](https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-tagging.html) | `read` |
| <a id="r30"></a>30 | AWS, "Cost Analytics columns" (Cost and Usage Report 2.0), read December 23, 2026 [link](https://docs.aws.amazon.com/cur/latest/userguide/table-dictionary-cur2-cost-analytics.html) | `read` |
| <a id="r31"></a>31 | Microsoft, "Understand cost details fields", read December 23, 2026 [link](https://learn.microsoft.com/en-us/azure/cost-management-billing/automate/understand-usage-details-fields) | `read` |
| <a id="r32"></a>32 | Google, "Structure of Standard data export", read December 23, 2026 [link](https://docs.cloud.google.com/billing/docs/how-to/export-data-bigquery-tables/standard-usage) | `read` |
| <a id="r33"></a>33 | AWS, "Post-Event Summaries", read December 23, 2026 [link](https://aws.amazon.com/premiumsupport/technology/pes/) | `read` |
