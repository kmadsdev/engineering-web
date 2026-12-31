<!-- NW-13.39 | deep | L -->
# Warehouse-Scale Computers
`NW-13.39` [Cloud](../../README.md) › Inside a Cloud › Cloud Internals · about 77 minutes

When you search the web, no single computer answers. A building does: tens of thousands of servers that share one network, one power supply and one cooling system, and that are programmed, repaired and paid for as one machine. After this page you can say what such a building breaks every day, why one slow server in a hundred slows down most searches, what a year of it costs, and you'll have built a small one that survives a dead rack and a hot afternoon.

**Needs**: [Spine-Leaf Topology](../../../networking/routing/spine-leaf-topology/README.md), [Rack Power & Cooling](../../../hardware-silicon/server-design/rack-power-cooling/README.md), [Tail Latency (p95, p99)](../../../reliability-performance/performance-laws/tail-latency/README.md). **Leads to**: [Region Planning](../../data-centers/region-planning/README.md), [Power Efficiency (PUE)](../../data-centers/power-efficiency/README.md), [Cluster Managers (Borg, Mesos)](../../../distributed-systems/cluster-scheduling/cluster-managers/README.md)

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <tr><td colspan="4" align="left"><b>Level 1: The idea</b> · You've never heard of it · about 11 minutes</td></tr>
    <!-- The Idea -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>The Idea</h3>
    <h8>A scene</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">A Hive Without a Boss</a></td><td>Which one is the animal: the bee or the hive</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Hot Afternoon</a></td><td>What a hive does when it can't get rid of its own heat</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Ludo's Phone Round</a></td><td>Why one keeper in the garden holds up a hundred others</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">From the Hive to the Building</a></td><td>Which part of a data center is the bee, the frame and the beard</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 18 minutes</td></tr>
    <!-- Building -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Building</h3>
    <h8>What is shared</h8></td>
    <td nowrap><code>BU-05</code></td><td><a href="#bu-05">Server, Rack, Block, Building</a></td><td>Which things 40, 1,280 and 56,000 servers have in common</td></tr>
    <tr><td nowrap><code>BU-06</code></td><td><a href="#bu-06">Power & Cooling Chain</a></td><td>Which way the power comes in and the heat goes out</td></tr>
    <tr><td nowrap><code>BU-07</code></td><td><a href="#bu-07">Bandwidth Inside & Outside the Rack</a></td><td>Why a neighbor in the same rack is nearer than the rest of the hall</td></tr>
    <!-- Working as One -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Working as One</h3>
    <h8>Who does what</h8></td>
    <td nowrap><code>WK-08</code></td><td><a href="#wk-08">Cluster Scheduler</a></td><td>How a program finds a place among 56,000 servers</td></tr>
    <tr><td nowrap><code>WK-09</code></td><td><a href="#wk-09">Copies in Different Racks</a></td><td>How three copies of a file are placed so that one switch can't take them</td></tr>
    <tr><td nowrap><code>WK-10</code></td><td><a href="#wk-10">Drain, Repair, Return</a></td><td>How a dead server leaves the building without anybody hurrying</td></tr>
    <tr><td nowrap><code>WK-11</code></td><td><a href="#wk-11">Utilization</a></td><td>Why half of the cores are idle, and what fills them</td></tr>
    <!-- Cost -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Cost</h3>
    <h8>Who pays for the hive</h8></td>
    <td nowrap><code>CO-12</code></td><td><a href="#co-12">Cost of a Year</a></td><td>Where 160 million dollars a year go</td></tr>
    <tr><td nowrap><code>CO-13</code></td><td><a href="#co-13">Own Building or Rented Servers</a></td><td>From which size a hive of your own is worth it</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 36 minutes</td></tr>
    <!-- Slowest Answer -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Slowest Answer</h3>
    <h8>In slow motion</h8></td>
    <td nowrap><code>TL-14</code></td><td><a href="#tl-14">One Search on 100 Leaves</a></td><td>Where 106 ms come from when 99 servers need 10</td></tr>
    <tr><td nowrap><code>TL-15</code></td><td><a href="#tl-15">Tail Amplification</a></td><td>How 1 slow answer in 100 becomes 63 slow searches in 100</td></tr>
    <tr><td nowrap><code>TL-16</code></td><td><a href="#tl-16">Hedged Requests</a></td><td>What the second question costs, and when it makes everything worse</td></tr>
    <!-- Failure as Routine -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Failure as Routine</h3>
    <h8>What breaks how often</h8></td>
    <td nowrap><code>FR-17</code></td><td><a href="#fr-17">A Year of Failures</a></td><td>How many servers, disks and switches die on an ordinary day</td></tr>
    <tr><td nowrap><code>FR-18</code></td><td><a href="#fr-18">Drive Stats Record</a></td><td>How the failure rate of a disk is counted, from the line in the file to 1.30 %</td></tr>
    <tr><td nowrap><code>FR-19</code></td><td><a href="#fr-19">Replica Placement & Rebuild</a></td><td>What a dead rack costs, and why many disks heal faster than one</td></tr>
    <tr><td nowrap><code>FR-20</code></td><td><a href="#fr-20">Corrupt Execution Errors</a></td><td>Processor cores that work, answer quickly, and now and then compute wrongly</td></tr>
    <tr><td nowrap><code>FR-21</code></td><td><a href="#fr-21">Correlated Software Failure</a></td><td>The mistake that reaches all copies at once, in every rack</td></tr>
    <!-- Scheduling -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Scheduling</h3>
    <h8>One scheduler, 10,000 machines</h8></td>
    <td nowrap><code>SC-22</code></td><td><a href="#sc-22">Job Declaration</a></td><td>What a wish looks like in bytes, and what each line of it prevents</td></tr>
    <tr><td nowrap><code>SC-23</code></td><td><a href="#sc-23">Feasibility & Scoring</a></td><td>How a scheduler chooses among 10,000 servers without looking at all of them</td></tr>
    <tr><td nowrap><code>SC-24</code></td><td><a href="#sc-24">Stranded Resources</a></td><td>How 24 free cores can be worth nothing</td></tr>
    <tr><td nowrap><code>SC-25</code></td><td><a href="#sc-25">Reclaimed Resources</a></td><td>How a server sells the same core twice, and who pays when both want it</td></tr>
    <tr><td nowrap><code>SC-26</code></td><td><a href="#sc-26">Data Center Tax</a></td><td>The quarter of all work that no program asked for</td></tr>
    <!-- Power & Heat -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Power & Heat</h3>
    <h8>Watts in, degrees out</h8></td>
    <td nowrap><code>PW-27</code></td><td><a href="#pw-27">Server Power at Partial Load</a></td><td>Why half-empty servers waste more than full ones</td></tr>
    <tr><td nowrap><code>PW-28</code></td><td><a href="#pw-28">Power Oversubscription & Capping</a></td><td>Why more servers hang on a transformer than it can feed</td></tr>
    <tr><td nowrap><code>PW-29</code></td><td><a href="#pw-29">Minutes Without Cooling</a></td><td>How long a hall has after the chillers stop, computed</td></tr>
    <tr><td nowrap><code>PW-30</code></td><td><a href="#pw-30">Accelerator Racks</a></td><td>What happens to a hall for 20 kW when racks for 100 come</td></tr>
    <!-- Network -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Network</h3>
    <h8>From rack to rack</h8></td>
    <td nowrap><code>NT-31</code></td><td><a href="#nt-31">Fabric in Numbers</a></td><td>How many switches and how much glass connect 1,400 racks</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>Three days on which a building wasn't enough</h8></td>
    <td nowrap><code>RC-32</code></td><td><a href="#rc-32">Google London, July 19, 2022</a></td><td>How a data center was switched off to save its machines</td></tr>
    <tr><td nowrap><code>RC-33</code></td><td><a href="#rc-33">Azure Australia East, August 30, 2023</a></td><td>How a lightning strike 18 miles away stopped two halls</td></tr>
    <tr><td nowrap><code>RC-34</code></td><td><a href="#rc-34">Meta's Core 59</a></td><td>How a power of 1.1 made files disappear</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 9 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>A small warehouse</h8></td>
    <td nowrap><code>BY-35</code></td><td><a href="#by-35">Five Steps</a></td><td>From a list of crashes to a hall that overheats</td></tr>
    <tr><td nowrap><code>BY-36</code></td><td><a href="#by-36">Exercises</a></td><td>Five questions from easy to hard, with answers</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 3 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>To look up</h8></td>
    <td nowrap><code>RF-37</code></td><td><a href="#rf-37">What People Get Wrong</a></td><td>Seven sentences that sound right</td></tr>
    <tr><td nowrap><code>RF-38</code></td><td><a href="#rf-38">Formulas</a></td><td>Eight sums for a building of your own</td></tr>
    <tr><td nowrap><code>RF-39</code></td><td><a href="#rf-39">Glossary</a></td><td>The words of this page, each with its picture</td></tr>
    <tr><td nowrap><code>RF-40</code></td><td><a href="#rf-40">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A beehive, a hot afternoon and a hundred phone calls. No computer needed.

<a id="id-01"></a>
## `ID-01` A Hive Without a Boss
<!-- The Idea | A scene | Which one is the animal: the bee or the hive -->
Ludo keeps bees at the edge of a village. His granddaughter Inés is allowed to look into an open hive for the first time, and she asks: "Which one is the boss?"

![Two rows of blue, green and yellow wooden beehives stand on an old farm trailer in a green valley, behind a wire fence](./figures/beehives.jpg)
*Figure 1: Each of these boxes is one hive. Nobody who looks at them asks how a single bee is doing. Photo: Xoqoni Said, [CC0](https://creativecommons.org/publicdomain/zero/1.0/), [source](https://commons.wikimedia.org/wiki/File:Beehive_in_mountain.jpg). Scaled down.*

"None," says Ludo. The queen lays eggs, but she gives no orders. In summer a strong hive has up to 60,000 bees. In this box there are about 40,000, and each one does what's needed next to it. Some fetch nectar. Some stand at the door and fan with their wings. Together they keep the middle of the hive, where the young ones grow, at about 35 degrees, in April and in August. No single bee can do that, or even knows that it's happening.

![A beehive cut open. Six frames hang in it, full of bees. Three bees fan at the door, three fly out for nectar, one carries a dead bee away. Ludo and his granddaughter Inés stand beside it](./figures/hive.svg)
*Figure 2: Nearly every job is done by many bees, and none of them gives orders. Only the queen lays the eggs, and if she dies, the bees raise a new one.*

Then Inés finds a dead bee in front of the door, and she's sad. Ludo does a sum with her. In summer a bee lives for about six weeks, which is 42 days. If 40,000 live in the hive, then 40,000 / 42 = **about 950 die every day**. Most of them don't come home from a flight, and the few that die inside are carried out. The hive doesn't stop for one minute. New bees hatch every day, and the work of a dead one is taken over by whoever is near.

Ludo can even lift out one of the wooden frames with everything on it. The rest goes on, because the honey is spread over all the others as well.

So the animal isn't the bee. **The animal is the hive**, and it was built for bees that die.

Sources: [[23]](#r23)[[26]](#r26)

<a id="id-02"></a>
## `ID-02` Hot Afternoon
<!-- The Idea |  | What a hive does when it can't get rid of its own heat -->
There's one thing that can hurt all the bees at once, and that's heat. 40,000 working bees in a box are a small oven. On the hottest day of July Ludo and Inés sit in front of the hive and watch.

![Four pictures of the hive on a hot day. At noon two bees fan. At two o'clock eight fan. At four it's 36 degrees inside. At half past four most bees hang outside in a cluster and it's 35 degrees again](./figures/hot.svg)
*Figure 3: First the hive puts more bees on cooling. When that isn't enough, many stop working and go outside, and there's less to cool.*

At noon a few bees fan, and most fetch nectar. At two o'clock many fan, and others bring water, which cools as it dries. At four o'clock even that isn't enough, and it gets warmer inside.

Then something happens that Inés didn't expect. The bees come out, thousands of them, and hang on the front of the box like a beard. They do nothing. "Are they lazy?" she asks. "No," says Ludo. "**A bee that works makes heat. With them outside, it stays cooler for the young ones.**" When the night has cooled the hive, they go back in.

What did the afternoon cost? A few hours of work of those outside. What would it have cost if all of them had stayed in and gone on working? Perhaps the young ones, because they don't grow up when it's much warmer than 36 degrees.

Sources: [[23]](#r23)[[24]](#r24)

<a id="id-03"></a>
## `ID-03` Ludo's Phone Round
<!-- The Idea |  | Why one keeper in the garden holds up a hundred others -->
The beekeepers of the valley have a club with 100 hives. On Sunday evening Ludo has to report how much honey there is in all of them. For each hive, two members keep a notebook, and both notebooks say the same. The club has a phone system that rings 100 people at once.

![Three pictures. At 18:00 Ludo calls 100 keepers. At 18:01 99 have answered. At 18:11 Tomas comes in from the garden and answers as the last one](./figures/round.svg)
*Figure 4: 99 answers after a minute are worth nothing, because Ludo needs the sum. The last one decides when he's finished.*

Tomas isn't slow. He answers at once on 99 evenings of 100, and today he was in the garden. The trouble is that this is true for **everybody** on the list. Somewhere among 100 people somebody is nearly always in the garden. If each is out on one evening in 100, Ludo has to wait on about 63 evenings of 100. That sounds like too many. But all 100 are at home only if the first one is, and the second one, and so on. Take 100 evenings and remove 1 % for the first keeper, then 1 % of the rest for the second, a hundred times: 37 evenings are left.

He can't forbid them to have a garden. What he can do is use the second notebook.

![Two pictures. At 18:01 Ludo calls the other keeper of hive 62. At 18:02 Greta answers: eleven jars. Ludo has all 100 answers](./figures/second-call.svg)
*Figure 5: Ludo waits until nearly all have answered, and only then calls the second keeper of the hives that are missing.*

He doesn't call all 200 people at the beginning. That would be twice the work every Sunday. **He waits a minute, and then he asks a second time, only where it's needed.** It fails only when both keepers of the same hive are in the garden.

<a id="id-04"></a>
## `ID-04` From the Hive to the Building
<!-- The Idea |  | Which part of a data center is the bee, the frame and the beard -->
A big search engine, a video service or a cloud has more data than fits into any computer, and more users than any computer can serve. So its owner fills a **data center**, a building made for computers, with ordinary **servers**. A server is a computer without a screen that works for others. They're stacked in tall cabinets, 40 in each, called **racks**. 56,000 of them stand in the building of this page.

And then the same thing happens as with the bees. A server is good and runs for years. But if one of 20 crashes in a year, 56,000 servers make **eight crashes on an ordinary day**. The search can't stop for each of them. So the programs are written like a hive. One of them, the **scheduler**, gives the work of a dead server to others. Every piece of data exists more than once, and the dead ones are carried out later. And if it gets too hot, some servers are switched off to save the rest, which is called **shedding load**. The people who built the first of these buildings gave it a name: a **warehouse-scale computer**. The computer isn't the box in the rack. It's the building.

![A bright aisle between two rows of tall black racks in a hall](./figures/machine-hall.jpg)
*Figure 6: The inside of a hive for computers, at Virginia Tech in 2008. Each black cabinet is a rack with many servers. Photo: Christopher Bowns, [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0), [source](https://commons.wikimedia.org/wiki/File:Virginia_Tech_-_data_center.jpg). Cropped and scaled down.*

![Eight pairs. Hive is the building, bee is a server, frame is a rack, fanning bees are the cooling, bees that hang outside are servers that are switched off, Ludo is the front server that asks 100 others, Tomas is a server that answers late, Greta is a copy of the data on another server](./figures/map.svg)
*Figure 7: Every part of the scene has its counterpart in the building.*

| Word | In the scene | In plain words |
|---|---|---|
| **Server** | a bee | one computer that works for others, without screen and keyboard |
| **Rack** | a frame | a cabinet with 40 servers that share one network box |
| **Warehouse-scale computer** | the hive | a building full of servers that works as one machine |
| **Scheduler** | nobody in the hive, each bee sees what's missing | the program that decides which server does which work |
| **Copy** | the second notebook | the same data once more, on another server |
| **Slowest answer** | Tomas in the garden | the one that decides when the whole is finished |
| **Shed load** | the beard of bees | give up some work, so that the rest survives |

**Where the picture stops being true.** Nobody hatches a server: each one costs thousands of dollars, and somebody has to unscrew the dead one. A hive has no plan, but a building has one. A few programs decide where everything runs, and when they're wrong, they're wrong for everybody. And bees don't make phone calls. The hive shows how a building lives with its dead, the phone round shows how it answers.

**Where you've met it.** Every web search, every video and every photo in an online album comes out of such a building. If a big website was gone for an afternoon on a very hot day, perhaps you saw a beard of bees: in July 2022 Google switched off a data center in London to save its machines. Level 3 tells [that afternoon](#rc-32).

**In one breath**: A big website runs on a building, and the building is the computer, as the hive is the animal. Some of its servers die every day and nobody minds, because others take over their work and every piece of data exists more than once. What does hurt is what hits all of them at once, such as heat, and what makes all of them wait for one, such as the slowest answer.

What stands in such a building, how does the work find its server, and what does a year of it cost?

# Level 2: How it works
The hive as a machine: what's in it, who gives out the work, and who pays.

The words of this level. A **core** is the part of a processor that does one thing at a time, and a server of this page has 32 of them. **Memory** is what a server forgets when it's switched off, a **disk** keeps it. Memory is counted in **GiB**, which is a gigabyte and 7 % more. A **switch** is the box into which the network cables of a rack are plugged. **Gbit/s** is a speed: at 8 Gbit/s one gigabyte arrives every second. How much a cable or a group of cables can carry is its **[bandwidth](../../../networking/network-models/bandwidth-latency-jitter-packet-loss/README.md)**. A **watt** is a measure of power, and every watt that a server takes comes out as heat. A **megawatt** (MW) is a million of them, about as much as 1,000 electric heaters at 1,000 watts. A **job** is a program that somebody wants to run, for example "the search". It consists of many equal **tasks**, and each task runs on one server.

![Four boxes from left to right. A server with 32 cores and 500 watts, a rack with 40 servers and 20 kilowatts, a block with 32 racks, a building with 1,400 racks and 28 megawatts](./figures/parts.svg)
*Figure 8: Each step to the right is one more thing that's shared, and that takes down everything inside it when it fails.*

This is the way of one search through the building:

1. The question arrives at a **front server**. It has no part of the index itself. It takes questions, passes them on and puts the answers together, like Ludo.
2. The index, the list of which word stands on which page, is cut into 100 parts. Each part lies on several servers. The front server asks 100 servers at once, one for each part.
3. Each of them looks through its own part, mostly in memory, and sends back its best hits.
4. The front server waits, asks a copy where an answer is missing, sorts all hits and sends you the best ten.
5. Meanwhile, eight servers crash during the day. The scheduler has started their tasks somewhere else before anybody has looked.

## Reference building
| Parameter | WSC-1 | Origin |
|---|---:|---|
| Servers | 56,000, each with 32 cores, 256 GiB of memory, at most 500 W | set |
| Racks | 1,400 with 40 servers each, so 20 kW per rack | set, calc |
| Power for the servers | 28 MW | calc: 56,000 x 500 W |
| Power from the grid at full load | 32.2 MW, 1.15 times as much | set, calc |
| Servers that crash in a year | 5 % | the upper end of what Google reports for mature servers [[1]](#r1) |
| Hard disks | 100,000 of 24 TB, spread over the servers | set |
| Disks that fail in a year | 1.30 % | Backblaze, third quarter of 2026 [[3]](#r3) |
| Rack switches that fail in a year | 3.9 % | Microsoft, one type of switch in a study of 2011. Over all types it was about 5 % [[5]](#r5) |
| Network of a server | 100 Gbit/s | set |
| Network of a rack to the rest | 4 x 400 = 1,600 Gbit/s | set |
| Life of a server | 6 years | [[1]](#r1) |
| Life of the building | 15 years | set |
| Price of a server, of the building | $8,000, $12 per watt | set, [[1]](#r1) |
| Electricity | $0.07 per kWh | set |
| Repairs, running the building | 5 % of the server price per year, $0.05 per watt and month | [[1]](#r1), its example |
| Network equipment | $1,000 per server | set |
| A dead server is back after | 2 days | set |
| Renting the same: one virtual CPU | $0.048 per hour, list price of a common type | the price of [Virtual Machines](../../compute/virtual-machines/README.md) |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude.

<a id="bu-05"></a>
## `BU-05` Server, Rack, Block, Building
<!-- Building | What is shared | Which things 40, 1,280 and 56,000 servers have in common -->
A frame of the hive can be lifted out, and the rest goes on. In the building that frame is the rack. The question at each level is the same: what do the machines in here share, and so lose together?

| Level | In WSC-1 | What its servers share | If that fails |
|---|---|---|---|
| Server | 32 cores, 256 GiB | one power supply, one main board | the tasks of one server move |
| Rack | 40 servers | one switch, one power supply line | 40 servers are gone at once |
| Block | 32 racks = 1,280 servers | four switches in the middle | with one of four gone, a quarter of the bandwidth |
| Part of the hall | hundreds of racks | one transformer, one row of chillers | hundreds of racks are gone or too hot |
| Building | 1,400 racks | the grid, the roof, the scheduler | another building has to take over |

- **The servers are ordinary on purpose.** One huge computer with thousands of cores would answer faster inside itself, but it costs far more per core, and it still breaks. As soon as the work doesn't fit into one machine, the software has to live with many. Then it can live with cheap ones.
- **A thing that everybody shares is efficient and dangerous at the same time.** One chiller plant for 1,400 racks costs less than 1,400 small ones. That's why the real cases of Level 3 are about cooling.
- **A cluster** is the group of servers that one scheduler manages. At Google a typical one had about 10,000 machines [[6]](#r6), and a building can hold several.

How the switches are connected has [a page of its own](../../../networking/routing/spine-leaf-topology/README.md).

Sources: [[6]](#r6)

<a id="bu-06"></a>
## `BU-06` Power & Cooling Chain
<!-- Building |  | Which way the power comes in and the heat goes out -->
Every watt has to be brought in as electricity and carried out as heat. The bees need nectar and fanning wings, the building needs a transformer and a chiller.

![Two rows. In the upper one power goes from the line over a transformer and batteries to the rack, with a diesel generator that takes over. In the lower one 20 kilowatts of heat go from the rack over the air of the hall, a chiller and a cooling tower to the outside air](./figures/power-heat.svg)
*Figure 9: Power flows to the right, heat flows back to the left. If either chain breaks at one link, the rack has to stop.*

- **In.** The power line brings electricity with thousands of volts, because thin cables can carry more power that way. A **transformer** turns it into 400 to 480 volts, which the hall can use. If the grid fails, batteries carry the load until the diesel generators run. A generator needs 10 to 15 seconds for that [[1]](#r1).
- **Out.** Fans pull cold air through the servers. The warm air heats water, a **chiller** (a refrigerator for water) cools it again, and a cooling tower on the roof gives the heat to the air outside. Where it's cold enough, the chiller can rest.
- **The overhead has a name.** If the building takes 32.2 MW and its servers get 28, the ratio is 1.15. It's called **PUE**, power usage effectiveness. Google's fleet had 1.09 in 2025, and the average in the industry survey that Google cites was 1.54 [[18]](#r18). How it's measured and lowered is in [Power Efficiency](../../data-centers/power-efficiency/README.md).

![The roof of a data center at dusk, seen from above, with long rows of round fans and a row of gray containers](./figures/data-center-roof.jpg)
*Figure 10: The fanning bees of a data center: its roof with cooling towers and backup generators. When these fans stand still, the hall below has minutes. Photo: Rsparks3, [CC0](https://creativecommons.org/publicdomain/zero/1.0/), [source](https://commons.wikimedia.org/wiki/File:Data_center_roof.jpg). Scaled down.*

Sources: [[1]](#r1)[[18]](#r18)

<a id="bu-07"></a>
## `BU-07` Bandwidth Inside & Outside the Rack
<!-- Building |  | Why a neighbor in the same rack is nearer than the rest of the hall -->
The door of a hive is narrow, and so is the way out of a rack. The 40 servers of a rack can send 40 x 100 = 4,000 Gbit/s together. The four cables that leave the rack carry 1,600.

| 1 TB of data, read from | Speed | Time |
|---|---:|---:|
| the server's own memory | 307 GB/s | 3.3 s |
| another server in the same rack | 100 Gbit/s | 80 s |
| another rack, if all 40 servers send at the same time | 1,600 / 40 = 40 Gbit/s | 200 s |

This is called **oversubscription**: 4,000 to 1,600 is 2.5 to 1. It's a bet that not all 40 want to leave the rack at the same moment. In practice 3 to 1 and more is common [[1]](#r1).

- **Software can win the bet or lose it.** A job that sorts data from all servers to all servers loses it. A job that computes where the data lies doesn't need the way out at all.
- **Without the bet it's more expensive.** For 1 to 1, each rack of WSC-1 would need 4,000 / 400 = ten cables instead of four, and the switches behind them would have to grow by the same factor of 2.5.
- **Near is good for speed and bad for safety.** Three copies of a file in one rack are written fast, and they die together. The next group of topics decides that conflict.

Sources: [[1]](#r1)

<a id="wk-08"></a>
## `WK-08` Cluster Scheduler
<!-- Working as One | Who does what | How a program finds a place among 56,000 servers -->
In the hive each bee sees what's missing. Servers can't, so a program does it for them. The **scheduler** knows for every server how many cores and how much memory are free. You don't tell it *where* your program should run. You tell it *what* you want.

"I want 100 tasks of `search-leaf`. Each needs 4 cores and 32 GiB. Not more than one of them in a rack." The scheduler then does the same four things again and again:

1. **Filter**: which servers have enough free, and are allowed?
2. **Score**: which of them is the best? For example the one that's nearly full, so that others stay empty for large tasks.
3. **Start** the task there, and write down that its cores are taken.
4. **Compare** what should run with what does run. If a server stops answering, its tasks are missing, and the loop starts them somewhere else.

```mermaid
flowchart LR
    W["Wish: 100 tasks"] --> C{"Compare"}
    R["World: 99 run,<br/>a server is silent"] --> C
    C -->|"1 is missing"| F["Filter, score"]
    F --> S["Start it on<br/>another server"]
    S --> R
```
*Figure 11: The loop never ends. A new job, a crash and an update are all the same to it: a difference.*

The fourth step is the heart. Nobody writes a program for "server 4,711 has crashed". A crash is only a difference between the wish and the world, like a new job. The best-known scheduler that everybody can use is **Kubernetes**, a free program that spreads other programs over a group of servers. It came from Google's experience with **Borg**, the scheduler of its own buildings. [Cluster Managers](../../../distributed-systems/cluster-scheduling/cluster-managers/README.md) compares them.

- **A priority is part of the wish.** The search is important, the monthly statistics can wait. If it gets tight, the scheduler ends the statistics and gives their place to the search.
- **It takes seconds, not milliseconds.** In Google's Borg a task typically needed about 25 seconds from the request to the start, and 80 % of that was copying the program to the server [[6]](#r6). So a user's request can't wait for a restart: at every moment a few more tasks must run than are needed.

Sources: [[6]](#r6)

<a id="wk-09"></a>
## `WK-09` Copies in Different Racks
<!-- Working as One |  | How three copies of a file are placed so that one switch can't take them -->
Greta and Tomas have the same notebook. That helps if one of them is in the garden. It doesn't help if both live in the same house and the line to that house is cut.

![Three times four racks, the second one is dead each time. With all copies in that rack none is left, with places wherever there's room one can be left, with one copy per rack two are left](./figures/racks.svg)
*Figure 12: The same three copies and the same dead rack. Only the place decides.*

The rule: **copies go into different racks**, and copies of important data also into different buildings. A thing that fails as one, such as a rack behind its switch, is called a **failure domain**. The scheduler and the storage system have to know them, because from the outside all servers look the same.

- **It costs the narrow way.** Each write has to leave its rack at least once. With 2.5 to 1 that's the expensive direction.
- **Three full copies aren't the only way.** Large stores cut a file into pieces and add computed ones, so that any few may be missing. It needs less space and more network, see [Erasure Coding](../../../data-storage/object-storage-features/erasure-coding/README.md).
- **A building is a failure domain too.** What stands outside of it is the subject of [Regions & Availability Zones](../../cloud-models/regions-availability-zones/README.md).

<a id="wk-10"></a>
## `WK-10` Drain, Repair, Return
<!-- Working as One |  | How a dead server leaves the building without anybody hurrying -->
Nobody runs when a bee dies. In the building, too, the work is moved within seconds or minutes, and the machine is repaired some day this week.

```mermaid
stateDiagram-v2
    [*] --> Working
    Working --> Suspect: silent
    Suspect --> Working: answers
    Suspect --> Broken: its tasks run<br/>somewhere else
    Working --> Drained: planned update
    Drained --> Working: updated
    Broken --> Repair: a technician<br/>collects several
    Repair --> Testing
    Testing --> Working: passed
    Testing --> Scrapped: broken again
```
*Figure 13: A server's life. "Silent" means that several checks in a row got no answer. The way over Drained is walked far more often than the way over Broken.*

- **How many are out?** 7.7 crashes a day, two days in repair: about 15 of 56,000 servers at any moment.
- **Planned restarts are much more frequent than crashes.** At Google half of all machines or more restarted at least once a month, planned updates included (2018) [[1]](#r1). For WSC-1 that's at least 28,000 restarts a month, against 230 crashes. The software that moves tasks away from a crash also does the updates. That's its everyday use.
- **Drain** means: first no new tasks, then move the old ones, then switch off. A crash is a drain without a warning.
- **A few servers fail again and again.** Whoever comes back from repair is tested first, and one that returns too often is scrapped.

Sources: [[1]](#r1)

<a id="wk-11"></a>
## `WK-11` Utilization
<!-- Working as One |  | Why half of the cores are idle, and what fills them -->
At noon a few bees fan and most fetch nectar. Nobody waits for work. Servers do: people search by day and sleep at night, and for the evening of the big match there must be room.

- **What was normal.** In 2007 Google published that its servers spent most of their time between 10 and 50 % of their capacity [[9]](#r9). In 2024 it was 40 to 60 %, with a mean of about 50 % in the clusters that were measured [[1]](#r1).
- **What fills them.** Work that can wait: statistics, video conversion, index building. It runs on the same servers as the search, and it's stopped as soon as the search needs the cores. This is called **colocation**. Google computed that separate clusters for the two kinds would need 20 to 30 % more machines [[6]](#r6).
- **Why not 100 %.** Near the limit every task waits for others, and the slow answers become more. A building without free servers also can't take over the work of the dead ones.

Sources: [[1]](#r1)[[6]](#r6)[[9]](#r9)

<a id="co-12"></a>
## `CO-12` Cost of a Year
<!-- Cost | Who pays for the hive | Where 160 million dollars a year go -->
A hive costs a wooden box. WSC-1 costs $448 million for servers and $336 million for the building before the first search. Both are divided by the years for which they last, and the rest is paid as it comes.

![Bars for a year. Servers 74.7 million dollars, building 22.4, repairs 22.4, running the building 16.8, electricity 14.8, network 9.3](./figures/money.svg)
*Figure 14: Nearly half of the money is the servers, and the electricity is a tenth. Computed by building.py from the reference table.*

```text
$ python3 building.py money
servers                  74.7 M$ a year    47%
building                 22.4 M$ a year    14%
repairs                  22.4 M$ a year    14%
running the building     16.8 M$ a year    10%
electricity              14.8 M$ a year     9%
network                   9.3 M$ a year     6%
together                160.4 M$ a year = 239 $ per server and month
...
```

One row by hand: 56,000 servers x $8,000 / 6 years = $74.7 million a year. The electricity: 28 MW x 0.75 x 1.15 x 8,760 hours = 211.6 million kWh, x $0.07 = $14.8 million. The 0.75 stands there because servers take about 75 % of their full power on average, at a use of about 50 % [[1]](#r1).

The prices are set, and they have an age. The book gives $6 to $13 per watt for the construction of large data centers in 2023, and 8 cents per kWh as the mean price for American industry in 2024. With 8 cents instead of 7, the electricity would be $16.9 million [[1]](#r1).

Interest isn't in the table. If the building is paid with a loan at 8 %, the book adds $0.05 per watt and month [[1]](#r1). That's $16.8 million a year. For servers of about this price per watt it adds nearly the same again. So with loans it's about $194 million a year instead of 160.

- **Over ten years** it's $1.6 billion, if all prices stay as they are. The servers are bought almost twice in that time, the building once.
- **An empty server costs nearly as much as a busy one.** Only the electricity gets smaller. So the price of real work depends on the use: 4.1 cents per core and hour at 25 %, 2.0 at 50 %, 1.4 at 75 %.
- **One more percent is worth millions.** If the servers do the same work at 51 % instead of 50 %, 1,098 fewer are needed. That's $3.1 million a year.
- **Servers now live six years.** The large clouds have moved to that number in their books. Servers don't break later than before. The new ones are no longer so much better that it pays to throw the old ones away [[1]](#r1).

Sources: [[1]](#r1)

<a id="co-13"></a>
## `CO-13` Own Building or Rented Servers
<!-- Cost |  | From which size a hive of your own is worth it -->
Ludo has hives because he sells honey. Somebody who wants one jar a month buys it.

A server of WSC-1 costs $239 a month, everything of the last table included. Clouds rent out **virtual CPUs**. One core of these processors can switch between two programs, and the cloud counts each of the two as a virtual CPU. So 32 cores are 64 of them. At the list price they cost 64 x 0.048 x 730 = $2,243 a month. That looks like a factor of nine. It isn't the profit of a cloud, and it isn't what you'd save:

| What's in the difference | Why |
|---|---|
| Unsold and spare servers | the cloud pays for them, you pay only for yours |
| Everything above the bare server | scheduler, storage, networks, security, support, sales |
| The list price itself | big customers pay less. Who promises to rent for a year pays 28 % less in one of Google's offers, for three years 46 %, see [Savings Plans & Reserved Capacity](../../finops/savings-plans-reserved-capacity/README.md). Then it's $1,211 instead of $2,243 |
| Your size | you'd pay for 40 servers and not for 56,000, and you'd need spare parts, a second building and people at night |

This table is a judgment that follows from these sums. No source gives an exact limit, so compute yours:

| You have | Take |
|---|---|
| a load that changes, or no team for hardware | rented servers |
| a few hundred servers with an even load over years | space in somebody else's data center, with your own racks. Compute both with your numbers |
| tens of thousands of servers and your own software to run them | a building of your own |

The price per server falls with size, because the chillers, the generators and the engineers who write the scheduler are paid once. It stops falling when the building becomes too large for the next power line, or too large a thing to lose at once.

Now the building stands, and every part has its price. But what happens in the milliseconds of one search when a server is slow, and in the minutes after the cooling stops?

# Level 3: Under the hood
One search millisecond by millisecond, a year of failures, and three buildings that got into trouble.

The words of this level. **p99** is the time within which 99 of 100 answers are there, p50 the same for half of them. A **leaf** is a server that holds one part of the index. A **replica** is one copy of such a part. Two more rows for the reference building, for the simulations of this level:

| Parameter | Value | Origin |
|---|---:|---|
| Answer of a leaf | 4 to 10 ms, evenly spread | set |
| Slow answers | 1 in 100, each 100 ms later | set, the share as in the example of [[2]](#r2) |
| Second question after | 9.8 ms, the p95 of a leaf | calc, `step4.py` |
| Air in the hall | 25,000 m³ | the example hall of [[1]](#r1), 25 MW |
| Racks and cooling water in the hall | 1,000 kg per rack, 100 tonnes of water | set |
| Chillers | 5 of 7 MW each, 4 are needed. They don't start with water above 33 °C | set |
| Disk | writes 250 MB/s, spends 25 MB/s of it on repairs for others | set |
| Cable between two switches | 100 m on average | set |
| Rack with accelerators | 130 kW | set, the book has 50 to 200 [[1]](#r1) |

<a id="tl-14"></a>
## `TL-14` One Search on 100 Leaves
<!-- Slowest Answer | In slow motion | Where 106 ms come from when 99 servers need 10 -->
Ludo calls 100 keepers, Tomas is in the garden, Greta has the same notebook. Here is his Sunday evening as a search. Server 62 is Tomas, and its copy is Greta. One thing is different: Ludo waited until 99 had answered and made one more call. The program asks again when 95 are there, so it makes five, and four of them turn out to be unnecessary.

![Slow motion in seven steps. The question goes to 100 servers at 0 ms. The first answer comes at 4.0 ms, half are there at 7.0 ms, 95 at 9.8 ms. Then the front server asks the copies of the five that are missing. Four of the five answer by themselves by 10.0 ms. The copy of server 62 answers at 17.1 ms, server 62 itself only at 105.7 ms](./figures/search.svg)
*Figure 15: The second question goes out at 9.8 ms and saves 88.6 of 105.7 ms. The times come from one_search.py.*

| Time | What happens | In the scene |
|---:|---|---|
| 0.0 ms | the front server sends the question to 100 leaves | 18:00, the phones ring |
| 4.0 ms | the first answer | |
| 7.0 ms | half of the answers | |
| 9.8 ms | 95 are there, 5 are missing: the same question goes to 5 replicas | 18:01, Ludo calls Greta |
| 10.0 ms | 4 of the 5 have answered by themselves, their second questions are withdrawn | |
| **17.1 ms** | the replica of server 62 answers, **the search is finished** | 18:02, "eleven jars" |
| 105.7 ms | server 62 would have answered now | 18:11, Tomas comes in |

```text
$ python3 one_search.py
   4.0 ms  answer 1 of 100 is there
   7.0 ms  answer 50 of 100 is there
   9.8 ms  answer 95 of 100 is there
  10.0 ms  answer 99 of 100 is there
   9.8 ms  5 servers haven't answered, their copies get the question
  17.1 ms  the copy of server 62 answers
 105.7 ms  server 62 itself would have answered
with the second question 17.1 ms, without it 105.7 ms
```

- **The search has the speed of its slowest leaf.** Half of the leaves were ready after 7 ms, and their answers lay in the memory of the front server and waited.
- **Why was 62 slow?** Nothing was broken. It may have been cleaning up its memory, writing a log, or serving another program on the same machine. Google's paper lists such causes: shared machines, background work, queues, the power limits of processors, garbage collection [[2]](#r2).
- **Way and work.** The 4 to 10 ms contain the network. A round trip inside a building takes about a tenth of a millisecond (**typ**), so it isn't what makes a leaf slow.

Sources: [[2]](#r2)

<a id="tl-15"></a>
## `TL-15` Tail Amplification
<!-- Slowest Answer |  | How 1 slow answer in 100 becomes 63 slow searches in 100 -->
On one evening in 100 Tomas is in the garden. All 100 keepers are at home only if each of them is: 0.99 x 0.99 x ... a hundred times, 0.99¹⁰⁰ = 0.366. So on 63.4 % of the evenings somebody is missing.

![Three rising curves. With 1 slow answer in 100, a search over 100 servers is slow in 63.4 percent of cases, over 900 in nearly all. With 1 in 1,000 and 1 in 10,000 the curves rise later](./figures/tail.svg)
*Figure 16: What's rare for one server is normal for a search over many. Computed by building.py, the formula is 1 - (1 - p)ⁿ.*

```text
$ python3 building.py slow
asked     1 in 100 slow   1 in 1,000   1 in 10,000   1 in 100, asked twice
    1          1.0%          0.1%          0.0%          0.0%
   10          9.6%          1.0%          0.1%          0.1%
  100         63.4%          9.5%          1.0%          1.0%
  900        100.0%         59.4%          8.6%          8.6%
 2000        100.0%         86.5%         18.1%         18.1%
```

- **Read the row for 100.** To make only 1 search in 100 slow, just 1 answer in 10,000 may be slow. No operating system on a shared machine keeps that promise.
- **Read the last column.** Asking twice turns 1 in 100 into 1 in 10,000, *if* the two replicas are slow independently of each other. The next topic shows when they aren't.
- **Measured at Google**: in a real service a single leaf had a p99 of 10 ms. For all leaves of a request together it was 140 ms. Without waiting for the last 5 % of the leaves it was 70 ms [[2]](#r2).
- **More servers per search aren't free.** Cutting the index into 900 parts instead of 100 makes each part faster and the slowest answer more certain.

How percentiles of single calls add up is the subject of [Tail Latency](../../../reliability-performance/performance-laws/tail-latency/README.md).

Sources: [[2]](#r2)

<a id="tl-16"></a>
## `TL-16` Hedged Requests
<!-- Slowest Answer |  | What the second question costs, and when it makes everything worse -->
Ludo's second call has a name: **hedged request**, from hedging a bet. The rule is two lines long. Wait until the time within which 95 % of the answers normally arrive. Then ask a replica, take the first answer, and withdraw the other question.

The delay decides about the cost. At the p95 only 5 questions in 100 are asked twice. At a delay of 0 all of them are, and the building does double the work. In Google's test, 1,000 values were read from 100 servers. A second question after 10 ms lowered the p99.9 from 1,800 to 74 ms, for 2 % more requests [[2]](#r2).

Don't expect the same table from our model. Its slow answers are all 100 ms late and come once in 100, and the ones in Google's test had another distribution.

In the program of this page, the second question lowers the p95 from 110 to about 20 ms. But about 1 search in 100 stays slow, the one in which both replicas of one leaf are slow, so the p99.9 stays above 100 ms. The exact share is 1 - 0.9999¹⁰⁰ = 0.995 %. The p99 of this service would lie right on that edge and jump between 20 and 104 ms from one measurement to the next. **Don't steer by a percentile that sits on an edge.** Look at the share of slow answers.

| It makes things worse when | Why | Instead |
|---|---|---|
| all servers are slow because there's too much work | the second question adds work to servers that are already full | refuse or shorten work, at most 5 % of questions may be second ones |
| both replicas do the same background work at the same minute | they're slow together, the bet is lost twice | separate their times, ask a replica in another rack |
| the question changes something, such as a payment | it may be done twice | a number that marks both as the same, see [Hedged Requests](../../../reliability-performance/resilience-patterns/hedged-requests/README.md) |
| the slowness lies in the question itself | an expensive question is expensive for every replica | split it, or limit its time |

- **The delay has to follow the service.** A fixed 10 ms is right until the p95 is 12 ms. Then more and more questions are sent twice, and the load makes the p95 rise further. That's why the limit of 5 % belongs in the code next to the delay.
- **Another way out is to stop early.** A search may leave out the last 2 of 100 parts and show nearly the same hits. A bank balance may not.

Sources: [[2]](#r2)

<a id="fr-17"></a>
## `FR-17` A Year of Failures
<!-- Failure as Routine | What breaks how often | How many servers, disks and switches die on an ordinary day -->
950 of 40,000 bees a day is a lot. Servers live much longer, and there are more things in a building that can die.

```text
$ python3 building.py failures
part            in WSC-1   a year     fail   one every
server            56,000     5.0%    2,800       3.1 h
hard disk        100,000     1.3%    1,300       6.7 h
rack switch        1,400     3.9%       55     160.4 h
in repair, 2 days each: 15 servers
copy 24 TB: 26.7 h to one disk, 16 min to 1,000 disks
```

By hand: 56,000 x 5 % = 2,800 crashes a year, / 365 = 7.7 a day. A year has 8,760 hours, so 8,760 / 2,800 = one every 3.1 hours. Together with the disks, something breaks about every two hours.

- **5 % is good.** The authors of the book give more than 1,000 % for Google's machines of 1999, which is ten crashes per machine and year, 60 % for 2009, and "comfortably below" 5 % for mature servers today [[1]](#r1). The number of the page is the upper end.
- **It doesn't make single servers matter.** Even at 1 % WSC-1 would have a crash every 16 hours. The software for it has to exist anyway.
- **Averages hide the days that hurt.** In build step 1 the worst day of a year has 19 crashes, by pure chance. Real failures also come in groups: in a study of Google's storage systems, 37 % of the failures were part of a burst that hit at least two machines [[15]](#r15).
- **What breaks isn't what stops a service.** That's the subject of [FR-21](#fr-21).

A famous list by Jeff Dean of Google shows the first year of a new cluster around 2009: about 1,000 crashed machines, thousands of failed disks, 20 racks that suddenly disappear, and on average half a case of overheating, where most machines have to be switched off in less than five minutes [[22]](#r22). Two real cases of this level are that half case.

Sources: [[1]](#r1)[[15]](#r15)[[22]](#r22)

<a id="fr-18"></a>
## `FR-18` Drive Stats Record
<!-- Failure as Routine |  | How the failure rate of a disk is counted, from the line in the file to 1.30 % -->
Ludo counted dead bees with a sum. The company Backblaze counts dead disks with a file. Every day it writes one line for each of its disks, and it publishes them all. The columns are real, the values of this line are invented:

```csv
date,serial_number,model,capacity_bytes,failure,datacenter,cluster_id,vault_id,pod_id,pod_slot_num,is_legacy_format,smart_1_normalized,smart_1_raw,...
2026-09-14,EXAMPLE01,WDC WUH722626ALE6L4,26000000000000,0,iad1,10,1402,7,33,0,100,0,...
```

| Field | Means |
|---|---|
| `failure` | 0 on every ordinary day. 1 on the last day of a disk that failed |
| `datacenter`, `vault_id`, `pod_id`, `pod_slot_num` | where the disk is: building, group of 20 storage servers, server in the group, slot |
| `smart_...` | what the disk reports about itself, for example read errors |

So there's no field "age" and no field "rate". Both are counted: **one line is one drive day**. In the third quarter of 2026 there were 32,898,129 lines that counted, and 1,170 of them had a 1 [[3]](#r3).

1,170 / 32,898,129 x 365 = 0.0130 = **1.30 % a year**. This is the **annualized failure rate** (AFR).

- **Count days, not disks.** A model with 7,219 disks and 18 failures looks like 0.25 %. But these disks were only 90 days in the count on average. With 648,002 drive days it's 18 / 648,002 x 365 = 1.01 % [[3]](#r3).
- **The mean mixes young and old.** In the same report the models lie between 0 and several percent, and old ones fail more often than new ones. Take the rate of your model and age, where there is one.
- **In 100,000 disks that's 1,300 a year**, 3.6 every day. Somebody walks through the hall with a box of disks, on an ordinary Tuesday.

Sources: [[3]](#r3)[[4]](#r4)

<a id="fr-19"></a>
## `FR-19` Replica Placement & Rebuild
<!-- Failure as Routine |  | What a dead rack costs, and why many disks heal faster than one -->
If Greta and Tomas live in the same house, two notebooks are one. Build step 3 stores 10,000 files with three copies each in 250 racks, and lets one rack die. The means over all 250 racks:

```text
$ python3 step3.py
                 mean over all 250 racks, one rack dies:
copies are       0 copies left   1 left   2 left
packed               40.00         0.00      0.0
random                0.00         0.48    119.0
spread                0.00         0.00    120.0
```

- **Packed**: 40 files lose all copies at once, because 10,000 files / 250 racks = 40 per rack. Until the switch is replaced nobody can read them.
- **Random** is nearly as good as the rule, for one rack. But look at "1 left". With 250 racks of which 3.9 % lose their switch in a year, there are about 10 such events, and each leaves about half a file with a single copy.
- **Spread**: never fewer than two copies left. The rule costs nothing but the way through the rack's narrow door.
- **All three lose the same amount of data on that rack**, about 120 copies. Placement doesn't lower the number of losses. It decides whom they hit.

**Healing.** After a loss the missing copies have to be written again, before the next ones die. One new disk with 24 TB is full after 24 x 10¹² / 250 x 10⁶ bytes per second = 96,000 s = 26.7 hours. If the pieces of the dead disk lie on 1,000 others, each reads a little and writes a little at 25 MB/s, and it takes 960 s = 16 minutes. The dead bee isn't replaced by one bee. The whole hive does a little more.

- **This is why files are cut into pieces and scattered** over the building, although a file on one disk would be simpler.
- **Not too fast.** Many "dead" machines are back soon: in Google's study fewer than 10 % of the outages of a storage machine lasted longer than 15 minutes, so its system waited 15 minutes before it copied [[15]](#r15). If a rack switch restarts, copying 40 servers would be work for nothing.

Sources: [[15]](#r15)

<a id="fr-20"></a>
## `FR-20` Corrupt Execution Errors
<!-- Failure as Routine |  | Processor cores that work, answer quickly, and now and then compute wrongly -->
A bee that comes home tells the others by a dance where the flowers are. Imagine one that's healthy and quick, and dances in the wrong direction. The dead bee costs one bee. This one costs a whole flight.

Some processor cores are like that. They don't crash. They return a wrong result, for certain inputs, on one core of many, and nothing in the machine notices. Google calls them "mercurial cores" and sees a few of them per several thousand machines [[13]](#r13). In 56,000 servers that would be dozens (**calc**: at 3 per 5,000 it's 34).

- **Why a small company never sees it.** With 40 servers, the chance to own one is 40 x 3 / 5,000 = 2.4 %. It would be a strange bug that nobody can repeat.
- **An example from the paper**: a core that encrypted wrongly, and decrypted with the same mistake. On that core everything looked right. On every other core the text was garbage [[13]](#r13).

| Defense | Finds | Doesn't find |
|---|---|---|
| test programs on every core, again and again | cores that fail with the values of the test | a core that fails only with other values |
| a checksum, made by the writer and checked by the last reader | data that changed on the way | a result that was wrong before the checksum was made |
| compute twice on two servers and compare | nearly every wrong result | costs twice the work, so it's for the few results that matter most |

A core that's caught is taken out of service. The rest of its server may go on working. More on the causes in [Silent Data Corruption](../../../hardware-silicon/server-design/silent-data-corruption/README.md).

Sources: [[13]](#r13)

<a id="fr-21"></a>
## `FR-21` Correlated Software Failure
<!-- Failure as Routine |  | The mistake that reaches all copies at once, in every rack -->
Bees that die one by one don't hurt the hive. A poison that every forager brings home does. In a building, that poison is most often a change to the software.

The daily eight crashes stop nothing, because the software was built for them. So what's left are the failures it wasn't built for. In Google's own reports about outages from 2010 to 2017, 68 % were triggered by a new configuration or a new version of a program [[1]](#r1). Three copies in three racks don't help: all three get the same new version.

| Failure | Why copies don't help | What helps |
|---|---|---|
| A bad version or configuration | it's sent to all of them | **stages**: one server, one rack, one cluster, one region, with a wait and an automatic stop between them |
| A **query of death**, one question that makes a leaf crash | the front server sends it to 100 leaves, and the second question brings it to the replicas as well | a **canary request**: ask one or two leaves first, the others only after a good answer [[2]](#r2). And a list of the questions that made servers crash, so that they're never sent again [[1]](#r1) |
| A wrong wish | the scheduler carries it out perfectly | a limit for how much one change may remove at once. Borg limits how many tasks of a job may be down at the same time [[6]](#r6) |

- **The canary request has a price.** It adds the time of one leaf to each search, here 4 to 10 ms. In 1 search of 100 the canary itself is the slow one, and then it's 100 ms more. Google's paper calls the addition small and used it for every request of its large services [[2]](#r2). The book speaks of twice the time [[1]](#r1). What it buys: a bad question crashes one server and not thousands.
- **Retrying makes it worse.** A question that has crashed three servers shouldn't get a fourth.

Sources: [[1]](#r1)[[2]](#r2)[[6]](#r6)

<a id="sc-22"></a>
## `SC-22` Job Declaration
<!-- Scheduling | One scheduler, 10,000 machines | What a wish looks like in bytes, and what each line of it prevents -->
In Level 2 the wish was one sentence. This is the same sentence for Kubernetes, as a complete file:

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: search-leaf
spec:
  replicas: 100
  selector:
    matchLabels: {app: search-leaf}
  template:
    metadata:
      labels: {app: search-leaf}
    spec:
      priorityClassName: serving
      affinity:
        podAntiAffinity:
          requiredDuringSchedulingIgnoredDuringExecution:
            - topologyKey: example.com/rack
              labelSelector:
                matchLabels: {app: search-leaf}
      containers:
        - name: leaf
          image: registry.example/search-leaf:2026-12-01
          resources:
            requests: {cpu: "4", memory: 32Gi}
            limits: {memory: 32Gi}
```

| Line | What it says | Without it |
|---|---|---|
| `replicas: 100` | 100 tasks must run, now and always | nobody replaces a dead one |
| `requests` | the scheduler reserves this much | it can't count, and puts too many on one server |
| `limits: memory` | a task that takes more is ended | it takes the memory of its neighbors |
| `priorityClassName` | who has to go if it gets tight. The class must exist first | the statistics can push out the search |
| `podAntiAffinity`, `required...` | never start a task where one with the label `app: search-leaf` already runs | 40 of 100 could be in one rack |
| `topologyKey` | what "where" means: servers with the same value of this label are one rack | "where" would have no size |

- **The accidents with this file.** `example.com/rack` is a label that the operator of the cluster has to put on every server. If some don't have it, the rule does something else than you meant [[25]](#r25). And with 99 racks, the hundredth task waits forever. An update that starts new tasks before it stops the old ones needs even more racks.
- **The softer wish** is "spread evenly": `topologySpreadConstraints` with `maxSkew: 1` lets the numbers in two racks differ by one, so with 40 racks there are 2 or 3 in each. It works with any number of racks. It's also the one for large clusters: Kubernetes doesn't recommend the strict rule above for more than several hundred servers, because checking it slows down the scheduler [[25]](#r25). After a rack was gone and came back, the tasks aren't spread again by themselves [[19]](#r19).
- **In Borg the same things have other names.** A cluster is a *cell*, its configuration files are written in a language called BCL, and each task has an address of its own: `50.jfoo.ubar.cc.borg.google.com` is task 50 of job `jfoo` of user `ubar` in cell `cc` [[6]](#r6).

Sources: [[6]](#r6)[[19]](#r19)[[25]](#r25)

<a id="sc-23"></a>
## `SC-23` Feasibility & Scoring
<!-- Scheduling |  | How a scheduler chooses among 10,000 servers without looking at all of them -->
A bee that looks for work takes the first cell that needs it. It doesn't compare all of them. Large schedulers do the same with a little more care.

**Feasibility** asks where the task could run, **scoring** which of these places is best. Borg looks at the servers in a random order until it has found enough that fit, and scores only those [[6]](#r6). Our `place()` in build step 2 does the same: 20 that fit, then the fullest.

| Score prefers | Good | Bad |
|---|---|---|
| the emptiest server | room for sudden load everywhere | no server is left for a large task |
| the fullest that still fits | whole servers stay free | a small mistake in the wish hurts the neighbors at once |
| the one where the least gets stranded | about 3 to 5 % better packed than the fullest, in Google's comparison | needs a formula that knows all resources |

- **The size of one scheduler.** Google's median cell had about 10,000 machines, and a single active master managed it. When it fails, another replica takes over, typically within 10 seconds, sometimes after a minute [[6]](#r6). The tasks go on running meanwhile. Here the hive is no help as a picture: no bee gives out the work, so none has to be replaced.
- **One wrong idea of the master is worse than a dead one.** If the network fails between the master and 5,000 servers, it looks as if 5,000 servers had crashed. Borg can't tell the difference, so it limits how fast it starts tasks again from servers that became unreachable [[6]](#r6).

Sources: [[6]](#r6)

<a id="sc-24"></a>
## `SC-24` Stranded Resources
<!-- Scheduling |  | How 24 free cores can be worth nothing -->
A frame that's full of honey has no room for eggs, even if the bees that could care for them sit next to it. In a server, cores without memory are worth nothing, and memory without cores neither.

![Three servers with a bar for cores and one for memory. Four tasks with many cores fill the cores and a quarter of the memory. Four tasks with much memory do the opposite. Three of each fill both to 94 percent](./figures/stranded.svg)
*Figure 17: What's white in the picture is bought, powered and can't be used. Mixing two kinds of tasks fills both bars.*

```text
$ python3 building.py spare
a server with 32 cores and 256 GiB     cores   memory used
4 of (8 cores, 16 GiB)                  100%           25%
4 of (2 cores, 64 GiB)                   25%          100%
3 of each                                94%           94%
```

By hand for the first server: 4 x 8 = 32 cores, all taken. 4 x 16 = 64 of 256 GiB, so 192 GiB are stranded. If half of WSC-1 looked like that, 28,000 x 192 GiB = 5.1 PiB of memory would be bought for nothing.

- **The cure is a mix**, and a mix needs one large cluster with many kinds of work. That's a second reason, next to idle hours, why separate clusters per team are expensive.
- **Another cure is to take the disk out of the server.** Storage stands in racks of its own and is reached over the network. Disks are slow enough for that: about 8 ms for a random read, against 0.1 ms for the way. For memory the same way would be 1,000 times slower than the 100 ns of a local access.

Sources: [[6]](#r6)

<a id="sc-25"></a>
## `SC-25` Reclaimed Resources
<!-- Scheduling |  | How a server sells the same core twice, and who pays when both want it -->
Everybody who writes a wish adds something, to be safe. The task asks for 4 cores and uses 1.5. The scheduler sees 4 taken cores, and 2.5 of them do nothing.

Borg watches what a task really uses, keeps a safe distance above it, and lends the rest to work that can wait. In a median cell about 20 % of the work ran in such **reclaimed** resources [[6]](#r6). In a later study of eight cells, more was promised than the machines had, both in processor time and in memory [[7]](#r7).

| Resource | If both want it | So |
|---|---|---|
| Processor time | the unimportant task gets less, nothing is lost | lend much of it |
| Memory | it can't be made slower. One of the two must be ended | lend carefully, only to tasks that may die |
| Shared cache, memory bandwidth | nobody asked, both get slower | measure, and separate those who disturb each other |

- **The last row is where the slow answers of leaf 62 can come from.** The search has its 4 cores for itself, and still the neighbor empties its cache.
- **A few jobs are nearly everything.** In the same later study the top 1 % of the jobs used more than 99 % of the resources [[7]](#r7). A better place for one of these is worth more than a perfect place for thousands of small ones.

Sources: [[6]](#r6)[[7]](#r7)

<a id="sc-26"></a>
## `SC-26` Data Center Tax
<!-- Scheduling |  | The quarter of all work that no program asked for -->
Before a bee can put down nectar, it's handed from mouth to mouth. In a building, each piece of data is packed, compressed, copied, checked and unpacked, at every step from server to server.

Google measured what the processors of its fleet do, over three years and more than 20,000 machines, by looking at a few of them for a moment again and again. Between 22 and 27 % of all cycles went into the same six things: packing messages, calls to other servers, copying memory, reserving memory, compressing and hashing [[8]](#r8).

- **Why it's worth knowing**: no team sees it. In each program it's a few percent, spread over libraries. Only the building sees that it's a quarter.
- **What a repair is worth.** If a library that takes 4 % of all cycles becomes a quarter faster, that's 1 % of WSC-1, about 560 servers with $4.5 million of purchase price. A single engineer can do that.
- **It doesn't go away.** The authors of the book say that the share has been surprisingly stable, because everything that's saved is used by more calls [[1]](#r1).

Sources: [[1]](#r1)[[8]](#r8)

<a id="pw-27"></a>
## `PW-27` Server Power at Partial Load
<!-- Power & Heat | Watts in, degrees out | Why half-empty servers waste more than full ones -->
A resting bee needs little. A resting server doesn't. This is the measured power of a server with two processors of 192 cores each, from the public list of the SPECpower benchmark (Dell R7725, September 2024) [[10]](#r10).

![Measured power of a server against its load. Idle it needs 16 percent of its full power, at 30 percent load 51 percent. A straight orange line shows the ideal](./figures/power.svg)
*Figure 18: At 30 % load the server takes half of its power. The gap to the straight line is paid for nothing. The band is where Google's servers spent most of their time in 2024. Drawn from the SPEC report [[10]](#r10) by building.py.*

```text
$ python3 building.py power
load   watts   share of full power   work per watt
  0%     138            16%                 0%
 10%     297            34%                29%
 20%     367            43%                47%
 30%     438            51%                59%
 40%     515            60%                67%
 50%     593            69%                73%
 60%     661            77%                78%
 70%     710            82%                85%
 80%     771            90%                89%
 90%     812            94%                95%
100%     861           100%               100%
ten at 10 %: 2,970 W. One at 100 %, nine idle: 2,103 W
never above 72 %: 1.39 times the servers = 77,778
```

- **Read the row 30 %.** 438 of 861 W is 51 % of the power for 30 % of the work. Per watt it does 59 % of what it could.
- **Ten servers at 10 % are worse than one at 100 %.** 2,970 W against 2,103 W, although the other nine stay on and do nothing. If the nine could sleep it would be 861 W. They rarely can: they hold data that somebody may want at any moment.
- **This server was tuned for the test.** The book says that ordinary ones often take 25 to 30 % when idle, not 16 [[1]](#r1).
- **Making servers proportional** was a demand of two Google engineers in 2007 [[9]](#r9). Idle servers took about half of their full power then.

Sources: [[1]](#r1)[[9]](#r9)[[10]](#r10)

<a id="pw-28"></a>
## `PW-28` Power Oversubscription & Capping
<!-- Power & Heat |  | Why more servers hang on a transformer than it can feed -->
All 40,000 bees never fan at the same time. All servers never run at full power at the same time either, and the building was paid per watt.

In a study of Google's clusters over six months, a single rack came as close as 93 % to the sum of its servers' peaks. A cluster of about 5,000 servers never went above 72 % [[1]](#r1)[[11]](#r11). The more servers, the less their peaks meet. If the 72 % held for WSC-1, 1 / 0.72 = 1.39 times as many servers could stand behind the same transformers: 77,778 instead of 56,000. They'd save the construction of a building for 10.9 MW, $131 million at $12 per watt.

It's a bet again, so it needs a brake for the day when it's lost. That brake is **power capping**:

| Step | At Google [[1]](#r1) |
|---|---|
| Measure | meters at the power feeds are read every second |
| Decide | above a threshold, the control program tells the servers of this part of the building |
| Brake | unimportant tasks are stopped with the signal `SIGSTOP`. The important ones go on |
| Release | when the power has fallen, `SIGCONT` lets them continue, step by step, so that the power doesn't jump up again |

- **How much time is there?** A transformer that carries 10 % too much only gets warmer. A generator that's overloaded by 10 % switches itself off within seconds [[1]](#r1). So the brake has to be faster when the building runs on diesel.
- **Does it happen?** Facebook reported that its system, Dynamo, prevented 18 possible outages in six months, and that one data center could use 8 % more of its power [[12]](#r12).
- **WSC-1 doesn't do it.** Its 28 MW are simply 56,000 times 500 W, the careful way. The table of costs would look better with the bet.

Sources: [[1]](#r1)[[11]](#r11)[[12]](#r12)

<a id="pw-29"></a>
## `PW-29` Minutes Without Cooling
<!-- Power & Heat |  | How long a hall has after the chillers stop, computed -->
How long do the bees have until the young ones die? For the hall this can be computed. 28 MW of heat are 28 million joules every second, and they have to go somewhere.

```text
$ python3 building.py heat
to warm by one degree: air 30 MJ, racks 700 MJ, water 419 MJ, all 1,149 MJ
28 MW: air alone 0.93 degrees a second, all together 1.46 a minute
from 25 to 40 degrees: 16 s with air alone, 10.3 min with all
```

If only the air took the heat, the hall would go from 25 to 40 °C in 16 seconds. The racks and the water in the pipes take most of it, so it's about ten minutes. That's the best case, in which steel and water follow the air at once. In reality the air runs ahead. The 10.3 minutes depend on values that were set for this page. Without the 100 tonnes of water it would be 6.5 minutes, with 200 tonnes 14.0. The book gives 5 to 15 minutes until the machines have to be switched off, because most of them can't stand air above 40 °C at their inlet [[1]](#r1).

![Temperature in the hall after the cooling stops. Without help 40 degrees after 10.3 minutes. A restart from minute 3 turns the curve, from minute 6 it comes too late, unless 60 percent of the servers were switched off at 28 degrees](./figures/heat.svg)
*Figure 19: A restart that begins three minutes later loses the hall, because warm water keeps the chillers from starting. Less heat gives the time back. Computed by build/step5.py.*

- **The chillers have a lock.** A chiller protects itself: if the water is too warm, it doesn't start. In our model that's at 33 °C. So the time that counts isn't when the servers get into danger, it's when the *cooling* does. That's earlier.
- **The cheapest help is less heat.** That's the beard of bees. A server that's off needs no cooling. Tasks that can wait are the first to go.
- **Shedding alone only buys time.** With 40 % of the heat left and no chiller at all, it's 40 °C after 22.5 minutes instead of 10.3.
- **Batteries don't help.** They keep the *servers* running, and so they keep the heat coming. If the chillers stand still while the diesel engines start, the hall gets warmer for that time. So the cooling needs the diesel engines as well, and sometimes batteries of its own [[1]](#r1).

Sources: [[1]](#r1)

<a id="pw-30"></a>
## `PW-30` Accelerator Racks
<!-- Power & Heat |  | What happens to a hall for 20 kW when racks for 100 come -->
Imagine a frame with bees that are each as hot as a candle. Air through the door won't be enough.

Racks with chips for machine learning take 50 to 200 kW, ordinary ones 10 to 30 [[1]](#r1). The hall of WSC-1 has 28 MW and 1,400 places. With racks of 130 kW the power is used up after 28,000 / 130 = 215 racks. 85 % of the places stay empty, and the few that are used are too hot for air.

| The hall of WSC-1 with | Racks | Places used | Cooled by |
|---|---:|---:|---|
| ordinary racks of 20 kW | 1,400 | 100 % | air |
| accelerator racks of 130 kW | 215 | 15 % | water on the chip |

- **Water goes to the chip.** It carries the heat of one watt with far less volume than air, over a metal plate on the chip. So pipes come into racks that had only cables.
- **All of them work in step.** Thousands of chips compute one step of the training together, then wait for the slowest together. Their power goes up and down in unison, so the bet of the last topic doesn't work: here the peaks do meet.
- **A dead one stops all.** In search, the others go on. In training, the whole job goes back to its last saved state. For these jobs the building isn't a hive. It's a rowing boat.

[Rack Power & Cooling](../../../hardware-silicon/server-design/rack-power-cooling/README.md) has the details of the rack.

Sources: [[1]](#r1)

<a id="nt-31"></a>
## `NT-31` Fabric in Numbers
<!-- Network | From rack to rack | How many switches and how much glass connect 1,400 racks -->
A hive has one door. If a building had one switch in the middle through which everything goes, that switch would have to carry 2,240,000 Gbit/s. There's no such box. So many small ones share the work, in three layers.

```text
$ python3 building.py network
rack: 4,000 Gbit/s to its servers, 1,600 Gbit/s to the building, 2.5 to 1
if all send out of the rack: 40 Gbit/s per server
switches: 1,400 in racks + 176 in the middle + 128 at the top = 1,704
links between switches: 5,600 + 5,632 = 11,232, at 100 m each 1,123 km
half of the building to the other half: 1.13 Pbit/s
...
```

By hand: 1,400 racks x 4 cables = 5,600 to the middle layer. A switch with 64 ports gives 32 to racks and 32 upwards, so 32 racks with 4 switches form a block. 1,400 / 32 = 44 blocks, 176 switches. The top layer has 4 groups of 32.

- **No switch is important.** If one of the 128 at the top fails, 1/128 of the bandwidth between the blocks is gone. That's why cheap switches are enough.
- **The first one of this kind at Google** that carried real traffic is listed for 2006, and it stood beside the old design at first. A version of 2005 never went into service. The old design had four very large switches in the middle, which limited a cluster to 2 Tbit/s. In 2012 the generation called Jupiter reached 1.3 Pbit/s [[20]](#r20). WSC-1 has 1.13 Pbit/s between its two halves.
- **The cables are a project of their own.** 1,123 km of fiber have to be laid, labeled and found again. Google bundled them and reported about 40 % lower cost per meter of fiber for one generation [[20]](#r20).

[Spine-Leaf Topology](../../../networking/routing/spine-leaf-topology/README.md) explains how the paths are chosen.

Sources: [[20]](#r20)

<a id="rc-32"></a>
## `RC-32` Google London, July 19, 2022
<!-- Real Cases | Three days on which a building wasn't enough | How a data center was switched off to save its machines -->
**What people saw.** July 19, 2022 was the first day on which more than 40 °C were measured in the United Kingdom [[21]](#r21). In the afternoon, virtual machines and services of customers disappeared from one zone of Google's London region. Some came back only on the next day [[16]](#r16).

![Times of July 19 and 20, 2022. 06:33 alarm, until 12:35 internal traffic avoids all three zones by mistake, 08:06 first machines ended, 10:07 the data center is switched off, 14:13 cooling repaired, 20:18 most machines back, next day 04:28 services restored, 21:20 all done](./figures/london.svg)
*Figure 20: Three and a half hours lie between the alarm and the decision, two minutes between the decision and the switch. The way back took longer than the repair. Times are US/Pacific as in the report, London is 8 hours ahead.*

**What happened inside.** Several cooling systems that should have replaced each other failed at the same time, in what the report calls extraordinarily high outside temperatures. First heat was taken away: at 08:06 US/Pacific, 16:06 in London, the system for virtual machines ended 42 % of the region's *preemptible* machines, a cheap kind that customers rent knowing that it can be taken away at any time. That also made room in the two other zones for those who had to move. It wasn't enough. At 10:05 the engineers decided to switch off the servers in that data center, to prevent a longer outage and more damage.

**A second mistake made it larger.** At the start, internal traffic was steered away from all three zones of the region by mistake, and not just from the hot one. Storage services that were built to survive the loss of a zone couldn't reach any copy of some objects. That ended at 12:35, when the routing was corrected.

**The causes** that the report names: redundant cooling that failed together, combined with the heat, and for the regional services the wrong routing. Why each of the systems failed isn't in it. A detailed analysis was announced.

**What was announced.** Repair and test the automatic switch to other zones, which had failed for some services. Find ways to lower the heat in one data center step by step, so that switching off everything is needed less often. Check the cooling in all data centers.

**The rule** that would have helped is in [PW-29](#pw-29): the first defense against heat is less heat, and it has to be possible in small steps. And two cooling systems that suffer from the same hot air are one failure domain, not two. For the routing it's [FR-21](#fr-21): three copies don't help against one wrong command for all three zones.

In the language of the scene: the beard came, and it came late, so the whole hive had to stop working.

Sources: [[16]](#r16)[[21]](#r21)

<a id="rc-33"></a>
## `RC-33` Azure Australia East, August 30, 2023
<!-- Real Cases |  | How a lightning strike 18 miles away stopped two halls -->
**What people saw.** From about 10:30 UTC, services in one of three zones of Microsoft's region near Sydney failed. Most were back at 22:40, the last ones on September 3 [[17]](#r17).

![Times of August 30, 2023 in UTC. 08:41 chillers stop, 09:09 to 09:42 manual restarts, 09:45 the last five refuse, 10:30 first machines switch themselves off, 11:34 the rest is switched off, 12:12 chillers start, 13:30 normal temperature, 15:10 power back, 22:40 most services work](./figures/sydney.svg)
*Figure 21: After 64 minutes the chillers were lost, and only 45 minutes later the first servers switched themselves off. The clock of the chillers runs out first.*

**What happened inside.** Lightning hit electrical equipment about 18 miles away, and the voltage dipped for a moment. That was at 08:41 UTC, 18:41 in Sydney. Chillers of several data centers stopped, and 13 of them didn't restart by themselves. The team went to the roofs and restarted them one after the other, from one data center to the next. When it reached the last five at 09:45, 64 minutes after the dip, the water in the pipes was already too warm. A chiller that gets such water refuses to start, to protect itself.

These five belonged to the same two halls. The halls needed four running chillers. They had seven, five in operation and two in reserve.

By hand: 7 - 5 = at most 2 chillers for halls that need 4.

**The way out** was strange and right: the team switched off everything in the two halls. Without heat the water cooled down, at 12:12 the chillers started, and at 13:30 the temperature was normal.

**The cause** that the report names: under the load of that time the chillers ran in a configuration in which a timing error in their control system kept them from restarting after the dip.

**What was changed.** The timing in the control system. And the order of the restarts: not one building after the other, but first in each hall as many as give it partial cooling. Microsoft judged that with this order the number of people on site would have been enough.

**The rule** is in [PW-29](#pw-29) and in build step 5: the clock that counts is the one of the chillers, not the one of the servers. A reserve of two doesn't help if one event takes five of seven.

In the language of the scene: the beekeeper ran from hive to hive with the water, and when he came to the last one, the bees were too hot to drink.

Sources: [[17]](#r17)

<a id="rc-34"></a>
## `RC-34` Meta's Core 59
<!-- Real Cases |  | How a power of 1.1 made files disappear -->
**What people saw.** In a database at Facebook, files were missing. No server had crashed, no error was in any log [[14]](#r14).

![A file with a valid size goes to two cores. Core 58 computes Int(1.1^53) = 156 and unpacks it. Core 59 computes 0, and the file is skipped without an error](./figures/core59.svg)
*Figure 22: The same instruction with the same input. One core says 156, the other says 0, and 0 means "nothing to do". The number of the good core is drawn as an example.*

**What happened inside.** A large job on Spark unpacked compressed files. Before each one it checked that the size isn't 0, and the size was computed with the power function. On one server, sometimes, the result was 0 for a file that wasn't empty. So the file was skipped, and the database missed it.

The engineers took the job apart until a single line was left. On core 59 of that machine, `Int(1.1^53)` was always 0. The right answer is 156, because 1.1⁵³ = 156.25. And `Int(1.1^52)` = 142 was right, on the same core.

**The cause** was a defect in that one core, for certain values only. The paper names several ways to such defects, from design and manufacturing to wear. The error reports of the processor don't catch them.

**What was changed.** Meta runs tests for silent errors across its fleet. When the paper was written they had run on hundreds of thousands of machines and had found hundreds of processors with such errors. Which model of processor this one was isn't in the paper.

**The rule** is in [FR-20](#fr-20): a result that matters is checked at the end of its way. Here a list of the files that went in, compared with the list of those that came out, would have shown the gap on the same day. It wouldn't have shown the cause.

In the language of the scene: one bee danced in the wrong direction, and the hive only noticed that there was less honey.

Sources: [[14]](#r14)

# Build your own
A building in Python: servers that die, a scheduler that moves their work, a rack that takes three copies with it, a question to 100 servers, and a hot hall.

<a id="by-35"></a>
## `BY-35` Five Steps
<!-- Build Your Own | A small warehouse | From a list of crashes to a hall that overheats -->
You need Python 3.9 or later, and nothing else. Make a new folder and save each program there under the name that stands in its command: `step1.py`, `step2.py` and so on. Open a terminal in that folder and type the line behind the `$`. Later steps use the earlier files by `import`, so all of them have to lie in the same folder. Where a program reads `sys.argv`, it takes the words that you type after its name.

**Step 1: servers die.** 56,000 servers, 5 % a year. The program doesn't ask every server every hour. It draws the time until the next crash anywhere: `expovariate(rate)` gives a random waiting time for events that come `rate` times per hour on average.

```python
"""Step 1: a building with 56,000 servers. When does the next one crash?"""
import random

SERVERS, YEARLY = 56_000, 0.05              # 5 of 100 servers crash in a year
HOURS = 365 * 24


def crashes(rng, servers=SERVERS, yearly=YEARLY):
    """The hours of one year at which some server crashes."""
    hour, found = 0.0, []
    while True:
        hour += rng.expovariate(servers * yearly / HOURS)      # time until the next crash
        if hour > HOURS:
            return found
        found.append(hour)


if __name__ == "__main__":
    year = crashes(random.Random(1))
    print("day 1:", "  ".join(f"{int(h):02d}:{int(h % 1 * 60):02d}" for h in year if h < 24))
    per_day = [0] * 365
    for h in year:
        per_day[int(h // 24)] += 1
    print(f"one year: {len(year):,} crashes, {len(year) / 365:.1f} a day, worst day {max(per_day)}")
    print(f"days without a crash: {per_day.count(0)}")
    print(f"one server alone: a crash every {1 / YEARLY:.0f} years")
```

```text
$ python3 step1.py
day 1: 00:27  06:20  10:50  11:46  13:54  15:46  19:04  23:56
one year: 2,789 crashes, 7.6 a day, worst day 19
days without a crash: 0
one server alone: a crash every 20 years
```

Not one day without a crash, although each server alone runs for 20 years on average. That's the whole reason for the next step.

**Step 2: the work survives.** One cluster of 10,000 servers runs 1,000 jobs with 40 tasks each, half of all cores. Each crash is a call of `crash()`, and each lost task gets a new place. After two days the server comes back, empty.

```python
"""Step 2: a scheduler that carries the work away from dead servers."""
import random
from step1 import crashes, HOURS

RACKS, PER_RACK, CORES = 250, 40, 32        # one cell: 10,000 servers


class Cell:
    def __init__(self, seed=1):
        self.rng = random.Random(seed)
        self.free = [CORES] * (RACKS * PER_RACK)     # free cores of each server
        self.up = [True] * len(self.free)
        self.tasks = {}                              # (job, number) -> (server, cores)
        self.on = [set() for _ in self.free]         # server -> its tasks

    def place(self, task, cores, avoid=()):
        """Look at 20 servers that fit, take the fullest. Racks in `avoid` are out."""
        fits = []
        for _ in range(100_000):
            s = self.rng.randrange(len(self.free))
            if (self.up[s] and self.free[s] >= cores and s // PER_RACK not in avoid
                    and all(job != task[0] for job, _ in self.on[s])):    # never two of one job
                fits.append(s)
                if len(fits) == 20:
                    break
        if not fits:
            return None
        s = min(fits, key=lambda x: self.free[x])
        self.free[s] -= cores
        self.tasks[task] = (s, cores)
        self.on[s].add(task)
        return s

    def crash(self, s):
        """The server is gone. Return the tasks that lost their place."""
        self.up[s] = False
        lost = [(t, self.tasks.pop(t)[1]) for t in sorted(self.on[s])]
        self.on[s].clear()
        self.free[s] = CORES
        return lost


if __name__ == "__main__":
    cell = Cell()
    for n in range(40_000):
        cell.place((n // 40, n % 40), 4)             # 1,000 jobs, 160,000 of 320,000 cores
    moved, broken, most = 0, [], 0
    for hour in crashes(random.Random(3), servers=RACKS * PER_RACK):
        while broken and broken[0][0] <= hour:       # repaired after two days
            cell.up[broken.pop(0)[1]] = True
        s = cell.rng.choice([i for i, up in enumerate(cell.up) if up])
        for task, cores in cell.crash(s):
            cell.place(task, cores)
            moved += 1
        broken.append((hour + 48, s))
        most = max(most, len(broken))
    print(f"tasks at the start: 40,000, tasks after one year: {len(cell.tasks):,}")
    print(f"tasks that were moved: {moved:,}")
    print(f"most servers in repair at once: {most} of {len(cell.up):,}")
    assert len(cell.tasks) == 40_000 and all(cell.up[s] for s, _ in cell.tasks.values())
```

```text
$ python3 step2.py
tasks at the start: 40,000, tasks after one year: 40,000
tasks that were moved: 1,924
most servers in repair at once: 8 of 10,000
```

The 40,000 tasks of the start still run after a year, and about 2,000 of them had to move. The last line of the program checks that none of them stands on a dead server.

**Break it, step 3: a rack dies.** Until now the servers died one by one. Now each file gets three copies, and then a switch fails.

```python
"""Step 3: every file has three copies. Then the switch of one rack dies."""
import sys
from step2 import Cell, PER_RACK, RACKS

FILES = 10_000


def store(how):
    """Place 10,000 files with three copies each: packed, random or spread."""
    cell, racks_of = Cell(seed=5), []
    for f in range(FILES):
        racks = []
        for copy in range(3):
            if how == "packed" and racks:            # as near as possible: same rack
                avoid = set(range(RACKS)) - {racks[0]}
            else:
                avoid = set(racks) if how == "spread" else ()
            racks.append(cell.place((f, copy), 1, avoid) // PER_RACK)
        racks_of.append(racks)
    return racks_of


if __name__ == "__main__":
    print("                 mean over all 250 racks, one rack dies:")
    print("copies are       0 copies left   1 left   2 left")
    for how in sys.argv[1:] or ["packed", "random", "spread"]:
        racks_of = store(how)
        left = [0, 0, 0, 0]
        for dead in range(RACKS):
            for racks in racks_of:
                left[3 - racks.count(dead)] += 1
        zero, one, two = (n / RACKS for n in left[:3])
        print(f"{how:<10}{zero:>16.2f}{one:>13.2f}{two:>9.1f}")
        assert how != "spread" or zero == one == 0
```

```text
$ python3 step3.py spread
                 mean over all 250 racks, one rack dies:
copies are       0 copies left   1 left   2 left
spread                0.00         0.00    120.0
```

```text
$ python3 step3.py packed
                 mean over all 250 racks, one rack dies:
copies are       0 copies left   1 left   2 left
packed               40.00         0.00      0.0
```

`packed` is the failure: 40 files are gone. 10,000 files over 250 racks are 40 per rack, and all three copies of each lay in there. [FR-19](#fr-19) compares it with random places.

**Step 4: ask 100 servers.** A leaf needs 4 to 10 ms, and in 1 of 100 cases 100 ms more. `patience` is the wait before the second question: a minute for Ludo, 9.8 ms here.

```python
"""Step 4: one search asks 100 servers and waits for the last. Then: ask twice."""
import random
import sys

SLOW = 0.01                                  # 1 answer in 100 is slow


def answer(rng):
    """One server answers: 4 to 10 ms, and now and then 100 ms more."""
    return 4 + 6 * rng.random() + (100 if rng.random() < SLOW else 0)


def search(rng, leaves, patience=None):
    """Time until the last answer is there, and the number of questions sent."""
    last, sent = 0.0, leaves
    for _ in range(leaves):
        t = answer(rng)
        if patience is not None and t > patience:
            t = min(t, patience + answer(rng))       # ask the copy, take the first answer
            sent += 1
        last = max(last, t)
    return last, sent


def p(values, share):
    return sorted(values)[int(len(values) * share)]


if __name__ == "__main__":
    rng = random.Random(11)
    p95 = p([answer(rng) for _ in range(100_000)], 0.95)
    print(f"one server: 95 of 100 answers within {p95:.1f} ms")
    print("servers  second question    p50    p95   p99.9   over 100 ms   questions")
    for leaves in [int(a) for a in sys.argv[1:]] or [1, 100]:
        for patience in (None, p95):
            runs = [search(rng, leaves, patience) for _ in range(10_000)]
            times = [t for t, _ in runs]
            slow = sum(t > 100 for t in times) / len(times)
            extra = sum(s for _, s in runs) / len(runs) / leaves - 1
            print(f"{leaves:>7}  {'after ' + format(p95, '.1f') + ' ms' if patience else 'never':<15}"
                  f"{p(times, .5):>7.1f}{p(times, .95):>7.1f}{p(times, .999):>8.1f}{slow:>14.1%}{extra:>+12.1%}")
            q = SLOW if patience is None else SLOW ** 2
            assert abs(slow - (1 - (1 - q) ** leaves)) < 0.02      # the formula agrees
```

```text
$ python3 step4.py
one server: 95 of 100 answers within 9.8 ms
servers  second question    p50    p95   p99.9   over 100 ms   questions
      1  never              7.0    9.7   109.5          1.1%       +0.0%
      1  after 9.8 ms       7.1    9.7    19.4          0.0%       +4.8%
    100  never            105.8  109.7   110.0         63.0%       +0.0%
    100  after 9.8 ms      15.7   19.5   109.2          1.1%       +5.1%
```

Read it from top to bottom. The p50 is the time of the middle search, the p95 the time that 95 of 100 stay below. Alone, 1 answer in 100 is slow. Over 100 servers 63 of 100 searches are. The second question brings it back to about 1 in 100, for 5 % more questions. In the last row 95 of 100 searches are done after about 20 ms, and the p99.9 is still above 100 ms, because two slow replicas for the same part do happen.

**Step 5: the cooling stops.** One number for the temperature, one line for the heat, and a chiller that refuses warm water.

```python
"""Step 5: the cooling stops. How long does the building have, and what saves it?"""
import sys

IT = 28.0                                    # MW of heat from the servers
AIR, STEEL, WATER = 30, 700, 419             # MJ that warm each of them by one degree
START, LIMIT, LOCK = 25.0, 40.0, 33.0        # degrees: normal, servers at risk, chillers refuse
CHILLER = 7.0                                # MW that one chiller carries away, 4 are needed


def run(first, shed_at=None, keep=1.0, every=1.0, show=False):
    """Minute by minute. One of 5 chillers is restarted `every` minutes from `first` on."""
    temp, on, course, off, shed = START, 0, [], None, False
    for tenth in range(600):                 # steps of 6 seconds, one hour in all
        minute = tenth / 10
        if minute >= first + on * every and on < 5 and temp < LOCK:
            on += 1
        shed = shed or (shed_at is not None and temp >= shed_at)     # they stay off
        heat = IT * (keep if shed else 1.0)
        if off is None and temp >= LIMIT:
            off = minute                     # emergency: everything is switched off
        if off is not None:
            heat = 0.0
        temp += (heat - on * CHILLER) * 6 / (AIR + STEEL + WATER)
        temp = max(temp, START)
        course.append((minute, temp, on))
    return off, max(t for _, t, _ in course), course


if __name__ == "__main__":
    print("chillers from  servers shed at      hottest   all off after")
    for first, shed, keep in ((99, None, 1), (3, None, 1), (6, None, 1), (6, 28, 0.4), (99, 28, 0.4)):
        off, top, _ = run(first, shed, keep)
        print(f"{'never' if first == 99 else 'minute ' + str(first):<15}"
              f"{'never' if shed is None else f'{shed} degrees, {1 - keep:.0%}':<20}"
              f"{top:>5.1f} °C   {'-' if off is None else f'{off:.1f} min'}")
```

```text
$ python3 step5.py
chillers from  servers shed at      hottest   all off after
never          never                40.1 °C   10.3 min
minute 3       never                31.6 °C   -
minute 6       never                40.1 °C   10.3 min
minute 6       28 degrees, 60%      30.6 °C   -
never          28 degrees, 60%      40.0 °C   22.5 min
```

The third row is Australia East in small: three minutes later, and not one chiller starts. In the fourth row the crew is just as late, but 60 % of the servers were switched off at 28 °C, and the hall is saved. The last row shows that this alone isn't enough.

The other programs of this page: `one_search.py` prints the slow motion, `building.py` the tables of Level 2 and 3. Change the constants at the top of `building.py` to those of a building that you know.

<a id="by-36"></a>
## `BY-36` Exercises
<!-- Build Your Own |  | Five questions from easy to hard, with answers -->
**1. Easy.** A company has 200 servers with the same 5 % a year. How often does one crash? Does it need a scheduler?

<details><summary>Answer</summary>

200 x 5 % = 10 a year, one every 36.5 days. A person can repair that by hand, and should still know what runs where. The scheduler pays off for another reason first: it fills the servers better.

</details>

**2. Easy.** How rare must a slow answer be, so that only 1 in 100 searches over 900 servers is slow?

<details><summary>Answer</summary>

(1 - p)⁹⁰⁰ = 0.99, so p = 1 - 0.99^(1/900) = 0.0000112, about 1 in 90,000. Check: 900 x 0.0000112 = 0.0101. For small numbers, the share of slow searches is just the number of servers times p.

</details>

**3. Medium.** Run step 4 with 900 servers. Is the second question still enough?

<details><summary>Answer</summary>

```text
$ python3 step4.py 900
one server: 95 of 100 answers within 9.8 ms
servers  second question    p50    p95   p99.9   over 100 ms   questions
    900  never            109.5  110.0   110.0        100.0%       +0.0%
    900  after 9.8 ms      19.4  106.7   109.9          8.7%       +5.1%
```

No. Without it nearly every search is slow, with it still about 1 in 12. The formula says 1 - (1 - 0.0001)⁹⁰⁰ = 8.6 %. A third question, fewer parts, or an answer without the last few parts would be the next steps.

</details>

**4. Medium.** How many spare servers does a cluster of 10,000 need? It has to replace the servers in repair, one dead rack, and one dead power part with 400 servers.

<details><summary>Answer</summary>

In repair: 10,000 x 5 % / 365 x 2 days = 2.7 on average, and step 2 saw at most 8. One rack: 40. One power part: 400. The question asks for all of them at once, so they're added: 8 + 40 + 400 = 448, about 4.5 %. The power part is nearly all of it, and the daily crashes are hardly visible. **Spare is bought for the things that fail together.**

</details>

**5. Hard.** All leaves are slow at the same time, because the building has too much work: 30 of 100 answers are slow instead of 1. What does the second question do now? Write `overload.py`: set `SLOW` to 0.30, but keep the patience of 9.8 ms from the good days.

<details><summary>Answer</summary>

```python
"""Exercise 5: 30 of 100 answers are slow, because there's too much work everywhere."""
import random
import step4
from step4 import answer

PATIENCE = 9.8                               # from the good days


def search(rng, leaves, limit):
    """As in step 4, but at most `limit` second questions per search."""
    last, second = 0.0, 0
    for _ in range(leaves):
        t = answer(rng)
        if t > PATIENCE and second < limit:
            t = min(t, PATIENCE + answer(rng))
            second += 1
        last = max(last, t)
    return last, second


if __name__ == "__main__":
    step4.SLOW = 0.30
    rng = random.Random(5)
    print("second questions   slow searches   extra work")
    for name, limit in (("none", 0), ("no limit", 100), ("at most 5", 5)):
        runs = [search(rng, 100, limit) for _ in range(5_000)]
        slow = sum(t > 100 for t, _ in runs) / len(runs)
        print(f"{name:<18}{slow:>14.1%}{sum(s for _, s in runs) / len(runs) / 100:>13.1%}")
```

```text
$ python3 overload.py
second questions   slow searches   extra work
none                      100.0%         0.0%
no limit                  100.0%        32.3%
at most 5                 100.0%         5.0%
```

A third of all questions is now sent twice, so servers that already have too much work get a third more. And it doesn't help one search: with 100 leaves, some leaf nearly always has two slow replicas. The program with the limit sends second questions for at most 5 of 100 leaves. It doesn't save the search either, but it doesn't push the building over the edge.

</details>

# Reference
Mistakes, formulas, words and sources.

<a id="rf-37"></a>
## `RF-37` What People Get Wrong
<!-- Reference | To look up | Seven sentences that sound right -->
| They say | It's rather so |
|---|---|
| "Better servers would solve the failures." | At 1 % instead of 5 % a year, WSC-1 has a crash every 16 hours instead of every 3. The software is needed in both cases |
| "The average answer is fast, so the search is fast." | A search waits for the slowest of 100. With 1 slow answer in 100, 63 % of the searches are slow |
| "Ask everybody twice, then it's fast." | That doubles the load. Ask a second time after the p95, at most for 5 % |
| "We have three copies, so we're safe." | Three copies in one rack are one failure. Places count, not copies |
| "Electricity is the biggest cost." | In the model of this page it's 9 %, the servers are 47 %. With expensive power and cheap servers it can be more |
| "The batteries carry us through a power failure." | They carry the servers. If the cooling stands still, the hall has minutes |
| "A processor either works or it's broken." | A few cores in a large fleet compute wrongly and report nothing |

<a id="rf-38"></a>
## `RF-38` Formulas
<!-- Reference |  | Eight sums for a building of your own -->
| Question | Formula | WSC-1 |
|---|---|---|
| Crashes a day | servers x rate / 365 | 56,000 x 0.05 / 365 = 7.7 |
| Servers in repair | crashes a day x days in repair | 7.7 x 2 = 15 |
| Failure rate of a disk | failures / drive days x 365 | 1,170 / 32,898,129 x 365 = 1.30 % |
| Share of slow searches | 1 - (1 - p)ⁿ | 1 - 0.99¹⁰⁰ = 63.4 % |
| The same with a second question | 1 - (1 - p²)ⁿ, if both are independent | 1 - 0.9999¹⁰⁰ = 1.0 % |
| Oversubscription | speed of all servers / speed of the uplinks | 4,000 / 1,600 = 2.5 |
| Cost of a server per year | price / years of life | $8,000 / 6 = $1,333 |
| Time without cooling | (limit - now) x heat capacity / power | 15 x 1,149 MJ / 28 MW = 616 s = 10.3 min |

<a id="rf-39"></a>
## `RF-39` Glossary
<!-- Reference |  | The words of this page, each with its picture -->
| Word | Means | Picture |
|---|---|---|
| AFR | annualized failure rate, failures per 100 devices and year | how many of 100 bees die in a year |
| Cell, cluster | the servers that one scheduler manages | one hive |
| Chiller | a refrigerator for the cooling water | the bees that bring water |
| Colocation | important and patient work on the same server | fetching nectar when nobody has to fan |
| Data center tax | cycles for packing, copying, compressing, calling | handing nectar from mouth to mouth |
| Failure domain | everything that one event takes | keepers who live in the same house |
| Fan-out | one question goes to many servers | 100 phones ring at once |
| Hedged request | the second question after a short wait | the call to Greta |
| Leaf | a server that holds one part of the data | a keeper with a notebook |
| Oversubscription | more is connected than can be carried at once | a narrow door |
| Power capping | stop unimportant work when the power gets tight | |
| PUE | power of the building / power of its servers | |
| Reclaimed resources | reserved, unused, and lent to others | |
| Shed load | give up work to survive | the beard |
| Stranded resources | free, but useless because something else is missing | a frame without room |
| Tail | the few slowest answers | Tomas in the garden |

<a id="rf-40"></a>
## `RF-40` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Barroso, Hölzle, Ranganathan, "The Data Center as a Computer: Designing Warehouse-Scale Machines", 4th edition, Springer, December 2025, free to read [link](https://link.springer.com/content/pdf/10.1007/978-3-031-99489-0.pdf) | `read` |
| <a id="r2"></a>2 | Dean, Barroso, "The Tail at Scale", Communications of the ACM, February 2013 [link](http://www.barroso.org/publications/TheTailAtScale.pdf) | `read` |
| <a id="r3"></a>3 | Backblaze, "Backblaze Drive Stats for Q3 2026" [link](https://www.backblaze.com/blog/backblaze-drive-stats-for-q3-2026/) | `read` |
| <a id="r4"></a>4 | Backblaze, "Backblaze Drive Stats for Q3 2023", for the columns of the file [link](https://www.backblaze.com/blog/backblaze-drive-stats-for-q3-2023/) | `read` |
| <a id="r5"></a>5 | Gill, Jain, Nagappan, "Understanding Network Failures in Data Centers", SIGCOMM 2011 [link](http://conferences.sigcomm.org/sigcomm/2011/papers/sigcomm/p350.pdf) | `read` |
| <a id="r6"></a>6 | Verma and others, "Large-scale cluster management at Google with Borg", EuroSys 2015 [link](https://research.google.com/pubs/archive/43438.pdf) | `read` |
| <a id="r7"></a>7 | Tirmazi and others, "Borg: the Next Generation", EuroSys 2020 [link](https://dl.acm.org/doi/pdf/10.1145/3342195.3387517) | `read` |
| <a id="r8"></a>8 | Kanev and others, "Profiling a warehouse-scale computer", ISCA 2015 [link](https://research.google.com/pubs/archive/44271.pdf) | `read` |
| <a id="r9"></a>9 | Barroso, Hölzle, "The Case for Energy-Proportional Computing", IEEE Computer, December 2007 [link](https://www.barroso.org/publications/ieee_computer07.pdf) | `read` |
| <a id="r10"></a>10 | SPEC, SPECpower_ssj2008 result of the Dell PowerEdge R7725, tested September 25, 2024 [link](https://www.spec.org/power_ssj2008/results/res2024q4/power_ssj2008-20241007-01464.html) | `read` |
| <a id="r11"></a>11 | Fan, Weber, Barroso, "Power Provisioning for a Warehouse-sized Computer", ISCA 2007 [link](https://research.google.com/archive/power_provisioning.pdf) | `read` |
| <a id="r12"></a>12 | Wu and others, "Dynamo: Facebook's Data Center-Wide Power Management System", ISCA 2016, abstract [link](https://research.facebook.com/publications/dynamo-facebooks-data-center-wide-power-management-system/) | `read` |
| <a id="r13"></a>13 | Hochschild and others, "Cores that don't count", HotOS 2021 [link](https://sigops.org/s/conferences/hotos/2021/papers/hotos21-s01-hochschild.pdf) | `read` |
| <a id="r14"></a>14 | Dixit and others, "Silent Data Corruptions at Scale", 2021 [link](https://arxiv.org/pdf/2102.11245) | `read` |
| <a id="r15"></a>15 | Ford and others, "Availability in Globally Distributed Storage Systems", OSDI 2010 [link](https://www.usenix.org/legacy/event/osdi10/tech/full_papers/Ford.pdf) | `read` |
| <a id="r16"></a>16 | Google Cloud, incident report for europe-west2-a, July 2022 [link](https://status.cloud.google.com/incidents/fmEL9i2fArADKawkZAa2) | `read` |
| <a id="r17"></a>17 | Microsoft, post incident review VVTQ-J98, Australia East, August 30, 2023 [link](https://azure.status.microsoft/en-us/status/history/?trackingId=VVTQ-J98) | `read` |
| <a id="r18"></a>18 | Google, "Power usage effectiveness", values for 2025 [link](https://datacenters.google/efficiency/) | `read` |
| <a id="r19"></a>19 | Kubernetes documentation, "Pod Topology Spread Constraints", opened December 23, 2026 [link](https://kubernetes.io/docs/concepts/scheduling-eviction/topology-spread-constraints/) | `read` |
| <a id="r20"></a>20 | Singh and others, "Jupiter Rising: A Decade of Clos Topologies and Centralized Control in Google's Datacenter Network", SIGCOMM 2015 [link](http://conferences.sigcomm.org/sigcomm/2015/pdf/papers/p183.pdf) | `read` |
| <a id="r21"></a>21 | Met Office, "Record high temperatures verified", July 28, 2022 [link](https://www.metoffice.gov.uk/about-us/news-and-media/media-centre/weather-and-climate-news/2022/record-high-temperatures-verified) | `read` |
| <a id="r22"></a>22 | Dean, "Designs, Lessons and Advice from Building Large Distributed Systems", LADIS 2009, slides [link](https://www.cs.cornell.edu/projects/ladis2009/talks/dean-keynote-ladis2009.pdf) | `read` |
| <a id="r23"></a>23 | Bordier and others, "Colony adaptive response to simulated heat waves", Scientific Reports 2017, for the brood at 33 to 36 °C, fanning and water [link](https://link.springer.com/article/10.1038/s41598-017-03944-x) | `read` |
| <a id="r24"></a>24 | CBC News, "Honey, I'm hot! What summer heat does to honeybees", 2024, for bees that move outside ("bearding") [link](https://www.cbc.ca/lite/story/1.7261219) | `read` |
| <a id="r25"></a>25 | Kubernetes documentation, "Assigning Pods to Nodes", opened December 23, 2026 [link](https://kubernetes.io/docs/concepts/scheduling-eviction/assign-pod-node/) | `read` |
| <a id="r26"></a>26 | Mid-Atlantic Apiculture Research and Extension Consortium, "The Colony and Its Organization", for 6 weeks of life and up to 60,000 workers [link](https://canr.udel.edu/maarec/honey-bee-biology/the-colony-and-its-organization/) | `read` |
