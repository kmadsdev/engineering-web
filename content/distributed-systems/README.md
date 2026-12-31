# Distributed Systems
`AD-08` [Engineering Archive](../README.md)

The subjects of Distributed Systems. `plan` pages have the structure, `base` pages the facts with their sources. `deep` pages are learning paths that start from zero: a scene from real life, how it works, the deep dive, and something to build.

## Start here
The pages that most others stand on, in the order to read them: [Two Generals Problem](fundamental-limits/two-generals-problem/README.md) → [Crash-Stop & Crash-Recovery](failure-models/crash-stop-crash-recovery/README.md) → [Clock Skew & NTP](time-order/clock-skew-ntp/README.md) → [Monotonic vs Wall Clocks](time-order/monotonic-vs-wall-clocks/README.md) → [Quorums (R + W > N)](replication-mechanics/quorums/README.md) → [Hash Partitioning](sharding-strategies/hash-partitioning/README.md) → [Message Queues](messaging-models/message-queues/README.md) → [Leases](coordination-services/leases/README.md) → [Log-Based Streaming](messaging-models/log-based-streaming/README.md).

```mermaid
flowchart LR
    nAD_08_05(["✓ Two Generals Problem"])
    nAD_08_07(["✓ Crash-Stop #amp; Crash-Recovery"])
    nAD_08_13(["✓ Clock Skew #amp; NTP"])
    nAD_08_14(["✓ Monotonic vs Wall Clocks"])
    nAD_08_51(["✓ Quorums (R + W #gt; N)"])
    nAD_08_58(["✓ Hash Partitioning"])
    nAD_08_76(["✓ Message Queues"])
    nAD_08_39(["✓ Leases"])
    nAD_08_78(["✓ Log-Based Streaming"])
    nAD_08_14 --> nAD_08_39
    nAD_08_13 --> nAD_08_39
    nAD_08_76 --> nAD_08_78
```
*Figure 1: The start pages. An arrow goes from what a page needs to the pages that build on it. A check mark and a rounded box mean a finished learning path.*

## Subjects
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Subject</th>
    <th>What it answers</th>
    <th>Depth</th>
</tr></thead><tbody>
    <!-- Fundamental Limits -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Fundamental Limits</h3>
    <h8>Theory</h8></td>
    <td nowrap><code>AD-08.01</code></td><td><a href="fundamental-limits/fallacies-of-distributed-computing/README.md">Fallacies of Distributed Computing</a></td><td>Which eight silent assumptions turn a correct local program into a broken networked one</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-08.02</code></td><td><a href="fundamental-limits/cap-theorem/README.md">CAP Theorem</a></td><td>What a replica must give up while it can't hear the others, and what the theorem doesn't say</td><td>deep</td></tr>
    <tr><td nowrap><code>AD-08.03</code></td><td><a href="fundamental-limits/pacelc/README.md">PACELC</a></td><td>What consistency costs on the 99.99 % of days when nothing is broken</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-08.04</code></td><td><a href="fundamental-limits/flp-impossibility/README.md">FLP Impossibility</a></td><td>Why no consensus algorithm can promise to finish, and which assumption real ones buy back</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-08.05</code></td><td><a href="fundamental-limits/two-generals-problem/README.md">Two Generals Problem</a></td><td>Why no number of confirmations makes both sides certain, and what to build instead</td><td>deep</td></tr>
    <tr><td nowrap><code>AD-08.06</code></td><td><a href="fundamental-limits/end-to-end-argument/README.md">End-to-End Argument</a></td><td>Which checks belong at the two ends, and when a check in the middle still pays</td><td>plan</td></tr>
    <!-- Failure Models -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Failure Models</h3>
    <h8>Theory</h8></td>
    <td nowrap><code>AD-08.07</code></td><td><a href="failure-models/crash-stop-crash-recovery/README.md">Crash-Stop & Crash-Recovery</a></td><td>What a server may still promise after a restart, and which bytes have to be on disk for it</td><td>deep</td></tr>
    <tr><td nowrap><code>AD-08.08</code></td><td><a href="failure-models/byzantine-faults/README.md">Byzantine Faults</a></td><td>What to do about a component that answers wrongly instead of not answering</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-08.09</code></td><td><a href="failure-models/partial-failure/README.md">Partial Failure</a></td><td>What a caller may conclude from a missing reply, and how to design the code after it</td><td>deep</td></tr>
    <tr><td nowrap><code>AD-08.10</code></td><td><a href="failure-models/network-partitions/README.md">Network Partitions</a></td><td>What a cut looks like from each side, how often it happens, and what to test before it does</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-08.11</code></td><td><a href="failure-models/process-pauses/README.md">Process Pauses</a></td><td>How a healthy process loses 15 seconds without noticing, and how to make that harmless</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-08.12</code></td><td><a href="failure-models/split-brain/README.md">Split Brain</a></td><td>How two nodes come to believe they're the only leader, and what each defense really stops</td><td>plan</td></tr>
    <!-- Time & Order -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Time & Order</h3>
    <h8>Theory</h8></td>
    <td nowrap><code>AD-08.13</code></td><td><a href="time-order/clock-skew-ntp/README.md">Clock Skew & NTP</a></td><td>How far apart two servers' clocks are, why, and which designs that distance breaks</td><td>deep</td></tr>
    <tr><td nowrap><code>AD-08.14</code></td><td><a href="time-order/monotonic-vs-wall-clocks/README.md">Monotonic vs Wall Clocks</a></td><td>Which clock to read for a duration, a deadline or a date, in each language</td><td>deep</td></tr>
    <tr><td nowrap><code>AD-08.15</code></td><td><a href="time-order/lamport-clocks/README.md">Lamport Clocks</a></td><td>How one integer per process orders events without any clock, and what it can't tell you</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-08.16</code></td><td><a href="time-order/vector-clocks/README.md">Vector Clocks</a></td><td>How to tell an overwrite from a conflict, and how to keep the metadata small</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-08.17</code></td><td><a href="time-order/hybrid-logical-clocks/README.md">Hybrid Logical Clocks</a></td><td>How to get timestamps that respect cause and still look like the time of day</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-08.18</code></td><td><a href="time-order/bounded-clock-uncertainty/README.md">Bounded Clock Uncertainty (TrueTime)</a></td><td>How an honest error bar on a clock buys global order for a few milliseconds of waiting</td><td>plan</td></tr>
    <!-- Consistency Models -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Consistency Models</h3>
    <h8>Replica Consistency</h8></td>
    <td nowrap><code>AD-08.19</code></td><td><a href="consistency-models/linearizability/README.md">Linearizability</a></td><td>Whether a history of reads and writes could have come from one single copy, and what it costs to guarantee</td><td>deep</td></tr>
    <tr><td nowrap><code>AD-08.20</code></td><td><a href="consistency-models/sequential-consistency/README.md">Sequential Consistency</a></td><td>What is left when everyone agrees on one order but not on when it happened</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-08.21</code></td><td><a href="consistency-models/causal-consistency/README.md">Causal Consistency</a></td><td>How to keep an answer from appearing before its question, without waiting for a far region</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-08.22</code></td><td><a href="consistency-models/read-your-writes/README.md">Read-Your-Writes</a></td><td>How to make sure users see their own change, without sending every read to the leader</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-08.23</code></td><td><a href="consistency-models/monotonic-reads/README.md">Monotonic Reads</a></td><td>Why a page can show less after a refresh than before, and how to stop time from running backwards</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-08.24</code></td><td><a href="consistency-models/bounded-staleness/README.md">Bounded Staleness</a></td><td>How to promise that data is at most 5 seconds old, and what happens when that can't be kept</td><td>plan</td></tr>
    <!-- BASE -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>BASE</h3>
    <h8>Replica Consistency</h8></td>
    <td nowrap><code>AD-08.25</code></td><td><a href="base/basically-available/README.md">Basically Available</a></td><td>What a system should still do when part of its data can't be reached</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-08.26</code></td><td><a href="base/soft-state/README.md">Soft State</a></td><td>Which state may be forgotten because someone will say it again</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-08.27</code></td><td><a href="base/eventual-consistency/README.md">Eventual Consistency</a></td><td>What is promised once writes stop, how long "eventually" takes, and what to build on top</td><td>deep</td></tr>
    <!-- Conflict Handling -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Conflict Handling</h3>
    <h8>Replica Consistency</h8></td>
    <td nowrap><code>AD-08.28</code></td><td><a href="conflict-handling/last-write-wins/README.md">Last-Write-Wins</a></td><td>Why the simplest conflict rule deletes data in silence, and when that's acceptable</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-08.29</code></td><td><a href="conflict-handling/conflict-free-replicated-data-types/README.md">Conflict-Free Replicated Data Types (CRDTs)</a></td><td>Which data can be edited apart and merged later without a server deciding, and at what cost in bytes</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-08.30</code></td><td><a href="conflict-handling/operational-transformation/README.md">Operational Transformation</a></td><td>How a server rewrites an edit that was made against an older text, and why few people get it right</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-08.31</code></td><td><a href="conflict-handling/siblings-application-merges/README.md">Siblings & Application Merges</a></td><td>What to do when the store returns two values for one key and asks you which is right</td><td>plan</td></tr>
    <!-- Consensus -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Consensus</h3>
    <h8>Coordination</h8></td>
    <td nowrap><code>AD-08.32</code></td><td><a href="consensus/paxos-multi-paxos/README.md">Paxos & Multi-Paxos</a></td><td>How a majority chooses one value that no crash can undo, and how that becomes a fast log</td><td>deep</td></tr>
    <tr><td nowrap><code>AD-08.33</code></td><td><a href="consensus/raft/README.md">Raft</a></td><td>What five servers write, send and wait for so that a confirmed entry survives any two crashes</td><td>deep</td></tr>
    <tr><td nowrap><code>AD-08.34</code></td><td><a href="consensus/zab-viewstamped-replication/README.md">Zab & Viewstamped Replication</a></td><td>How two protocols older than Raft solve the same problem, and what they chose differently</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-08.35</code></td><td><a href="consensus/byzantine-fault-tolerance/README.md">Byzantine Fault Tolerance (PBFT)</a></td><td>How four servers agree although one of them lies, and what those extra rounds cost</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-08.36</code></td><td><a href="consensus/state-machine-replication/README.md">State Machine Replication</a></td><td>How a log turns an ordinary program into one that survives crashes, and which code breaks it</td><td>plan</td></tr>
    <!-- Coordination Services -->
    <tr><td rowspan="7" align="left" valign="middle">
    <h3>Coordination Services</h3>
    <h8>Coordination</h8></td>
    <td nowrap><code>AD-08.37</code></td><td><a href="coordination-services/leader-election/README.md">Leader Election</a></td><td>How one of several equal processes gets the job, keeps it, loses it, and what happens in the gap</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-08.38</code></td><td><a href="coordination-services/distributed-locks-fencing-tokens/README.md">Distributed Locks & Fencing Tokens</a></td><td>Why holding a lock proves nothing at the moment of the write, and which number fixes that</td><td>deep</td></tr>
    <tr><td nowrap><code>AD-08.39</code></td><td><a href="coordination-services/leases/README.md">Leases</a></td><td>How long both sides may trust a promise that ends by itself, when their clocks disagree</td><td>deep</td></tr>
    <tr><td nowrap><code>AD-08.40</code></td><td><a href="coordination-services/failure-detectors-heartbeats/README.md">Failure Detectors & Heartbeats</a></td><td>How long to wait before calling a node dead, and what each wrong answer costs</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-08.41</code></td><td><a href="coordination-services/gossip-protocols/README.md">Gossip Protocols</a></td><td>How a thousand nodes learn a fact in ten rounds without a list of who knows it</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-08.42</code></td><td><a href="coordination-services/coordination-stores/README.md">Coordination Stores (etcd, ZooKeeper, Consul)</a></td><td>What belongs in the few gigabytes that a whole cluster trusts, and how to keep them alive</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-08.43</code></td><td><a href="coordination-services/unique-id-generation/README.md">Unique ID Generation (Snowflake, UUIDv7, ULID)</a></td><td>How to give every row on every machine its own number without asking anyone</td><td>plan</td></tr>
    <!-- Replication Topologies -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Replication Topologies</h3>
    <h8>Replication</h8></td>
    <td nowrap><code>AD-08.44</code></td><td><a href="replication-topologies/single-leader-replication/README.md">Single-Leader Replication</a></td><td>How one server's log becomes the same data on others, and what may be missing at each moment</td><td>deep</td></tr>
    <tr><td nowrap><code>AD-08.45</code></td><td><a href="replication-topologies/multi-leader-replication/README.md">Multi-Leader Replication</a></td><td>What you gain and what breaks when the same row can be written in two places at once</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-08.46</code></td><td><a href="replication-topologies/leaderless-replication/README.md">Leaderless Replication (Dynamo-Style)</a></td><td>How a store takes writes while any node is down, and what each reader must repair in return</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-08.47</code></td><td><a href="replication-topologies/chain-replication/README.md">Chain Replication</a></td><td>How to line up copies so that reads are always fresh and the leader sends each byte once</td><td>plan</td></tr>
    <!-- Replication Mechanics -->
    <tr><td rowspan="9" align="left" valign="middle">
    <h3>Replication Mechanics</h3>
    <h8>Replication</h8></td>
    <td nowrap><code>AD-08.48</code></td><td><a href="replication-mechanics/synchronous-vs-asynchronous-replication/README.md">Synchronous vs Asynchronous Replication</a></td><td>What a commit should wait for, in milliseconds paid and in transactions lost</td><td>deep</td></tr>
    <tr><td nowrap><code>AD-08.49</code></td><td><a href="replication-mechanics/replication-logs/README.md">Replication Logs</a></td><td>What exactly is sent to a replica, statements, pages or rows, and what each choice makes impossible</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-08.50</code></td><td><a href="replication-mechanics/replication-lag/README.md">Replication Lag</a></td><td>How far behind a follower is, why, and which of three numbers to believe</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-08.51</code></td><td><a href="replication-mechanics/quorums/README.md">Quorums (R + W &gt; N)</a></td><td>How many copies must answer so that a read meets the last write, and what that still doesn't give</td><td>deep</td></tr>
    <tr><td nowrap><code>AD-08.52</code></td><td><a href="replication-mechanics/read-repair-anti-entropy/README.md">Read Repair & Anti-Entropy</a></td><td>How copies that drifted apart find the few different rows among a billion</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-08.53</code></td><td><a href="replication-mechanics/hinted-handoff-sloppy-quorums/README.md">Hinted Handoff & Sloppy Quorums</a></td><td>Who keeps a write for a node that is down, for how long, and whether that counts as a yes</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-08.54</code></td><td><a href="replication-mechanics/failover-promotion/README.md">Failover & Promotion</a></td><td>How a replica becomes the leader without losing confirmed writes or leaving two histories</td><td>deep</td></tr>
    <tr><td nowrap><code>AD-08.55</code></td><td><a href="replication-mechanics/geo-replication/README.md">Geo-Replication</a></td><td>What each kilometer adds to a write, how the bytes cross the ocean, and which layout fits which data</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-08.56</code></td><td><a href="replication-mechanics/tunable-consistency/README.md">Tunable Consistency</a></td><td>Which consistency level to set on this one query, and what the names really count</td><td>plan</td></tr>
    <!-- Sharding Strategies -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Sharding Strategies</h3>
    <h8>Sharding</h8></td>
    <td nowrap><code>AD-08.57</code></td><td><a href="sharding-strategies/range-partitioning/README.md">Range Partitioning</a></td><td>How to cut sorted keys into pieces that split by themselves, and why the last piece burns</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-08.58</code></td><td><a href="sharding-strategies/hash-partitioning/README.md">Hash Partitioning</a></td><td>How a hash spreads keys evenly, what that destroys, and why never to divide by the number of servers</td><td>deep</td></tr>
    <tr><td nowrap><code>AD-08.59</code></td><td><a href="sharding-strategies/consistent-hashing/README.md">Consistent Hashing</a></td><td>How to add a server and move only its fair share of the keys</td><td>deep</td></tr>
    <tr><td nowrap><code>AD-08.60</code></td><td><a href="sharding-strategies/rendezvous-hashing/README.md">Rendezvous Hashing</a></td><td>How every client picks the same server with a contest instead of a ring</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-08.61</code></td><td><a href="sharding-strategies/directory-based-sharding/README.md">Directory-Based Sharding</a></td><td>When to write down where each customer lives instead of computing it</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-08.62</code></td><td><a href="sharding-strategies/geographic-sharding/README.md">Geographic Sharding</a></td><td>How to keep each person's rows on their own continent, and what to do with rows that belong to two</td><td>plan</td></tr>
    <!-- Shard Operations -->
    <tr><td rowspan="7" align="left" valign="middle">
    <h3>Shard Operations</h3>
    <h8>Sharding</h8></td>
    <td nowrap><code>AD-08.63</code></td><td><a href="shard-operations/choosing-a-shard-key/README.md">Choosing a Shard Key</a></td><td>Which column decides where rows live, tested with your queries before it's too late to change</td><td>deep</td></tr>
    <tr><td nowrap><code>AD-08.64</code></td><td><a href="shard-operations/rebalancing-resharding/README.md">Rebalancing & Resharding</a></td><td>How to move a terabyte between servers while every row on it can still be written</td><td>deep</td></tr>
    <tr><td nowrap><code>AD-08.65</code></td><td><a href="shard-operations/hot-partitions/README.md">Hot Partitions</a></td><td>Why one shard melts while the others sleep, and how to split a key that can't be split</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-08.66</code></td><td><a href="shard-operations/shard-routing/README.md">Shard Routing</a></td><td>Who knows where a row lives, and what happens to a request that uses last minute's map</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-08.67</code></td><td><a href="shard-operations/local-vs-global-secondary-indexes/README.md">Local vs Global Secondary Indexes</a></td><td>Whether to pay for the second index on every write or on every read</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-08.68</code></td><td><a href="shard-operations/scatter-gather-queries/README.md">Scatter-Gather Queries</a></td><td>Why a query to all shards is as slow as the slowest one, and how to need fewer of them</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-08.69</code></td><td><a href="shard-operations/virtual-nodes/README.md">Virtual Nodes</a></td><td>How many points each server needs on the ring, and why more isn't always better</td><td>plan</td></tr>
    <!-- Transaction Protocols -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Transaction Protocols</h3>
    <h8>Distributed Transactions</h8></td>
    <td nowrap><code>AD-08.70</code></td><td><a href="transaction-protocols/two-phase-commit/README.md">Two-Phase Commit (2PC)</a></td><td>How two databases commit together, and who is stuck with locked rows when the coordinator dies</td><td>deep</td></tr>
    <tr><td nowrap><code>AD-08.71</code></td><td><a href="transaction-protocols/sagas/README.md">Sagas</a></td><td>How to undo work that others have already seen, and which step must never be undone</td><td>deep</td></tr>
    <tr><td nowrap><code>AD-08.72</code></td><td><a href="transaction-protocols/try-confirm-cancel/README.md">Try-Confirm-Cancel (TCC)</a></td><td>When to ask each service for a reservation instead of repairing afterwards</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-08.73</code></td><td><a href="transaction-protocols/transactional-outbox/README.md">Transactional Outbox</a></td><td>How to change a row and send a message about it without ever doing only one of the two</td><td>deep</td></tr>
    <tr><td nowrap><code>AD-08.74</code></td><td><a href="transaction-protocols/transactional-inbox/README.md">Transactional Inbox</a></td><td>How a consumer processes a repeated message once, with one unique index</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-08.75</code></td><td><a href="transaction-protocols/cross-shard-commits/README.md">Cross-Shard Commits (Percolator, Spanner)</a></td><td>How databases make one transaction across many shards atomic, isolated and safe from a dead coordinator</td><td>plan</td></tr>
    <!-- Messaging Models -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Messaging Models</h3>
    <h8>Messaging</h8></td>
    <td nowrap><code>AD-08.76</code></td><td><a href="messaging-models/message-queues/README.md">Message Queues</a></td><td>How one piece of work waits safely until some worker has finished it</td><td>deep</td></tr>
    <tr><td nowrap><code>AD-08.77</code></td><td><a href="messaging-models/publish-subscribe/README.md">Publish/Subscribe</a></td><td>How one message reaches receivers that the sender has never heard of, and who pays for the slow one</td><td>deep</td></tr>
    <tr><td nowrap><code>AD-08.78</code></td><td><a href="messaging-models/log-based-streaming/README.md">Log-Based Streaming</a></td><td>Why keeping every message in order and letting readers count for themselves changes what a broker can do</td><td>deep</td></tr>
    <tr><td nowrap><code>AD-08.79</code></td><td><a href="messaging-models/consumer-groups/README.md">Consumer Groups</a></td><td>How readers divide the partitions among themselves, and why adding one can stop them all</td><td>deep</td></tr>
    <tr><td nowrap><code>AD-08.80</code></td><td><a href="messaging-models/request-reply-messaging/README.md">Request-Reply Messaging</a></td><td>How to get an answer through a system made for messages without answers</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-08.81</code></td><td><a href="messaging-models/priority-delayed-messages/README.md">Priority & Delayed Messages</a></td><td>How to let one message pass the others or wait until tomorrow in a system built for first in, first out</td><td>plan</td></tr>
    <!-- Delivery Guarantees -->
    <tr><td rowspan="8" align="left" valign="middle">
    <h3>Delivery Guarantees</h3>
    <h8>Messaging</h8></td>
    <td nowrap><code>AD-08.82</code></td><td><a href="delivery-guarantees/at-most-once-delivery/README.md">At-Most-Once Delivery</a></td><td>When losing a message is the right price for never seeing it twice</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-08.83</code></td><td><a href="delivery-guarantees/at-least-once-delivery/README.md">At-Least-Once Delivery</a></td><td>Where duplicates come from, how many to expect, and what makes them harmless</td><td>deep</td></tr>
    <tr><td nowrap><code>AD-08.84</code></td><td><a href="delivery-guarantees/exactly-once-processing/README.md">Exactly-Once Processing</a></td><td>How a system that may deliver twice produces a result as if each event had counted once, and where that ends</td><td>deep</td></tr>
    <tr><td nowrap><code>AD-08.85</code></td><td><a href="delivery-guarantees/message-ordering/README.md">Message Ordering</a></td><td>Which messages must stay in order, where order gets lost, and how to keep it without one slow line</td><td>deep</td></tr>
    <tr><td nowrap><code>AD-08.86</code></td><td><a href="delivery-guarantees/acknowledgments-visibility-timeouts/README.md">Acknowledgments & Visibility Timeouts</a></td><td>How a broker knows that work is done, and what to do when it takes longer than expected</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-08.87</code></td><td><a href="delivery-guarantees/dead-letter-queues/README.md">Dead-Letter Queues</a></td><td>When to give up on a message, what to keep with it, and how to bring it back safely</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-08.88</code></td><td><a href="delivery-guarantees/retention-replay/README.md">Retention & Replay</a></td><td>How long to keep messages, and how to read the past again without repeating its effects</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-08.89</code></td><td><a href="delivery-guarantees/consumer-lag/README.md">Consumer Lag</a></td><td>How late a consumer is in seconds, whether it will ever catch up, and what to do first</td><td>plan</td></tr>
    <!-- Brokers -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Brokers</h3>
    <h8>Messaging</h8></td>
    <td nowrap><code>AD-08.90</code></td><td><a href="brokers/apache-kafka/README.md">Apache Kafka</a></td><td>How a few machines move a gigabyte per second of events, what limits them, and when to choose something else</td><td>deep</td></tr>
    <tr><td nowrap><code>AD-08.91</code></td><td><a href="brokers/rabbitmq/README.md">RabbitMQ</a></td><td>How messages are routed, queued and pushed by RabbitMQ, and which queue type survives a crash</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-08.92</code></td><td><a href="brokers/amazon-sqs-sns/README.md">Amazon SQS & SNS</a></td><td>What a queue without servers promises, where its limits are, and what a million messages cost</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-08.93</code></td><td><a href="brokers/google-cloud-pub-sub/README.md">Google Cloud Pub/Sub</a></td><td>How a global topic without partitions works, and what its order and exactly-once options cost</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-08.94</code></td><td><a href="brokers/nats/README.md">NATS</a></td><td>How one small server moves millions of messages without storing them, and what JetStream adds</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-08.95</code></td><td><a href="brokers/apache-pulsar/README.md">Apache Pulsar</a></td><td>What a broker gains when it stores nothing itself, and what the extra layer costs</td><td>plan</td></tr>
    <!-- Log Internals -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Log Internals</h3>
    <h8>Messaging</h8></td>
    <td nowrap><code>AD-08.96</code></td><td><a href="log-internals/log-segments-offsets/README.md">Log Segments & Offsets</a></td><td>How offset 5,000,000 is found in a terabyte with two small files and one short scan</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-08.97</code></td><td><a href="log-internals/in-sync-replicas-the-high-watermark/README.md">In-Sync Replicas & the High Watermark</a></td><td>Which records can still be lost after a yes, and which number protects readers from seeing them</td><td>deep</td></tr>
    <tr><td nowrap><code>AD-08.98</code></td><td><a href="log-internals/key-based-log-compaction/README.md">Key-Based Log Compaction</a></td><td>How a log forgets old values of a key but never the last one, and what readers can rely on</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-08.99</code></td><td><a href="log-internals/idempotent-transactional-producers/README.md">Idempotent & Transactional Producers</a></td><td>How a broker recognizes a repeated batch, and how records in many partitions become visible together</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-08.100</code></td><td><a href="log-internals/broker-metadata-quorum/README.md">Broker Metadata Quorum (KRaft)</a></td><td>How Kafka keeps its own cluster state in a log, and what happens when a controller dies</td><td>plan</td></tr>
    <!-- Cluster Scheduling -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Cluster Scheduling</h3>
    <h8>Cluster Management</h8></td>
    <td nowrap><code>AD-08.101</code></td><td><a href="cluster-scheduling/cluster-managers/README.md">Cluster Managers (Borg, Mesos)</a></td><td>How ten thousand machines become one computer that runs jobs, and what it takes to keep it full</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-08.102</code></td><td><a href="cluster-scheduling/task-placement-bin-packing/README.md">Task Placement & Bin Packing</a></td><td>Which machine gets the next task, and how much of the fleet a bad rule leaves unusable</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-08.103</code></td><td><a href="cluster-scheduling/priorities-preemption/README.md">Priorities & Preemption</a></td><td>Who gets killed when the cell is full, and how to keep that from spreading</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-08.104</code></td><td><a href="cluster-scheduling/gang-scheduling/README.md">Gang Scheduling</a></td><td>Why 64 workers must start together or not at all, and what the waiting costs</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-08.105</code></td><td><a href="cluster-scheduling/data-locality/README.md">Data Locality</a></td><td>When to move the program to the data, and since when that often isn't worth it</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-08.106</code></td><td><a href="cluster-scheduling/straggler-mitigation/README.md">Straggler Mitigation (Backup Tasks)</a></td><td>When to start a second copy of a slow task, and how much of the cluster that may cost</td><td>plan</td></tr>
    <!-- Proving a Design -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Proving a Design</h3>
    <h8>Correctness</h8></td>
    <td nowrap><code>AD-08.107</code></td><td><a href="proving-a-design/safety-liveness/README.md">Safety & Liveness</a></td><td>How to state what a system must never do and what it must finally do, so that it can be tested</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-08.108</code></td><td><a href="proving-a-design/tla-plus-model-checking/README.md">TLA+ & Model Checking</a></td><td>How to find the 35-step bug in a design before anyone writes the code</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-08.109</code></td><td><a href="proving-a-design/jepsen-tests/README.md">Jepsen Tests</a></td><td>How to catch a database breaking its promise from the outside, and how to read the report</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-08.110</code></td><td><a href="proving-a-design/deterministic-simulation-testing/README.md">Deterministic Simulation Testing</a></td><td>How to run a whole cluster in one thread, break it a million times a night and replay any failure</td><td>plan</td></tr>
</tbody></table>
