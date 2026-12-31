<!-- AD-08.58 | deep | S -->
# Hash Partitioning
`AD-08.58` [Distributed Systems](../../README.md) › Sharding › Sharding Strategies · about 46 minutes

A hash turns a key, such as the name of a shopping cart, into a number that looks random, and the number decides which server keeps it. The load gets even and the order is gone. Many large stores of data are spread over their computers this way. After this page you can work out by hand where a key lives, you know why nobody should divide by the number of servers, and you've built a small cluster that grows from six to seven.

**Needs**: [Hash Functions](../../../data-structures-algorithms/hash-based-structures/hash-functions/README.md). **Leads to**: [Consistent Hashing](../consistent-hashing/README.md), [Range Partitioning](../range-partitioning/README.md), [Choosing a Shard Key](../../shard-operations/choosing-a-shard-key/README.md), [Rebalancing & Resharding](../../shard-operations/rebalancing-resharding/README.md), [Partition & Clustering Keys](../../../data-storage/document-wide-column-engines/partition-clustering-keys/README.md).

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
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Six Gyms</a></td><td>Why the first letter of a name fills one gym and leaves another empty</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">A Seventh Gym</a></td><td>How a tidy rule sends nearly everybody to the wrong place</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Three Prices</a></td><td>What a family, a street and a date like 5/7 have to pay for even gyms</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">From Town to Computer</a></td><td>The two steps from a name to a server</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 11 minutes</td></tr>
    <!-- Slot Mapping -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Slot Mapping</h3>
    <h8>From key to node</h8></td>
    <td nowrap><code>SM-05</code></td><td><a href="#sm-05">Key-to-Slot Hashing</a></td><td>The two steps by program, and who computes them</td></tr>
    <tr><td nowrap><code>SM-06</code></td><td><a href="#sm-06">Modulo Hashing</a></td><td>Why one more node moves 86 % of the keys, or 14 %</td></tr>
    <!-- Consequences -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Consequences</h3>
    <h8>What the hash takes away</h8></td>
    <td nowrap><code>CO-07</code></td><td><a href="#co-07">Loss of Range Scans</a></td><td>A question about neighbors that has to go to every node</td></tr>
    <tr><td nowrap><code>CO-08</code></td><td><a href="#co-08">Hash Tags</a></td><td>How one customer's things stay on one node, and when that goes wrong</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 17 minutes</td></tr>
    <!-- Slots at Work -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Slots at Work</h3>
    <h8>A move, bits and dice</h8></td>
    <td nowrap><code>SL-09</code></td><td><a href="#sl-09">Seventh Node in Slow Motion</a></td><td>Which slot is where, second by second, and what a client with an old map sees</td></tr>
    <tr><td nowrap><code>SL-10</code></td><td><a href="#sl-10">CRC16 & MOVED on the Wire</a></td><td>The first letter bit by bit, and the bytes of a question that goes to the wrong node</td></tr>
    <tr><td nowrap><code>SL-11</code></td><td><a href="#sl-11">Number of Slots</a></td><td>Why Redis chose 16,384 and Notion 480, and what a wrong number costs</td></tr>
    <tr><td nowrap><code>SL-12</code></td><td><a href="#sl-12">Hash Uniformity</a></td><td>When dice are even: 100 million carts, and 100 large ones</td></tr>
    <tr><td nowrap><code>SL-13</code></td><td><a href="#sl-13">Hash Function Mismatch</a></td><td>Two programs, two hashes, no error, and data that seems lost</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>Two hashes for one key</h8></td>
    <td nowrap><code>RC-14</code></td><td><a href="#rc-14">KafkaJS, 2019 to 2022</a></td><td>How a loop and a multiplication gave the same key two partitions</td></tr>
    <tr><td nowrap><code>RC-15</code></td><td><a href="#rc-15">Enum Hashes in PostgreSQL, 2023</a></td><td>A backup that couldn't be restored, because the same word had another number</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 7 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>From one key to seven nodes</h8></td>
    <td nowrap><code>BY-16</code></td><td><a href="#by-16">Cluster in Four Steps</a></td><td>A map of slots, a seventh node, clients with old maps, and tags</td></tr>
    <tr><td nowrap><code>BY-17</code></td><td><a href="#by-17">Break It</a></td><td>What a second hash does to nodes that check, and to nodes that trust</td></tr>
    <tr><td nowrap><code>BY-18</code></td><td><a href="#by-18">Exercises</a></td><td>Two more nodes, 480 against 512 slots, and a split that mixes nothing</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 1 minute</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Look it up</h8></td>
    <td nowrap><code>RF-19</code></td><td><a href="#rf-19">What People Get Wrong</a></td><td>Seven sentences that sound right</td></tr>
    <tr><td nowrap><code>RF-20</code></td><td><a href="#rf-20">Glossary</a></td><td>Terms with an everyday image</td></tr>
    <tr><td nowrap><code>RF-21</code></td><td><a href="#rf-21">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A town, a flu shot and six gyms. No computer needed.

<a id="id-01"></a>
## `ID-01` Six Gyms
<!-- The Idea | A scene | Why the first letter of a name fills one gym and leaves another empty -->
A town gives flu shots on one Saturday in October. 36,600 people have signed up, and six school gyms are open. In each gym stand forty tables, and a table manages 20 shots an hour. In ten hours that's 40 × 20 × 10 = 8,000 shots. Six gyms are more than enough, if the people spread out.

![A large hall with a row of open white tents, numbered 2, 3 and 4. In each one people sit at a table](./figures/booths.jpg)
*Figure 1: One hall, many tables. The question of this page comes one step earlier: who goes to which hall? Photo: Nacaru, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:Covid_vaccination_booths_in_Poitiers_%28France%29.jpg). Scaled down.*

Who goes where? The first idea is the first letter of the last name: A to D to gym 1, E to H to gym 2, and so on. It sounds fair, and it isn't. In this town 9,000 names begin with A, B, C or D, and only 3,200 with U to Z. A thousand people at gym 1 would go home without a shot, while gym 6 has nothing left to do after four hours.

Nurse Amara has a better idea: take the birthday, only day and month. Nobody chose it, and it has nothing to do with the name. There are 366 of them if you count February 29, and about 100 people of the town for each. 61 days for each gym make 6,100 people.

![Bars for six gyms. By the first letter 9,000, 6,600, 4,300, 6,700, 6,800 and 3,200 people come. By the birthday it's 6,100 at each gym. A dashed line at 8,000 shows what a gym can manage](./figures/lines.svg)
*Figure 2: The same 36,600 people, sent in two ways. Only the birthday keeps every gym below what it can do. The town and its numbers are made up, they stand in town.py.*

There's a second gift in it. Nobody has to ask where to go. If you know your birthday and the rule, you know your gym.

<a id="id-02"></a>
## `ID-02` A Seventh Gym
<!-- The Idea |  | How a tidy rule sends nearly everybody to the wrong place -->
What's the rule from a day to a gym? Bastian, the town clerk, wants one that fits on a stamp. The calendar in the town's newspaper numbers the days from 1 to 366. **Divide your day by the number of gyms. The remainder is your gym**, and a remainder of 0 means the last one.

Alba Ferreira was born on December 17, day 352. 352 divided by 6 is 58, and 4 are left over. She goes to gym 4. It works wonderfully: every gym gets 61 days. After her shot, the nurse writes on Alba's card what she got, and the card stays in the box of gym 4.

A year later a new school has opened, and the town has seven gyms. Bastian changes one digit on his stamp.

![Three pictures. Last year 352 divided by 6 leaves 4, and Alba's card stays in gym 4. This year 352 divided by 7 leaves 2, so she goes to gym 2. Nurse Amara asks what she got last year, and the card is in gym 4](./figures/remainder.svg)
*Figure 3: One digit of the rule has changed, and with it nearly everybody's gym.*

By noon Amara has counted. Of the 366 days, 312 have another gym than last year. That's 31,200 cards in the wrong box, about six of seven. And the new gym needed only 52 days to be as full as the others.

In the evening she takes a sheet of paper and plays both years again with a rule of her own. **The day belongs to the person and never changes. Which days a gym has stands on a list, and the list may change.** For six gyms: January 1 to March 1 is gym 1, and so on, 61 days each. When the seventh gym opens, each old one gives away its last eight or nine days.

![Three pictures. With six gyms the list says: November 1 to December 31, gym 6. When gym 7 opens, December 23 to 31 go there, with their cards. The next year Alba goes to gym 6 again, and her card is there](./figures/list.svg)
*Figure 4: The same two years with Amara's list. 52 days change their gym instead of 312, and Alba's isn't one of them.*

What if somebody still has last year's list? Noor was born on June 23, one of the days that would have moved. Amara plays that through as well.

![Three pictures. Noor's old list says gym 3 for June 23. On the door of gym 3 hangs the new list, and Amara says: your day is in gym 7 now. In gym 7 Noor's card is in the box](./figures/noor.svg)
*Figure 5: An old list costs one more walk. It doesn't cost the card.*

From then on the list hangs on every door and stands in the newspaper.

<a id="id-03"></a>
## `ID-03` Three Prices
<!-- The Idea |  | What a family, a street and a date like 5/7 have to pay for even gyms -->
Even gyms aren't free. In the next year the town has the list, and three things happen.

**A family goes to four places.** Grandmother Alba lives with Davi (March 21), Lucia (May 28) and Rafael (September 6). By the list that's gym 6, gym 2, gym 3 and gym 5. They'd like to go together. Amara allows it with a rule: a family may write the birthday of one member on all its cards. The Ferreiras write Alba's December 17 on all four cards, and all four go to gym 6. It's a good rule for a family. If a whole factory wrote its director's birthday on 9,000 cards, one gym would have a line around the block again.

**A street is in all gyms.** A water pipe bursts in Mill Street, and Amara wants to tell everybody who lives there to come a day later. With a box sorted by streets that would be one look. Her boxes are sorted by birthdays, so somebody in each of the seven gyms has to go through all the cards.

**5/7 is two days.** Mr. Renner is new in town. On his form stands "5/7".

![Three pictures. A clerk reads 5/7 as July 5 and puts the card into gym 4. Mr. Renner was born on May 7 and goes to gym 3. There Amara tells him: we don't have you. His card lies in gym 4](./figures/five-seven.svg)
*Figure 6: Both read the list correctly. They started from two different days.*

Mr. Renner stands in the right gym, his card exists, and nobody finds it. No one made a mistake that anybody could see. From then on Amara's forms ask for the month by its name: "May 7" is one day for everybody.

<a id="id-04"></a>
## `ID-04` From Town to Computer
<!-- The Idea |  | The two steps from a name to a server -->
You put milk into your shopping cart on the phone, and later you open the same cart on the laptop. The shop has 100 million carts, too many for one computer, so six of them share the work. Which one has yours? Nobody wants to ask all six. The shop's program works it out in Amara's two steps. The cart has a name, `cart:42`, and that's its **key**. A fixed rule, the **hash**, turns the key into one of 16,384 small parts, the **slots**, as every person has a birthday. The six computers are the **nodes**, and a list says which node has which slots.

![The key cart:42 becomes slot 15,749 by the hash, which never changes. The slot belongs to node 6 by the list, which may change](./figures/two-steps.svg)
*Figure 7: First from the name to a number, by a rule that stays forever. Then from the number to a computer, by a list that may change.*

| Word | In the town | In plain words |
|---|---|---|
| **Key** | the person | the name under which something is stored, such as `cart:42` |
| **Hash** | from the person to the birthday | a rule that makes a number out of any name. The same name always gives the same number |
| **Slot** | one of the 366 days | one of many small, fixed parts. A part moves as a whole |
| **Node** | a gym with its box of cards | one of the computers that share the data |
| **Slot map** | the list on the door | the list that says which node has which slots |
| **Modulo** | Bastian's remainder | what's left over after a division |
| **Hash tag** | the grandmother's birthday | a mark in a name that keeps several things together |

**Where the picture stops being true.** Birthdays aren't quite even: in some months more children are born, and February 29 comes once in four years. A hash is better at it. You know your birthday, but a name doesn't know its slot, so every program that asks has to compute it, in exactly the same way. And a town pushes its cards across the street on a free day, while the computers have to go on answering during the move.

**Where you've met it.** An office that says "even numbers left, odd numbers right" divides by two and takes the remainder. A big parcel station that sorts by the last digit of the parcel number does the same with ten. The last digit works well because it has nothing to do with where the parcel goes.

**In one breath**: to share things evenly between computers, turn each name into a number that has nothing to do with its meaning, like a birthday. Never divide that number by the count of the computers, because one more computer then moves nearly everything. Give each number a small fixed part, and keep a list that says which computer has which parts.

How does a program turn `cart:42` into 15,749, and how much moves when the seventh computer arrives?

# Level 2: How it works
The town is a web shop now. Its cards are shopping carts, its gyms are computers, and the 366 days have become 16,384 slots.

These words come up from here on:

- A **server** is a computer that answers others over a network. A server that belongs to a group which shares the data is a **node**, and the group is a **cluster**.
- **Memory** is the fast store of a computer, where running programs keep their things. A **cache** holds copies there, so that the slower database is asked less often. If a copy is missing, the question goes to the database.
- **Redis** is a program that keeps values under keys in memory. `SET cart:42 ...` stores one, `GET cart:42` reads it. `redis-cli` is a small program into which a person types such commands. **Redis Cluster** is Redis on several nodes. [Distributed Caches](../../../system-design/cache-operations/distributed-caches/README.md) shows it from the inside.
- A **client** is the part of a program that talks to the nodes. It's a library that others have written.
- **Kafka** stores streams of events, such as "milk added". A program that writes events is a **producer**, and a node of Kafka is a **broker**. A stream is called a **topic** and is cut into **partitions**. Partitions are Kafka's slots.
- A **bit** is a 0 or a 1, and every number in a computer is a row of them. Eight make a **byte**, which holds one letter. **MB** and **GB** are a million and a billion bytes. **µs** is a millionth of a second.
- `a % b` is how many programming languages write the remainder of a divided by b.

```mermaid
flowchart LR
    P["Shop's program"] -->|"GET cart:42"| C["Client<br/>1. hash: slot 15,749<br/>2. its copy of the map:<br/>node 6"]
    C -->|"GET cart:42"| N6["Node 6<br/>slots 13,653 to 16,383"]
    N6 -->|"milk, eggs"| C
    C -.->|"not asked"| N1["Nodes 1 to 5"]
```
*Figure 8: The client knows the rule and has a copy of the map, so one question to one node is enough. Nothing stands in the middle.*

0. When the client starts, it asks any node for the whole map (the command is `CLUSTER SHARDS`) and keeps a copy.
1. The program asks its client for `cart:42`.
2. The client computes the hash of the key and gets the slot. This needs no network.
3. It looks up the slot in its copy of the map, and finds the node.
4. It sends the question to that node only.
5. The node computes the slot too and checks that the slot is its own. If the client's map is old, it says who has the slot now. This answer is called `MOVED`.

## Reference cluster
| Parameter | Value | Origin |
|---|---|---|
| System | Redis Cluster 8.12. Every node also has a copy of its data on another server, which we leave out | set |
| Keys | 100 million carts of 2 KB = 200 GB | set, calc |
| Hash | CRC16, a number from 0 to 65,535 | [[1]](#r1) |
| Slots | 16,384 | [[2]](#r2) |
| Nodes | 6 with 2,730 or 2,731 slots each, then 7 | set, calc |
| In one slot | 100 million / 16,384 = 6,104 carts on average, 12.2 MB | calc |
| On one of six nodes | 16.7 million carts, 33.3 GB | calc |
| Speed of moving | 100 MB/s | set |
| One question and its answer | 250 µs | set |
| The example | `cart:42`, slot 15,749, node 6. `cart:53`, slot 7,829, node 3 | calc |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude.

<a id="sm-05"></a>
## `SM-05` Key-to-Slot Hashing
<!-- Slot Mapping | From key to node | The two steps by program, and who computes them -->
Alba's birthday never changes, and the list on the door may. A cluster keeps the same two things apart: key to slot is arithmetic, slot to node is a table.

- **The hash** of Redis Cluster is CRC16. It goes through the key letter by letter and mixes each one into a number from 0 to 65,535, so that every letter changes the result. [CRC16 & MOVED on the Wire](#sl-10) shows the mixing bit by bit. `cart:42` gives 32,133.
- **The slot** is the remainder by 16,384, and 32,133 - 16,384 = 15,749. This division is harmless, because 16,384 never changes. Nobody can set it, it's a constant in the source. [[2]](#r2)
- **The node** comes from the map. Node 6 has the slots 13,653 to 16,383.

| Key | CRC16 | Slot | Node |
|---|---:|---:|---:|
| `cart:42` | 32,133 | 15,749 | 6 |
| `cart:43` | 28,068 | 11,684 | 5 |
| `cart:44` | 7,491 | 7,491 | 3 |

Neighbors part, and that's what makes the load even. [Step 1](#by-16) of your own cluster computes them in a few lines.

On a real cluster you can ask any node for the slot: `redis-cli CLUSTER KEYSLOT cart:42`. In daily work nobody does, because the client has the same rule inside.

<a id="sm-06"></a>
## `SM-06` Modulo Hashing
<!-- Slot Mapping |  | Why one more node moves 86 % of the keys, or 14 % -->
Bastian's stamp is one line in a program: `node = hash % 6`. It spreads keys as well as any map. It breaks on the day you add a node, because the 6 is in the rule of every key.

A key stays only if both remainders are the same. Write the numbers in a row and count nodes below them, once up to six and once up to seven. The first six agree. At 7 one row begins again and the other doesn't, and they meet again only after 6 × 7 = 42 numbers. So 42 numbers tell everything. A remainder of 0 is the last node, as in the town:

```text
number        1  2  3  4  5  6 |  7  8  9 10 11 12 | 13 14 ... 42
six nodes     1  2  3  4  5  6 |  1  2  3  4  5  6 |  1  2 ...  6
seven nodes   1  2  3  4  5  6 |  7  1  2  3  4  5 |  6  7 ...  7
              stay: 6 of 42       move: 36 of 42 = 85.7 %
```

With slots and a map, the seventh node takes 390 slots from each of the six. That's 2,340 of 16,384 = 14.3 %, and nobody can do better if all seven shall have the same. The short rule would move 14,041 of the 16,384. [Step 2](#by-16) counts both.

`cart:42` stays on node 6 with the map, as Alba stays in gym 6. With the short rule it moves from 5 to 6, as she did from 4 to 2.

![Two curves over the number of nodes before one more is added. The short rule moves 67 percent at 2 nodes, 85.7 at 6 and nearly everything at 60. The list of slots moves 33 percent at 2, 14.3 at 6 and under 2 at 60](./figures/moved.svg)
*Figure 9: The larger the cluster, the worse the short rule gets, and the better the list. Computed by moved.py.*

From n to n + 1 nodes the short rule moves n / (n + 1) of the keys. The new node needs only 1 / (n + 1).

| Change | Short rule | Map of slots | Of 200 GB (**calc**) |
|---|---:|---:|---|
| 6 to 7 | 85.7 % | 14.3 % | 171.4 against 28.6 GB |
| 6 to 8 | 75.0 % | 25.0 % | 150 against 50 GB |
| 6 to 12 | 50.0 % | 50.0 % | 100 GB both |
| 100 to 101 | 99.0 % | 1.0 % | 198 against 2 GB |

- **In a cache** nothing is copied. After the change 85.7 % of the carts aren't where the clients look, all at the same moment, and every one of these questions falls on the database behind the cache.
- **In a store** 171 GB have to cross the network while customers go on shopping.
- **Doubling is the exception.** From 6 to 12 the short rule moves no more than it must. [Exercise 3](#by-18) uses that.
- **Modulo itself isn't the mistake.** The slot is a remainder too. What must never change is the number you divide by.

[Consistent Hashing](../consistent-hashing/README.md) reaches the same 1 / 7 without a fixed number of slots, and tells of companies that began with the short rule.

<a id="co-07"></a>
## `CO-07` Loss of Range Scans
<!-- Consequences | What the hash takes away | A question about neighbors that has to go to every node -->
Mill Street is in all gyms. A hash destroys the order on purpose, and with it every question about neighbors.

![The brass frame on a wooden drawer of a library catalog. Its label says 809, Lover, Luma. The drawer above ends just before](./figures/drawer.jpg)
*Figure 10: Everything from Lover to Luma is in drawer 809. That's what order is good for. Photo: TBurmeister (WMF), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:Card_catalog_at_the_Indiana_State_Library_-_headings_Lover_through_Luma.jpg). Scaled down.*

![Above, sorted by number, the carts 40 to 49 lie side by side on node 3. Below, after the hash, carts 41, 45 and 49 are on node 2, carts 40, 44 and 48 on node 3, carts 43 and 47 on node 5, carts 42 and 46 on node 6](./figures/scattered.svg)
*Figure 11: Sorted, ten neighbors are one short read (the place on node 3 is only an example). After the hash they lie in ten slots on four nodes. The slots are computed by step1.py.*

Those ten are few, so a client can at least ask for each. Now somebody wants to know how many of the carts 1,000,000 to 1,999,999 are empty. Sorted by number they'd lie on one node or on two neighbors. After the hash every node has to search everything it holds, and the answer waits for the slowest. (The number has to be sorted as a number. As text, `cart:400` stands between `cart:40` and `cart:41`, unless the names have leading zeros.) If each node is slow once in 100 questions, all six are fast in 0.99 × 0.99 × 0.99 × 0.99 × 0.99 × 0.99 = 94.1 % of them. In the other 5.9 % somebody waits (**calc**).

| Question | Hash | Sorted by key (range) | Both: hash the customer, sort by time |
|---|---|---|---|
| one key | 1 node | 1 node | 1 node |
| one customer's orders of May | all nodes, if the order number is hashed | 1 or 2, if the key begins with the customer | 1 node |
| all orders of May | all nodes | few, if the key begins with the date | all nodes |
| many new rows with rising dates | spread evenly | all on the last node, if the key begins with the date | spread evenly |

The last column is the usual way out: a key in two parts. The first part is hashed and chooses the slot, the second keeps the order inside. Which column belongs into the first part is told in [Choosing a Shard Key](../../shard-operations/choosing-a-shard-key/README.md). [Range Partitioning](../range-partitioning/README.md) keeps the whole order and pays with a last node that gets everything new.

<a id="co-08"></a>
## `CO-08` Hash Tags
<!-- Consequences |  | How one customer's things stay on one node, and when that goes wrong -->
A cart rarely comes alone. It has its items, a coupon and a total, and they should change in one step. Redis Cluster does that only for keys in the same slot. Without help, the four lie on four nodes, like the Ferreiras in four gyms.

The grandmother's birthday is a pair of braces. If a key has `{...}` in it, only the text between the first `{` and the next `}` is hashed. [[4]](#r4)

| Person | Key | Slot | Node | With a tag | Slot | Node |
|---|---|---:|---:|---|---:|---:|
| Alba | `cart:42` | 15,749 | 6 | `cart:42` | 15,749 | 6 |
| Davi | `cart:42:coupon` | 3,600 | 2 | `{cart:42}:coupon` | 15,749 | 6 |
| Lucia | `cart:42:items` | 6,635 | 3 | `{cart:42}:items` | 15,749 | 6 |
| Rafael | `cart:42:total` | 11,155 | 5 | `{cart:42}:total` | 15,749 | 6 |

- **The factory's mistake**: a tag that's too wide. With `{shop}` in front of every key, all 200 GB belong into one slot, and a slot can't be cut. More nodes don't help. So a tag names the smallest thing that has to change together: a cart, not a shop.
- **Empty braces don't count.** In `foo{}{bar}` the first pair is empty, so the whole key is hashed. In `foo{bar}{zap}` only the first pair counts, so it's `bar`. [[4]](#r4)
- **A tag is forever.** To change it means to store the thing under another key, and everybody who reads it has to know.

What does a program with an old map see when the seventh node joins, how many slots are enough, and what if two programs compute two different ones?

# Level 3: Under the hood
The seventh node second by second, the bits of the hash, and two systems in which the same key had two places.

| Object | Value | Origin |
|---|---|---|
| Redis | 8.12.0, files `crc16.c`, `cluster.h`, `cluster_legacy.h` | [[1]](#r1)[[2]](#r2)[[12]](#r12) |
| Kafka | Java producer 4.4.0, librdkafka 2.16.0, KafkaJS 1.x and 2.2.4 | [[6]](#r6)[[7]](#r7)[[15]](#r15) |
| PostgreSQL | 17, on the machine that ran the programs of this page | set |

<a id="sl-09"></a>
## `SL-09` Seventh Node in Slow Motion
<!-- Slots at Work | A move, bits and dice | Which slot is where, second by second, and what a client with an old map sees -->
Six gyms push their last days across the town, and nobody closes. In the cluster 2,340 slots of 12.2 MB move, one after the other. At 100 MB/s one slot takes 0.122 s, and all of them 28.6 GB / 100 MB/s = 286 s.

`cart:53` lies in slot 7,829, among the last slots of node 3. It's the 808th to move. In the town it's Noor's card, and the laptop is Noor with last year's list: it asks before and after, with a map that nobody has told about node 7. `cart:42` is Alba.

![Slow motion in eight steps. Node 7 starts with 0 slots and ends with 2,340. Slot 7,829 with cart:53 moves from node 3 to node 7 after 98.6 seconds. At 100 seconds the laptop asks node 3, gets MOVED and asks node 7. cart:42 stays on node 6 all the time](./figures/seventh.svg)
*Figure 12: The numbers in the boxes are slots. Only the map changes, no key gets another slot. Computed by seventh.py.*

```text
$ python3 seventh.py
one slot: 12.2 MB, 0.122 s.  2,340 slots: 28.6 GB, 285.6 s
cart:42 is in slot 15749, cart:53 in slot 7829, number 808 on the way
     time   slots on node 1 to 7                       what happens
   0.00 s   2731 2730 2731 2731 2730 2731    0   node 7 joins
   1.00 s   2723 2730 2731 2731 2730 2731    8   GET cart:53 -> node 3, 250 us
  47.61 s   2341 2730 2731 2731 2730 2731  390   node 1 has given its share
  98.63 s   2341 2340 2703 2731 2730 2731  808   slot 7829 arrives
 100.00 s   2341 2340 2692 2731 2730 2731  819   GET cart:53 -> node 3: MOVED -> node 7, 500 us
 101.00 s   2341 2340 2684 2731 2730 2731  827   GET cart:53 -> node 7, 250 us
 285.64 s   2341 2340 2341 2341 2340 2341 2340   the last slot arrives
```

- **At 1 s** the old map is still right for this slot.
- **At 100 s** node 3 answers `MOVED`. The laptop pays one extra question and corrects one line of its map, and the next `GET` takes one question again. Our laptop is simple. The specification says it's often best to fetch the whole map again after a `MOVED`, because probably more than one slot has moved. The command for it is `CLUSTER SHARDS`, new in Redis 7.0. The older `CLUSTER SLOTS` still works, but it's deprecated. [[4]](#r4) Here it's 819 by then.
- **`cart:42`** is never touched. Slot 15,749 lies below the last 390 of node 6, which begin at 15,994.

We let each slot change its owner in one moment. In truth a slot takes a while to copy, and carts change in the meantime. Which node answers then, and how a change isn't lost, is the subject of [Rebalancing & Resharding](../../shard-operations/rebalancing-resharding/README.md). A real move is also slowed down on purpose, because the same nodes serve customers.

<a id="sl-10"></a>
## `SL-10` CRC16 & MOVED on the Wire
<!-- Slots at Work |  | The first letter bit by bit, and the bytes of a question that goes to the wrong node -->
A birthday is known. A slot has to be computed, and every program has to do it to the last bit in the same way.

CRC16 keeps a number of 16 bits, zero at the start. For each letter it mixes the letter into the upper eight bits. Then it shifts everything to the left eight times. Whenever a 1 falls out at the left end, it flips the bits of the fixed pattern `0x1021`. (`0x` marks a number written in base 16. Its digits are 0 to 9 and then a to f, sixteen in all, and each stands for four bits. To flip a bit where the pattern has a 1 is called XOR.) The specification names all of this, and a value for testing: `123456789` has to give `31C3`. [[4]](#r4)

![The seven letters of cart:42 become 16 bits, 0111110110000101. The first two are dropped, the last 14 are 15,749](./figures/bits.svg)
*Figure 13: The remainder by 16,384 = 2¹⁴ is nothing but the last 14 bits. Computed by wire.py.*

```text
$ python3 wire.py
'c' = 0x63   0110001100000000
shift 1   1100011000000000
shift 2   1001110000100001  a 1 fell out: XOR 0x1021
shift 3   0010100001100011  a 1 fell out: XOR 0x1021
shift 4   0101000011000110
shift 5   1010000110001100
shift 6   0101001100111001  a 1 fell out: XOR 0x1021
shift 7   1010011001110010
shift 8   0101110011000101  a 1 fell out: XOR 0x1021
after each letter: 5cc5 22fe a4f5 3e7d 3d84 1529 7d85
0x7d85 = 0111110110000101, without the first two bits 11110110000101 = 15749
ask   b'*3\r\n$7\r\nCLUSTER\r\n$7\r\nKEYSLOT\r\n$7\r\ncart:42\r\n'
reply b':15749\r\n'
ask   b'*2\r\n$3\r\nGET\r\n$7\r\ncart:53\r\n' to node 3
reply b'-MOVED 7829 10.20.7.1:6379\r\n'
heartbeat of node 6: 2048 bytes of bitmap, 2731 bits set, slot 15749 is bit 5 of byte 1968 (0xff)
```

The four lines in the middle are what goes over the network. `*3` says that three words follow, `$7` that the next one has seven letters, and `\r\n` ends each part. In `-MOVED 7829 10.20.7.1:6379` the minus marks an error, then come the slot and the address of the node that has it now.

The node computes the slot itself and doesn't believe the client. Remember that for [Hash Function Mismatch](#sl-13).

**Who keeps the map?** Every node does, and there's no central server for it. Each node tells the others in its regular messages, the heartbeats, which slots it owns, and with it goes a version number, the `configEpoch`. If two nodes claim the same slot, the others believe the higher number. A node that has taken over a slot raises its own, so node 7 wins against node 3. [[4]](#r4) So for a moment two nodes can have different maps. What that means for a write is told in [Rebalancing & Resharding](../../shard-operations/rebalancing-resharding/README.md).

<a id="sl-11"></a>
## `SL-11` Number of Slots
<!-- Slots at Work |  | Why Redis chose 16,384 and Notion 480, and what a wrong number costs -->
Amara didn't choose 366. You have to choose, once, and for a long time. Two forces pull.

**Too few slots make uneven nodes**, because a slot can't be cut:

| Slots | 6 nodes: fullest above average | 7 nodes | 100 nodes (**calc**) |
|---:|---:|---:|---:|
| 16 | 12.5 % | 31 % | 84 nodes are empty |
| 64 | 3.1 % | 9.4 % | 36 nodes are empty |
| 256 | 0.8 % | 1.2 % | 17 % |
| 1,024 | 0.2 % | 0.5 % | 7.4 % |
| 16,384 | 0.01 % | 0.02 % | 0.1 % |

One row by hand: 16 slots on 7 nodes are 2.29 each. Two nodes have to take 3, and 3 / 2.29 = 1.31.

**Too many slots cost a little everywhere.** Salvatore Sanfilippo, the author of Redis, explained his number in 2015. Each heartbeat carries the sender's slots as one bit per slot. That's 16,384 / 8 = 2,048 bytes, the field `myslots` in the source. [[12]](#r12) With 65,536 slots it would be 8 KB. He didn't expect clusters of more than 1,000 nodes, and 16 slots for each seemed enough. [[3]](#r3) In the documentation's example, 100 nodes with a timeout of 60 s send 330 pings a second. [[4]](#r4) With the answers that's 660 messages and 1.4 MB/s of bits, or 5.4 MB/s with 65,536 slots (**calc**).

**The number may want many divisors.** Notion cut its PostgreSQL tables into 480 pieces, because 32, 40 or 48 machines can share them evenly. With 512 the step after 32 would have been 64. [[13]](#r13) [Choosing a Shard Key](../../shard-operations/choosing-a-shard-key/README.md) tells the whole case. With 16,384 slots this matters little, as [exercise 2](#by-18) shows.

A rule that covers both forces: at least ten times as many slots as you'll ever have nodes, which keeps the fullest node less than 10 % above the average, and so many that one slot moves in seconds and not in hours.

| System | Slots | Hash | Can the number change? |
|---|---|---|---|
| Redis Cluster 8.12, Valkey 9.2 [[2]](#r2)[[5]](#r5) | 16,384 | CRC16 | no, a constant in the source |
| Kafka 4.4 [[6]](#r6)[[11]](#r11) | chosen per topic | murmur2 in the Java producer | only upwards, and keys change their partition |
| Couchbase 8.0 [[10]](#r10) | 1,024 with the storage engine Couchstore, 128 or 1,024 with Magma. On macOS 64 | CRC32 | chosen when the bucket is created |
| Cassandra 5.0 [[9]](#r9) | none. 16 points per node on a ring | Murmur3 | the points come and go with the nodes |

**A wrong number is Bastian's stamp again.** If the slots are too few, every key has to be divided by a new number. A Kafka topic that grows from 64 to 72 partitions sends 88.9 % of its keys to another partition, from 64 to 128 it's half (**calc**, moved.py). Kafka leaves the old events where they are, and its manual warns of that. [[11]](#r11) So two events of one cart can lie in two partitions, and nobody promises their order any more.

<a id="sl-12"></a>
## `SL-12` Hash Uniformity
<!-- Slots at Work |  | When dice are even: 100 million carts, and 100 large ones -->
Birthdays come out even because there are 36,600 people. In a family of four they don't. A hash behaves like dice, and what counts is how many keys are thrown.

```text
$ python3 even.py
100 million keys on 16,384 slots
  numbered carts    average 6104  standard deviation  174  emptiest 5806  fullest 6370
  thrown with dice  average 6104  standard deviation   79  emptiest 5816  fullest 6403
  numbered carts on 6 nodes: the fullest is 0.01% above average
heavy keys on 6 nodes, 20,000 throws each
     keys  average   fullest node  above average  by the rule  a node with none
       20      3.3            5.8          73.6%        69.4%             15.4%
      100     16.7           22.0          32.0%        31.0%              0.0%
    1,000    166.7          183.1           9.8%         9.8%              0.0%
   10,000   1666.7         1718.9           3.1%         3.1%              0.0%
  100,000  16666.7        16829.9           1.0%         1.0%              0.0%
1,000,000 166666.7       167185.4           0.3%         0.3%              0.0%
```

**Many keys are even.** The numbered carts lie between 5,806 and 6,370 per slot. That's not quite like dice, whose spread is √(6,104) = 78: a CRC of numbers that differ in one digit makes a regular pattern. It does no harm here. A node adds up 2,731 slots, and the fullest one is 0.01 % above the average.

**Few keys never are.** Suppose 100 business customers make most of the load. They're 100 dice, whatever else is stored. The fullest of six nodes then gets 22 of them on average instead of 16.7, so 32 % more than its share.

![A curve that falls from 70 percent at 20 keys to 32 at 100, 10 at 1,000, 3 at 10,000 and 1 at 100,000. The measured points lie on it, only the first is a little higher](./figures/heavy.svg)
*Figure 14: The surplus of the fullest node depends on the number of keys that carry the load. A thousand times more keys make it about 32 times smaller. Computed by even.py.*

The rule in the graph: for k keys of similar weight on n nodes the counts scatter by √(k/n), and the fullest of six lies 1.27 times that above the average. For 100 keys: 1.27 × √(6/100) = 31 %. These are averages over many throws. Your cluster throws once, and it can be worse.

So count the things that carry the load, not the rows. And one single key that gets a third of all questions sits in one slot on one node, with any hash. That's the subject of [Hot Partitions](../../shard-operations/hot-partitions/README.md).

<a id="sl-13"></a>
## `SL-13` Hash Function Mismatch
<!-- Slots at Work |  | Two programs, two hashes, no error, and data that seems lost -->
Mr. Renner's card isn't lost. It lies where another clerk's reading put it. If two programs hash the same key in two ways, both work without an error, and neither finds what the other one wrote.

For Kafka that's what you get if you change nothing. The Java producer hashes the key with a function called murmur2. [[6]](#r6) The library librdkafka, on which Confluent's clients for Python, Go and .NET are built, takes CRC32. [[7]](#r7)[[8]](#r8) Here are both on a topic with 64 partitions:

```text
$ python3 two_clients.py
cart:42: Java partition 52, librdkafka partition 44
cart:43: Java partition  5, librdkafka partition 58
cart:44: Java partition 57, librdkafka partition 25
the same partition in both: 1580 of 100,000. By pure chance: 1562
absolute value instead of a cleared sign bit: another partition for 48624 of 100,000
```

Only 1.6 % agree, and that's chance: one in 64. What follows is quiet.

- **The order of one cart is gone.** "Milk added" lies in partition 52, "cart paid" in 44. Two programs read them, and nothing says which came first.
- **A join finds no partner.** Whoever puts carts and payments together reads partition 52 of both topics, and expects the same carts in both.
- **"The last value of each key" exists twice**, once per partition.

The repair is one setting in librdkafka: `partitioner=murmur2_random`. Its documentation calls that equivalent to the Java producer's default. [[8]](#r8) Set it before the first event. In a topic that has data, the switch itself moves 63 of 64 keys, so it needs the same care as a new number of partitions.

**Who notices?** That depends on who computes the slot a second time. A Redis node does, and answers `MOVED`. A client with a wrong hash still gets every cart, only with an extra trip for five of six. A Kafka broker takes the partition that the producer names. Where the server doesn't check, a test has to: write "`cart:42` is in partition 52 of 64" into the tests of *every* service that writes to the topic.

**The hash may agree and the remainder not.** In Java murmur2 can be negative, and there the remainder of a negative number is negative too. Kafka clears the bit of the sign first. [[6]](#r6) Whoever takes the absolute value instead gets another partition for nearly half of the keys, as the last line of the output shows.

**An event without a key has no hash.** Both producers then pick a partition themselves and stay with it for a while, so that more events travel together. [[6]](#r6)[[8]](#r8) The events of one cart can end up anywhere, so each of them needs the cart as its key.

**The hash may agree and the bytes not.** The number 42 as text is `34 32`, as a number of four bytes `00 00 00 2a`. That's 5/7 once more: before two programs can agree on the hash, they have to agree on how the key is written.

<a id="rc-14"></a>
## `RC-14` KafkaJS, 2019 to 2022
<!-- Real Cases | Two hashes for one key | How a loop and a multiplication gave the same key two partitions -->
KafkaJS is a Kafka client for JavaScript. Its hash was based on Java's murmur2 [[15]](#r15), so one would expect the same partition for the same key. It wasn't.

**What people saw.** On May 8, 2019, a user reported that a Java and a JavaScript program sent the same key to different partitions. That broke their joins. They had taken both functions out and compared them: "The code looks the same, but results differ." For the key `100:48069` and 12 partitions, Java said 9 and KafkaJS said 6. Their way around it was to send all events from KafkaJS through a Java producer once more. [[14]](#r14)

**What happened inside.** The answer came on the same day and named two causes. [[15]](#r15) Murmur2 cuts the key into blocks of four letters and multiplies each into the result.

![The nine letters of 100:48069. Java makes two blocks of four, and the 9 is the rest. The old KafkaJS makes a third block of 9, 0, 0, 0 and then takes the 9 once more as the rest](./figures/blocks.svg)
*Figure 15: 9 / 4 is 2 in Java, where whole numbers are divided into whole numbers. In JavaScript it's 2.25, and a loop that runs while i is below 2.25 runs three times.*

- **The loop.** Nine letters are 2.25 blocks in JavaScript. The third round of the loop reads past the end and mixes in a block that doesn't exist.
- **The multiplication.** Two numbers of 31 bits have a product of up to 62 bits. Java keeps the lowest 32 bits of it. A number in JavaScript keeps the *highest* 53, and rounds the rest away. The lowest bits are the ones the hash needs.

Which of the two did the damage? We took the old function and repaired one cause at a time:

```text
$ python3 kafkajs.py
100:48069: partition of 12 with Java 9, with the old KafkaJS 6
cart:42: partition of 64 with Java 52, with the old KafkaJS 36
same partition as Java, 9,000 keys per row
letters in the key      as it was  blocks repaired  products repaired  both
 9, cart:1000 on          1.3 %           1.6 %           1.4 %         100.0 %
10, cart:10000 on         1.6 %           1.7 %           1.4 %         100.0 %
11, cart:100000 on        1.6 %           1.5 %           1.8 %         100.0 %
12, cart:1000000 on       1.4 %           1.4 %         100.0 %         100.0 %
```

With a key of 9, 10 or 11 letters, either cause alone ruins it. With 12 letters the blocks come out even, and only the products matter. The project's guide says that the partitions differ "in some circumstances". For our carts that's nearly all of them: the 1.6 % that agree are chance.

**What was changed.** Not the default, at first. On May 13, 2019, version 1.8.0 added a second function under the name `JavaCompatiblePartitioner`, to be chosen by hand. On May 6, 2022, version 2.0.0 made it the default and kept the old one as `LegacyPartitioner`. [[16]](#r16) The guide marks this with two alarm lights, because an update of the library now moves nearly every key to another partition. Whoever needs the old places has to ask for the old function. [[17]](#r17)

**The lesson.** A wrong hash that's in use can't simply be repaired. The mistake has become part of where the data lies. Testing with a few keys from the other program would have found it on the first day, and the tests of Kafka itself have a list of them. [[18]](#r18)

In the town: a clerk has read the day first for years. If he starts reading the month first tomorrow, all his old cards are in the wrong box.

<a id="rc-15"></a>
## `RC-15` Enum Hashes in PostgreSQL, 2023
<!-- Real Cases |  | A backup that couldn't be restored, because the same word had another number -->
PostgreSQL can cut a table into partitions by a hash. This time there was one program and one function, and still two hashes.

**What people saw.** A table was partitioned by the hash of an *enum* column, a type whose few allowed words you define yourself, such as `open`, `paid` and `sent`. A backup of it, made with the tool `pg_dump`, usually couldn't be loaded into a new database. [[19]](#r19)

**What happened inside.** An enum value is stored as a number, which the database gives it when the type is created. The hash is taken from that number and not from the word. [[20]](#r20) In a new database the words get new numbers. The backup had saved each partition by itself, "these rows go into `orders_0`", and the new database computed that they belong elsewhere.

```mermaid
flowchart LR
    W["the word open"] --> A["old database:<br/>its number there"]
    W --> B["new database:<br/>another number"]
    A -->|"hash % 4"| P0["orders_0"]
    B -->|"hash % 4"| P1["orders_1"]
```
*Figure 16: The function is the same. What goes into it isn't.*

You can see it on one server with two databases. This program makes the same table in both, but in the second one another type was created first:

```text
$ python3 enum_hash.py
old_shop: open in orders_0, paid in orders_1, sent in orders_0, returned in orders_0
new_shop: open in orders_1, paid in orders_1, sent in orders_2, returned in orders_0
load 'open' into orders_0 of the new shop:
  ERROR:  new row for relation "orders_0" violates partition constraint
pg_dump 17 writes: COPY public.orders (id, status)
```

`open` and `sent` have changed their partition, `paid` and `returned` stayed by luck. A row that's loaded straight into its old partition is refused. That's the good outcome: PostgreSQL checks.

**What was changed.** The numbers stayed as they are. Since the releases of May 11, 2023, such as 15.3 and 14.8, `pg_dump` writes such tables differently: it loads the rows into the table as a whole, `orders`, and each row finds its partition anew. [[19]](#r19) The last line shows it. Before that, the option `--load-via-partition-root` did the same by hand. The repair is in `pg_dump`, so a backup that was made without either still has the problem.

**The lesson.** Ask of every hash what really goes into it. A number that a machine gives out, an address in memory, a language setting or a random start value is another one somewhere else.

In the town: the cards were sorted by the number of the membership card, and the new town gave out new numbers.

# Build your own
A cluster in one process: a hash, a map, seven nodes that say `MOVED`, and hash tags. You need Python 3.9 or newer and nothing else. Save each program under the name in its heading, all in one folder, and start it from there with the command above its output.

<a id="by-16"></a>
## `BY-16` Cluster in Four Steps
<!-- Build Your Own | From one key to seven nodes | A map of slots, a seventh node, clients with old maps, and tags -->
**Step 1, `step1.py`: from the key to the node.** The hash, the slot, and a list of slots for each node. The `assert` line is a test: the specification says that `123456789` gives 31C3, so a typing mistake in the hash stops the program at once. `<<` shifts bits to the left, `^` flips bits, `&` keeps some of them.

```python
# Step 1: a key becomes a slot by a rule that never changes, and the slot has a node by a list that may.
def crc16(data):                            # the hash of Redis Cluster, bit by bit
    crc = 0
    for byte in data:
        crc ^= byte << 8
        for _ in range(8):
            crc = (crc << 1 ^ (0x1021 if crc & 0x8000 else 0)) & 0xFFFF
    return crc

def slot(key):
    return crc16(key.encode()) % 16384

def even_list(nodes, slots=16384):          # {node: its slots}, all nearly the same number
    edge = [round(i * slots / nodes) for i in range(nodes + 1)]
    return {i + 1: list(range(edge[i], edge[i + 1])) for i in range(nodes)}

def node_of(s, the_list):
    return next(node for node, slots in the_list.items() if s in slots)

SIX = even_list(6)
if __name__ == "__main__":
    assert crc16(b"123456789") == 0x31C3    # the check value in the specification
    for node, slots in SIX.items():
        print(f"node {node}: slots {slots[0]:5} to {slots[-1]:5}, that's {len(slots)}")
    for key in "cart:42", "cart:43", "cart:44":
        print(f"{key} -> crc16 {crc16(key.encode()):5} -> slot {slot(key):5} -> node {node_of(slot(key), SIX)}")
```

```text
$ python3 step1.py
node 1: slots     0 to  2730, that's 2731
node 2: slots  2731 to  5460, that's 2730
node 3: slots  5461 to  8191, that's 2731
node 4: slots  8192 to 10922, that's 2731
node 5: slots 10923 to 13652, that's 2730
node 6: slots 13653 to 16383, that's 2731
cart:42 -> crc16 32133 -> slot 15749 -> node 6
cart:43 -> crc16 28068 -> slot 11684 -> node 5
cart:44 -> crc16  7491 -> slot  7491 -> node 3
```

**Step 2, `step2.py`: a seventh node.** Bastian's rule and Amara's list side by side. The last line of the program makes sure that no slot is lost and none has two nodes.

```python
# Step 2: a seventh node joins. The short rule divides by the number of nodes, the list gives away a few slots.
from step1 import SIX, node_of, slot

def short_rule(s, nodes):                   # the remainder, and remainder 0 is the last node
    return s % nodes or nodes

def add_node(the_list):                     # the new node takes the last slots of each old one
    slots = sum(len(s) for s in the_list.values())
    share, extra = divmod(slots, len(the_list) + 1)
    new, taken = {}, []
    order = sorted(the_list, key=lambda n: -len(the_list[n]))   # the longest lists keep the odd slot
    keep = {n: share + (i < extra) for i, n in enumerate(order)}
    for n, own in the_list.items():
        new[n], taken = own[:keep[n]], taken + own[keep[n]:]
    return {**new, len(the_list) + 1: taken}

SEVEN = add_node(SIX)
if __name__ == "__main__":
    by_rule = sum(short_rule(s, 6) != short_rule(s, 7) for s in range(16384))
    by_list = len(SEVEN[7])
    print(f"short rule: {by_rule:6} of 16384 slots change their node, {by_rule / 16384:.1%}")
    print(f"list:       {by_list:6} of 16384 slots change their node, {by_list / 16384:.1%}")
    print("slots per node with the list:", *[len(s) for s in SEVEN.values()])
    for key in "cart:42", "cart:43", "cart:44":
        s = slot(key)
        print(f"{key}: short rule {short_rule(s, 6)} -> {short_rule(s, 7)}, "
              f"list {node_of(s, SIX)} -> {node_of(s, SEVEN)}")
    assert sorted(sum(SEVEN.values(), [])) == list(range(16384))   # no slot is lost, none has two nodes
```

```text
$ python3 step2.py
short rule:  14041 of 16384 slots change their node, 85.7%
list:         2340 of 16384 slots change their node, 14.3%
slots per node with the list: 2341 2340 2341 2341 2340 2341 2340
cart:42: short rule 5 -> 6, list 6 -> 6
cart:43: short rule 2 -> 1, list 5 -> 5
cart:44: short rule 3 -> 1, list 3 -> 3
```

**Step 3, `step3.py`: nodes that store and check.** The phone fills the cluster, node 7 joins, and the laptop still has the old list.

```python
# Step 3: nodes that store carts and check the slot, and a client that still has the old list.
from step1 import SIX, node_of, slot
from step2 import SEVEN

class Node:
    def __init__(self, number, the_list):
        self.number, self.the_list, self.carts = number, the_list, {}

    def ask(self, command, key, value=None):
        owner = node_of(slot(key), self.the_list)
        if owner != self.number:                    # not my slot: say who has it
            return f"MOVED {slot(key)} {owner}"
        if command == "SET":
            self.carts[key] = value
            return "OK"
        return self.carts.get(key, "nothing here")

class Client:
    def __init__(self, nodes, the_list):
        self.nodes = nodes                          # its own copy of the list: slot -> node
        self.mine = {s: n for n, slots in the_list.items() for s in slots}

    def ask(self, command, key, value=None):
        asked = [self.mine[slot(key)]]
        answer = self.nodes[asked[0]].ask(command, key, value)
        while str(answer).startswith("MOVED"):
            _, s, n = answer.split()
            self.mine[int(s)] = int(n)              # correct one line of the list
            asked.append(int(n))
            answer = self.nodes[int(n)].ask(command, key, value)
        return answer, asked

def cluster(the_list):
    return {n: Node(n, the_list) for n in the_list}

def switch(nodes, new_list):                        # copy the carts of the moved slots, then change the list
    for n in new_list:
        nodes.setdefault(n, Node(n, new_list))
    carried = 0
    for node in list(nodes.values()):
        for key in list(node.carts):
            owner = node_of(slot(key), new_list)
            if owner != node.number:
                nodes[owner].carts[key] = node.carts.pop(key)
                carried += 1
        node.the_list = new_list
    return carried

if __name__ == "__main__":
    nodes = cluster(SIX)
    phone, laptop = Client(nodes, SIX), Client(nodes, SIX)
    for i in range(1000):
        phone.ask("SET", f"cart:{i}", f"things of {i}")
    print("carts per node:", *[len(n.carts) for n in nodes.values()])
    print("carried to node 7:", switch(nodes, SEVEN), "of 1000")
    for key in "cart:42", "cart:53", "cart:53":
        answer, asked = laptop.ask("GET", key)
        print(f"laptop: GET {key} -> asks node {', then '.join(map(str, asked))} -> {answer}")
    assert all(laptop.ask("GET", f"cart:{i}")[0] == f"things of {i}" for i in range(1000))
    print("all 1000 carts found with the old list")
```

```text
$ python3 step3.py
carts per node: 175 163 162 169 161 170
carried to node 7: 134 of 1000
laptop: GET cart:42 -> asks node 6 -> things of 42
laptop: GET cart:53 -> asks node 3, then 7 -> things of 53
laptop: GET cart:53 -> asks node 7 -> things of 53
all 1000 carts found with the old list
```

The first question for `cart:53` goes to node 3 and then to 7, the second one straight to 7. `cart:42` never needed a second trip. Of 1,000 carts 134 were carried, 13.4 %. The rule says 14.3 %, and with only 1,000 carts the dice show.

**Step 4, `step4.py`: hash tags.** The family gets one birthday.

```python
# Step 4: hash tags. Only the text between the first { and the next } goes into the hash.
import step1, step3
from step1 import SIX, crc16, node_of

def slot(key):
    start = key.find("{")
    if start >= 0:
        end = key.find("}", start + 1)
        if end > start + 1:                         # {} with nothing inside doesn't count
            key = key[start + 1:end]
    return crc16(key.encode()) % 16384

def together(*keys):                                # one change to several keys needs one slot
    return "OK" if len({slot(k) for k in keys}) == 1 else "CROSSSLOT"

if __name__ == "__main__":
    for key in ("cart:42", "cart:42:coupon", "cart:42:items", "cart:42:total",
                "{cart:42}:coupon", "{cart:42}:items", "{cart:42}:total", "foo{}{bar}", "foo{bar}{zap}"):
        print(f"{key:17} slot {slot(key):5}  node {node_of(slot(key), SIX)}")
    print("without tags:", together("cart:42", "cart:42:coupon", "cart:42:items"))
    print("with tags:   ", together("cart:42", "{cart:42}:coupon", "{cart:42}:items"))
    assert slot("foo{}{bar}") == step1.slot("foo{}{bar}") and slot("foo{bar}{zap}") == step1.slot("bar")
    wide = [node_of(slot("{shop}:cart:%d" % i), SIX) for i in range(1000)]
    print("1000 carts with the tag {shop}: carts per node", *[wide.count(n) for n in SIX])
```

```text
$ python3 step4.py
cart:42           slot 15749  node 6
cart:42:coupon    slot  3600  node 2
cart:42:items     slot  6635  node 3
cart:42:total     slot 11155  node 5
{cart:42}:coupon  slot 15749  node 6
{cart:42}:items   slot 15749  node 6
{cart:42}:total   slot 15749  node 6
foo{}{bar}        slot  8363  node 4
foo{bar}{zap}     slot  5061  node 2
without tags: CROSSSLOT
with tags:    OK
1000 carts with the tag {shop}: carts per node 0 1000 0 0 0 0
```

The last line is the factory: one tag for everything, one node for everything.

<a id="by-17"></a>
## `BY-17` Break It
<!-- Build Your Own |  | What a second hash does to nodes that check, and to nodes that trust -->
Now a second program joins, written by somebody who took CRC-32, which is a good hash as well. First the nodes check the slot, as Redis does. Then they store whatever comes, as a Kafka broker does. Save it as `break1.py`.

```python
# Break it: a second client uses another hash. First with nodes that check the slot, then with nodes that don't.
import zlib
from step1 import SIX, node_of, slot
from step3 import Client, Node, cluster

def other_slot(key):                                # CRC-32 instead of CRC-16, also a good hash
    return zlib.crc32(key.encode()) % 16384

class OtherClient(Client):
    def ask(self, command, key, value=None):
        first = self.mine[other_slot(key)]
        answer = self.nodes[first].ask(command, key, value)
        if str(answer).startswith("MOVED"):
            return self.nodes[int(answer.split()[2])].ask(command, key, value), 2
        return answer, 1

class TrustingNode(Node):
    def ask(self, command, key, value=None):        # stores whatever comes
        if command == "SET":
            self.carts[key] = value
            return "OK"
        return self.carts.get(key, "nothing here")

if __name__ == "__main__":
    for kind in Node, TrustingNode:
        nodes = {n: kind(n, SIX) for n in SIX}
        phone, laptop = Client(nodes, SIX), OtherClient(nodes, SIX)
        for i in range(1000):
            phone.ask("SET", f"cart:{i}", "milk")
        got = [laptop.ask("GET", f"cart:{i}") for i in range(1000)]
        found = sum(answer == "milk" for answer, trips in got)
        print(f"{kind.__name__:12} carts found {found:4} of 1000, questions asked {sum(t for a, t in got)}")
    print("cart:42 is on node", node_of(slot("cart:42"), SIX), "- the laptop looks on node", node_of(other_slot("cart:42"), SIX))
    laptop.ask("SET", "cart:42", "eggs")
    print("after the laptop writes too:", {n: node.carts["cart:42"] for n, node in nodes.items() if "cart:42" in node.carts})
```

```text
$ python3 break1.py
Node         carts found 1000 of 1000, questions asked 1835
TrustingNode carts found  165 of 1000, questions asked 1000
cart:42 is on node 6 - the laptop looks on node 2
after the laptop writes too: {2: 'eggs', 6: 'milk'}
```

- **Nodes that check** save the day. All carts are found, but 835 of 1,000 questions went to the wrong node first. If your cluster answers with many `MOVED` although no slot moves, this may be the reason.
- **Nodes that trust** find 165 of 1,000, the one in six that both hashes send to the same node by chance. There's no error, only "nothing here".
- **After one write by the laptop** there are two carts number 42, one with milk and one with eggs. From now on nobody can say which one is right.

<a id="by-18"></a>
## `BY-18` Exercises
<!-- Build Your Own |  | Two more nodes, 480 against 512 slots, and a split that mixes nothing -->
The answers are programs too: `ex1.py`, `ex2.py` and `ex3.py`, in the same folder.

**1. (easy)** You need eight nodes instead of six. Add them one after the other with `add_node`. How many slots move? How many would move if both came at once? Guess first.

<details><summary>Answer</summary>

```python
# Exercise 1: from 6 to 8 nodes, one after the other or at once. How many slots move?
from step1 import SIX, node_of
from step2 import add_node, short_rule
seven = add_node(SIX)
eight = add_node(seven)
at_once = sum(short_rule(s, 6) != short_rule(s, 8) for s in range(16384))
where = lambda the_list: {s: n for n, slots in the_list.items() for s in slots}
a, b, c = where(SIX), where(seven), where(eight)
print("list, 6 to 7 to 8: moves", sum(a[s] != b[s] for s in a) + sum(b[s] != c[s] for s in a),
      "- slots that moved twice:", sum(a[s] != b[s] and b[s] != c[s] for s in a))
print("list, 6 to 8 at once would need", round(16384 * 2 / 8))
print("short rule, 6 to 8:", at_once)
```

```text
$ python3 ex1.py
list, 6 to 7 to 8: moves 4388 - slots that moved twice: 292
list, 6 to 8 at once would need 4096
short rule, 6 to 8: 12286
```

One after the other moves 2,340 + 2,048 = 4,388 slots, and 292 of them travel twice: first to node 7, then on to node 8. At once it's a quarter of all, 4,096. So plan a growth in one go if you know its end. The short rule moves 75 % here, three times as much.

</details>

**2. (medium)** Notion took 480 pieces and not 512. For how many of the cluster sizes from 1 to 100 does each number come out even? And does Redis suffer from its power of two?

<details><summary>Answer</summary>

```python
# Exercise 2: with how many nodes can 480, 512 and 16,384 pieces be shared so that all have the same?
for pieces in 480, 512, 16384:
    fits = [n for n in range(1, 101) if pieces % n == 0]
    uneven = lambda n: -(-pieces // n) / (pieces / n) - 1          # fullest node above the average
    worst = max(range(1, 101), key=uneven)
    print(f"{pieces:6} pieces: even with {len(fits)} of the numbers 1 to 100: {fits}")
    print(f"{'':6} 48 nodes: fullest {uneven(48):.1%} above average. Worst up to 100 nodes: {worst} with {uneven(worst):.1%}")
```

```text
$ python3 ex2.py
   480 pieces: even with 20 of the numbers 1 to 100: [1, 2, 3, 4, 5, 6, 8, 10, 12, 15, 16, 20, 24, 30, 32, 40, 48, 60, 80, 96]
       48 nodes: fullest 0.0% above average. Worst up to 100 nodes: 95 with 18.8%
   512 pieces: even with 7 of the numbers 1 to 100: [1, 2, 4, 8, 16, 32, 64]
       48 nodes: fullest 3.1% above average. Worst up to 100 nodes: 100 with 17.2%
 16384 pieces: even with 7 of the numbers 1 to 100: [1, 2, 4, 8, 16, 32, 64]
       48 nodes: fullest 0.2% above average. Worst up to 100 nodes: 91 with 0.5%
```

480 comes out even with 20 sizes, 512 with 7. With 48 nodes, 512 pieces leave the fullest node 3.1 % above the average. 16,384 has the same 7 sizes, but its pieces are so small that the fullest node is never more than 0.5 % above. Few pieces need a clever number, many pieces don't.

</details>

**3. (hard)** You chose 64 pieces, and they've become too large. How can you go to 128 so that each piece only splits in two, and no key lands anywhere else? Prove it with 100,000 carts.

<details><summary>Answer</summary>

```python
# Exercise 3: 64 pieces are too few. Go to 128 without mixing everything: each piece splits in two.
from step1 import crc16
keys = [f"cart:{i}" for i in range(100_000)]
moves, wrong = 0, 0
for key in keys:
    h = crc16(key.encode())
    old, new = h % 64, h % 128
    moves += old != new
    wrong += new not in (old, old + 64)             # one more bit of the hash decides
print(f"changed their piece: {moves / len(keys):.1%}, landed anywhere else than in p or p + 64: {wrong}")
assert wrong == 0
```

```text
$ python3 ex3.py
changed their piece: 50.0%, landed anywhere else than in p or p + 64: 0
```

The remainder by 64 is the last 6 bits of the hash, the remainder by 128 the last 7. The 6 old bits stay, and one more decides: if it's 0, the key stays in p, if it's 1, it goes to p + 64. So each piece can be split on its own node, without the network, and a half can move later. This only works if the full hash is wide enough. CRC16 has 16 bits, and 14 are in use for the slot, so Redis could double only twice.

</details>

The tables and graphs of this page come from `moved.py`, `seventh.py`, `even.py`, `wire.py`, `two_clients.py` and `town.py` (the days of Level 1). `kafkajs.py` starts `kafkajs.js` and needs Node.js, `enum_hash.py` a PostgreSQL 17 whose programs are in the folder that the variable `PGBIN` names.

# Reference
The usual misunderstandings, the words and the sources, to look up later.

<a id="rf-19"></a>
## `RF-19` What People Get Wrong
<!-- Reference | Look it up | Seven sentences that sound right -->
| Sentence | What's true |
|---|---|
| "The hash spreads the load" | it spreads keys. One cart that everybody reads stays on one node ([Hash Uniformity](#sl-12)) |
| "Modulo is bad" | the slot is a modulo too. Bad is a divisor that changes |
| "One slot per node is enough" | then a seventh node needs a seventh slot, and that's the short rule |
| "If a slot gets too full, add nodes" | a slot has one owner. Split its keys: use narrower tags |
| "Any good hash will do" | for evenness yes. But all programs need the same one, to the last bit |
| "Same value, same hash" | only if the same bytes go in ([Enum Hashes](#rc-15)) |
| "A wrong hash is a bug, so repair it" | the data lies where the wrong hash put it. A repair is a move ([KafkaJS](#rc-14)) |

<a id="rf-20"></a>
## `RF-20` Glossary
<!-- Reference |  | Terms with an everyday image -->
Key, hash, slot map, modulo and hash tag stand in the table at the end of [From Town to Computer](#id-04).

| Term | Meaning | Everyday image |
|---|---|---|
| Slot, vBucket, partition | a fixed piece of the hash range that moves as a whole | a birthday |
| CRC16, CRC32 | checksums of 16 and 32 bits, used here as a hash | the check digit of a long number |
| murmur2 | a hash made for speed and an even spread, used by Kafka | another way to shuffle |
| `MOVED` | a node's answer: this slot has another owner now | "that day is in gym 7" |
| `CROSSSLOT` | refusal of a command whose keys lie in several slots | "one family, one gym, please" |
| Partitioner | the function in a Kafka client that chooses the partition | the clerk who reads 5/7 |

<a id="rf-21"></a>
## `RF-21` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Redis 8.12.0, `src/crc16.c` [link](https://raw.githubusercontent.com/redis/redis/8.12.0/src/crc16.c) | `read` |
| <a id="r2"></a>2 | Redis 8.12.0, `src/cluster.h` [link](https://raw.githubusercontent.com/redis/redis/8.12.0/src/cluster.h) | `read` |
| <a id="r3"></a>3 | Sanfilippo, answer to "why redis-cluster use 16384 slots?", Redis issue 2576, May 12, 2015 [link](https://github.com/redis/redis/issues/2576) | `read` |
| <a id="r4"></a>4 | Redis documentation, "Redis cluster specification", read in December 2026 [link](https://redis.io/docs/latest/operate/oss_and_stack/reference/cluster-spec/), and the page of the command `CLUSTER SHARDS` [link](https://redis.io/docs/latest/commands/cluster-shards/) | `read` |
| <a id="r5"></a>5 | Valkey 9.2.0, `src/cluster.h` [link](https://raw.githubusercontent.com/valkey-io/valkey/9.2.0/src/cluster.h) | `read` |
| <a id="r6"></a>6 | Apache Kafka 4.4.0, `BuiltInPartitioner.java`, method `partitionForKey` [link](https://raw.githubusercontent.com/apache/kafka/4.4.0/clients/src/main/java/org/apache/kafka/clients/producer/internals/BuiltInPartitioner.java) | `read` |
| <a id="r7"></a>7 | librdkafka 2.16.0, `src/rdkafka_msg.c` [link](https://raw.githubusercontent.com/confluentinc/librdkafka/v2.16.0/src/rdkafka_msg.c), and the list of language bindings in its [README](https://raw.githubusercontent.com/confluentinc/librdkafka/v2.16.0/README.md) | `read` |
| <a id="r8"></a>8 | librdkafka 2.16.0, `CONFIGURATION.md`, property `partitioner` [link](https://raw.githubusercontent.com/confluentinc/librdkafka/v2.16.0/CONFIGURATION.md) | `read` |
| <a id="r9"></a>9 | Apache Cassandra 5.0.9, `conf/cassandra.yaml` [link](https://raw.githubusercontent.com/apache/cassandra/cassandra-5.0.9/conf/cassandra.yaml) | `read` |
| <a id="r10"></a>10 | Couchbase Server documentation, "vBuckets", read in December 2026 [link](https://docs.couchbase.com/server/current/learn/buckets-memory-and-storage/vbuckets.html) | `read` |
| <a id="r11"></a>11 | Apache Kafka 4.4 documentation, "Basic Kafka Operations" [link](https://kafka.apache.org/44/operations/basic-kafka-operations/) | `read` |
| <a id="r12"></a>12 | Redis 8.12.0, `src/cluster_legacy.h`, struct `clusterMsg` [link](https://raw.githubusercontent.com/redis/redis/8.12.0/src/cluster_legacy.h) | `read` |
| <a id="r13"></a>13 | Notion, "Herding elephants: Lessons learned from sharding Postgres at Notion", 2021 [link](https://www.notion.com/blog/sharding-postgres-at-notion) | `read` |
| <a id="r14"></a>14 | KafkaJS issue 357, "KafkaJS and java producer partitioning returning different results", May 8, 2019 [link](https://github.com/tulios/kafkajs/issues/357) | `read` |
| <a id="r15"></a>15 | KafkaJS pull request 358, "Make murmur2 implementation compatible with Java version" [link](https://github.com/tulios/kafkajs/pull/358), and the old function in version 2.2.4, [legacy/murmur2.js](https://raw.githubusercontent.com/tulios/kafkajs/v2.2.4/src/producer/partitioners/legacy/murmur2.js) | `read` |
| <a id="r16"></a>16 | KafkaJS 2.2.4, `CHANGELOG.md`, entries 1.8.0 and 2.0.0 [link](https://raw.githubusercontent.com/tulios/kafkajs/v2.2.4/CHANGELOG.md) | `read` |
| <a id="r17"></a>17 | KafkaJS, "Migrating to v2.0.0" [link](https://kafka.js.org/docs/migration-guide-v2.0.0) | `read` |
| <a id="r18"></a>18 | Apache Kafka 4.4.0, `UtilsTest.java`, method `testMurmur2` [link](https://raw.githubusercontent.com/apache/kafka/4.4.0/clients/src/test/java/org/apache/kafka/common/utils/UtilsTest.java) | `read` |
| <a id="r19"></a>19 | PostgreSQL, release notes of version 15.3 [link](https://www.postgresql.org/docs/release/15.3/) and of version 14.8 [link](https://www.postgresql.org/docs/release/14.8/), both May 11, 2023 | `read` |
| <a id="r20"></a>20 | PostgreSQL 17.10, `src/backend/access/hash/hashfunc.c`, function `hashenum` [link](https://raw.githubusercontent.com/postgres/postgres/REL_17_10/src/backend/access/hash/hashfunc.c) | `read` |
