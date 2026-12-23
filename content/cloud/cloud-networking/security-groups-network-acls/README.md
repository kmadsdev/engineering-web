<!-- NW-13.21 | base | M -->
# Security Groups & Network ACLs
`NW-13.21` [Cloud](../../README.md) › Cloud Services › Cloud Networking

Two filters stand between two instances. A security group sits at the network interface and remembers every connection it let through. A network ACL sits at the border of the subnet and remembers nothing. This page follows one SYN and its answer through both, computes when the memory of the first one ends, and shows why a pool of database connections that was fine for years is dead one morning after a change of instance type.

**Needs**: [Virtual Private Cloud (VPC)](../virtual-private-cloud/README.md), [Stateful Firewalls](../../../security/network-security/stateful-firewalls/README.md). **Leads to**: [Network Segmentation](../../../security/hardening/network-segmentation/README.md), [Flow Logs](../../../networking/network-troubleshooting/flow-logs/README.md), [Private Endpoints (PrivateLink)](../private-endpoints/README.md), [Connection Pooling](../../../data-storage/query-performance/connection-pooling/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Stateful Filtering -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Stateful Filtering</h3>
    <h8>One packet, eight checks</h8></td>
    <td><code>SF-01</code></td><td><a href="#sf-01">Connection Tracking Entries</a></td><td>What is written down when the SYN passes</td></tr>
    <tr><td><code>SF-02</code></td><td><a href="#sf-02">Eight-Check Packet Walk</a></td><td>Which rule or entry lets the SYN and its answer pass, check by check</td></tr>
    <tr><td><code>SF-03</code></td><td><a href="#sf-03">Silent Drops</a></td><td>How a dropped packet looks from the client, second by second</td></tr>
    <!-- Connection Tracking -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Connection Tracking</h3>
    <h8>Memory with an end</h8></td>
    <td><code>CT-04</code></td><td><a href="#ct-04">Untracked Flows & Rule Removal</a></td><td>Which connections survive the removal of their rule</td></tr>
    <tr><td><code>CT-05</code></td><td><a href="#ct-05">Tracked Connection Idle Timeout</a></td><td>Which connection pools die at night, and which keepalive repairs them</td></tr>
    <tr><td><code>CT-06</code></td><td><a href="#ct-06">Tracked Connections per Instance</a></td><td>When packets are dropped although every rule allows them</td></tr>
    <!-- Security Group Rules -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Security Group Rules</h3>
    <h8>A name instead of an address</h8></td>
    <td><code>SG-07</code></td><td><a href="#sg-07">Security Group References</a></td><td>How a group as a source turns into addresses, and across which networks</td></tr>
    <!-- Network ACLs -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Network ACLs</h3>
    <h8>A list without memory</h8></td>
    <td><code>NA-08</code></td><td><a href="#na-08">Ephemeral Ports & Rule Order</a></td><td>Why answers need their own rule, and what order does to a list</td></tr>
    <tr><td><code>NA-09</code></td><td><a href="#na-09">Network ACL Use Cases</a></td><td>When a list without memory is the better tool</td></tr>
    <!-- Rule Management -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Rule Management</h3>
    <h8>Limits, open doors, dead rules</h8></td>
    <td><code>RM-10</code></td><td><a href="#rm-10">Security Group Quotas</a></td><td>How rules per group and groups per interface limit each other</td></tr>
    <tr><td><code>RM-11</code></td><td><a href="#rm-11">Open Ports to 0.0.0.0/0</a></td><td>How many minutes a forgotten open port stays unnoticed</td></tr>
    <tr><td><code>RM-12</code></td><td><a href="#rm-12">Unused Rule Detection</a></td><td>How to delete a rule without cutting off the yearly job</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Terms and sources</h8></td>
    <td><code>RF-13</code></td><td><a href="#rf-13">Glossary</a></td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-14</code></td><td><a href="#rf-14">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Flow tuple**: Two addresses, two ports, one protocol. Everything that a filter knows about a conversation.
    - Topics: [SF-01](#sf-01)
- [L1] **Tracking entry**: One flow, its state and a timer, in a table of limited size.
    - Topics: [SF-01](#sf-01), [CT-04](#ct-04), [CT-05](#ct-05), [CT-06](#ct-06)
- [L2] **Rule**: A protocol, a port range and a peer. The peer can be another group.
    - Topics: [SG-07](#sg-07), [RM-10](#rm-10)
- [L3] **Interface**: Up to 5 groups, whose rules are added together.
    - Topics: [SF-02](#sf-02), [SF-03](#sf-03), [RM-10](#rm-10)
- [L4] **Subnet border**: A numbered list that judges each packet alone, in both directions.
    - Topics: [SF-02](#sf-02), [NA-08](#na-08), [NA-09](#na-09)
- [L5] **Organization**: Thousands of groups, one open port, and somebody who scans for it.
    - Topics: [RM-11](#rm-11), [RM-12](#rm-12)

## Reference rules
Marola is a ticket shop. Its network `mar-prod` comes from [Virtual Private Cloud (VPC)](../virtual-private-cloud/README.md).

| Parameter | Value | Origin |
|---|---|---|
| Checkout | 10.40.12.7, application subnet of zone A, 10.40.0.0/19, Linux | set |
| Orders database | 10.40.96.15, data subnet of zone B, 10.40.96.0/20, port 5432 | set |
| `sg-checkout` | in: 8080 from `sg-lb`. Out: everything to 0.0.0.0/0 | set |
| `sg-orders-db` | in: 5432 from `sg-checkout` and `sg-boxoffice`. Out: nothing | set |
| Box office, a program for the ticket desks | 12 instances with 20 database connections each = 240, group `sg-boxoffice` | set, calc |
| Its quiet time | 22:00 to 08:00 = 36,000 s, on weekends Friday 22:00 to Monday 08:00 = 208,800 s | set, calc |
| Idle limit of a tracked TCP connection | 432,000 s = 5 days, on Nitro v6 instances 350 s | [[1]](#r1) |
| First keepalive probe of Linux | after 7,200 s without traffic | [[4]](#r4) |

The two limits and the quiet time explain the failure of this page: 350 s < 36,000 s < 208,800 s < 432,000 s.

## Running example
Checkout opens a connection from 10.40.12.7:41822 to 10.40.96.15:5432. The SYN passes four checks and the answer passes four more. The box office opens the same kind of connection, uses it until 22:00 and wants to use it again at 08:00. Between these two moments nobody sends anything, and one of the two sides forgets.

<a id="sf-01"></a>
## `SF-01` Connection Tracking Entries
<!-- Stateful Filtering | One packet, eight checks | What is written down when the SYN passes -->
A filter without memory has to be told about every answer. A security group writes the connection down when it lets the first packet through, and from then on it recognizes the flow in both directions.

| Protocol | What identifies the entry | Idle limit, default | Can be set to |
|---|---|---:|---|
| TCP, established | both addresses, both ports | 432,000 s, on Nitro v6 350 s | 60 to 432,000 s |
| UDP, one direction or one question and answer | both addresses, both ports | 30 s | 30 to 60 s |
| UDP stream, more than one question and answer | both addresses, both ports | 180 s | 60 to 180 s |
| Others, such as GRE | addresses and protocol number | 600 s | no setting documented |

- **An entry beats the rules.** The orders database has no outbound rule at all, and its answers leave. They belong to a connection that an inbound rule allowed.
- **Each interface has its own entry.** Checkout's interface and the database's interface both track the flow, each with its own timer. The shorter one decides how long the connection lives.
- **Everyday image**: a doorkeeper with a guest list, who also remembers the faces of everyone who went in.

Values read on December 22, 2026. Sources: [[1]](#r1)
<!-- deepen: states of a TCP entry before and after "established" and what is known about their timers; what happens on RST and FIN; ICMP errors that belong to a tracked flow; comparison with Linux nf_conntrack entries and their size -->

<a id="sf-02"></a>
## `SF-02` Eight-Check Packet Walk
<!-- Stateful Filtering |  | Which rule or entry lets the SYN and its answer pass, check by check -->
A connection between two subnets needs a yes at eight places. Six of them come from rules, and two come from memory. If port 5432 is open and still nothing connects, look at the other seven.

```text
        checkout 10.40.12.7                                        orders database 10.40.96.15
        application subnet, zone A                                 data subnet, zone B

SYN     1 group out ----> 2 ACL out ----> 3 ACL in -----> 4 group in
 :41822   rule: all         rule 100        rule 100        rule: 5432 from sg-checkout
 to :5432 ENTRY written     5432            5432            ENTRY written

answer  8 group in <----- 7 ACL in <----- 6 ACL out <---- 5 group out
 :5432    entry             rule 100        rule 100        entry (there is no rule)
 to :41822                  32768-60999     32768-60999
```

| Check | Looks at | Marola's rule | If it's missing |
|---:|---|---|---|
| 1 | port 5432, target | all traffic out | SYN never leaves the host |
| 2 | port 5432, target | application ACL, out, 5432 to 10.40.96.0/20 | SYN never leaves the subnet |
| 3 | port 5432, source | data ACL, in, 5432 from 10.40.0.0/19 | SYN never enters the subnet |
| 4 | port 5432, group of the source | `sg-orders-db`, in | SYN reaches the host, but not the guest |
| 5 | memory | none needed | |
| 6 | port **41822**, target | data ACL, out, 32768 to 60999 | the database answers, and nobody hears it |
| 7 | port **41822**, source | application ACL, in, 32768 to 60999 | the same |
| 8 | memory | none needed | |

- **In the same subnet only 1, 4, 5 and 8 remain.** A network ACL judges packets that enter or leave the subnet, not those inside it. A service can therefore work in zone A and fail in zone B with identical security groups.
- **Checks 6 and 7 look at a port that the client picked.** This is the mechanism behind [NA-08](#na-08).
- **DNS passes by both.** Neither filter can stop questions to the resolver at the base address plus two. AWS has a separate DNS firewall for that.

A model of these rules in 50 lines, [filters.py](filters.py), prints the walk. It follows the documented behavior and isn't AWS's code. It assumes that only a SYN can create an entry ([CT-05](#ct-05) says how sure that is).

```text
1. everything right
     0 s SYN       group out: rule | acl out: rule 100 | acl in: rule 100 | group in: rule
     0 s answer    group out: entry | acl out: rule 100 | acl in: rule 100 | group in: entry
2. subnet border answers only to Windows ports
     0 s SYN       group out: rule | acl out: rule 100 | acl in: rule 100 | group in: rule
     0 s answer    group out: entry | acl out: DROP
```

In case 2 the database has accepted the SYN and sent its answer. A capture on the database shows both packets, a capture on checkout shows only its own SYN.

Sources: [[1]](#r1)[[2]](#r2)
<!-- deepen: the same walk with a load balancer in front (12 checks), through a transit gateway and with a firewall endpoint; matching flow log lines for each failed check; where the network analyzer of the provider sees the drop -->

<a id="sf-03"></a>
## `SF-03` Silent Drops
<!-- Stateful Filtering |  | How a dropped packet looks from the client, second by second -->
Neither filter tells the sender that it refused a packet. A closed port on a reachable machine answers at once with a reset. The time until the error is therefore the first diagnosis.

| What the client sees | Time | What it means |
|---|---|---|
| "connection refused" | about one round trip | the packet arrived, and nobody listens on the port |
| "connection timed out" | 131 s on a current Linux kernel, or the timeout of the client | a filter, a wrong route, or a dead host |
| connected, then the first query hangs | until the client gives up | an entry that expired, see [CT-05](#ct-05) |

The 131 s are the sum of the [retries of the SYN](../../../networking/tcp/three-way-handshake/README.md#ct-06): 4 a second apart, 6 with doubled waits, and a last wait of 64 s. A service with 220 requests per second and a client timeout of 2 s holds 440 requests that wait for nothing, so set the connect timeout yourself.

Sources: [[4]](#r4)
<!-- deepen: tcpdump of a drop against a reset; which side writes a REJECT into the flow log for each of the eight checks; the 127 s of kernels before linear SYN timeouts -->

<a id="ct-04"></a>
## `CT-04` Untracked Flows & Rule Removal
<!-- Connection Tracking | Memory with an end | Which connections survive the removal of their rule -->
Removing a rule doesn't stop what is already running, except when it does. The difference is whether the flow was tracked, and that depends on how wide the rules are.

| Rules of the interface | Tracked? | Existing connection when the rule is removed |
|---|---|---|
| in: 5432 from `sg-checkout`. Out: anything | yes | **continues** until it's closed or idle for too long |
| in: 80 from 0.0.0.0/0. Out: all ports to 0.0.0.0/0 | no | **stops at once** |
| in: 80 from 0.0.0.0/0. Out: nothing or less than all | yes | continues |
| any rule, but through a NAT gateway, a Network Load Balancer, PrivateLink or a function in the VPC | yes, always | continues |

- **After a break-in this matters.** An attacker with an open session on checkout keeps it when you tighten the group. AWS's own advice for an immediate stop is a network ACL, because it has no memory to respect ([NA-09](#na-09)).
- **Untracked isn't unfiltered.** Both directions are still checked, each packet against the rules.
- **What people get wrong**: "security groups apply at once". The rule does. The connection doesn't notice.

Sources: [[1]](#r1)
<!-- deepen: IPv4 and IPv6 decided separately; a table of 8 rule pairs with the result; DynamoDB gateway endpoints that use 2 entries per connection; steps to isolate a compromised instance with the least loss of evidence -->

<a id="ct-05"></a>
## `CT-05` Tracked Connection Idle Timeout
<!-- Connection Tracking |  | Which connection pools die at night, and which keepalive repairs them -->
An entry without traffic expires. For years the limit was 432,000 s, which is exactly 5 days, so a pool survived every night and every normal weekend. On Nitro v6 the default is 350 s, and the same pool doesn't survive a coffee break.

**Who is affected**: Nitro v6 are families such as M8i, C8i, R8i, M8a and M9g. M8g is v5 and keeps 5 days. P6e-GB200 is an exception inside v6 and also keeps 5 days. The generation number in the name doesn't tell you, the table of Nitro generations does. For the still newer v7, AWS's page doesn't name a value of its own. Its wording, 432,000 s for "all other instance types", would mean 5 days. Test it before you rely on it.

| Quiet time of the box office | 432,000 s | 350 s |
|---|---|---|
| 10 minutes between two customers, 600 s | alive | **dead** |
| Night, 36,000 s | alive | **dead** |
| Weekend, 58 h x 3,600 = 208,800 s | alive | **dead** |
| Closed from Friday 22:00 to Thursday 08:00, 130 h = 468,000 s | **dead** | **dead** |

**The morning**, step by step:

1. **22:05:50.** Both sides have been silent for 350 s. The interface deletes the entry. It sends no FIN and no reset, so both kernels still show the connection as established.
2. **08:00.** The first clerk opens the shop. The pool hands out a connection that looks healthy.
3. **The query leaves the kernel and is dropped.** It isn't a SYN, and no entry knows it.
4. **The kernel retries.** Linux gives up after at least 924.6 s with its defaults, so the clerk waits over 15 minutes unless the program has a shorter limit.
5. **The pool offers the next one.** There are 240 connections, and all of them are dead.

```text
3. idle for 10 h, limit 432,000 s
     0 s SYN       group out: rule | acl out: rule 100 | acl in: rule 100 | group in: rule
     0 s answer    group out: entry | acl out: rule 100 | acl in: rule 100 | group in: entry
 36000 s query     group out: entry | acl out: rule 100 | acl in: rule 100 | group in: entry
 36000 s answer    group out: entry | acl out: rule 100 | acl in: rule 100 | group in: entry
4. idle for 10 h, limit 350 s
     0 s SYN       group out: rule | acl out: rule 100 | acl in: rule 100 | group in: rule
     0 s answer    group out: entry | acl out: rule 100 | acl in: rule 100 | group in: entry
 36000 s query     group out: DROP
```

**How sure step 3 is**: AWS documents that the entry is removed and that such a connection "suddenly fails". It doesn't document whether a packet from the middle of a flow could create a new entry where a rule would allow it. The model assumes that it can't.

**The repair is a packet before the limit.** Linux sends its first keepalive after 7,200 s, which is 20 times too late, and only if the program switched keepalives on.

| Setting | First probe | Dead peer noticed after | Survives 350 s? |
|---|---:|---:|---|
| Linux defaults: 7,200 s, then 9 probes 75 s apart | 7,200 s | 7,200 + 9 x 75 = 7,875 s | no |
| AWS's proposal: 240 s, then 3 probes 60 s apart | 240 s | 240 + 3 x 60 = 420 s | yes |
| Interface set to `TcpEstablishedTimeout` 432,000 | not needed | not noticed | yes, but see [CT-06](#ct-06) |

- **The price is nothing.** 240 connections with one probe and one answer per 240 s are 240 x 2 / 240 = 2 packets per second for the whole box office. Case 5 of [filters.py](filters.py) shows the entry surviving.
- **In PostgreSQL** the server side is `tcp_keepalives_idle = 240`, `tcp_keepalives_interval = 60`, `tcp_keepalives_count = 3`. The value 0, its default, means the 7,200 s of the operating system.
- **In the pool**: HikariCP 6.3 tests idle connections every 2 minutes by default, which is early enough. Look for the same setting in your own pool before the move, not after.
- **Other clocks on the path** count too. A Network Load Balancer has its own 350 s by default, and a NAT gateway has one as well ([Internet & NAT Gateways](../internet-nat-gateways/README.md)). The shortest one wins.

Values read on December 22, 2026. Sources: [[1]](#r1)[[3]](#r3)[[4]](#r4)[[5]](#r5)[[6]](#r6)[[7]](#r7)[[14]](#r14)
<!-- deepen: launch template and CLI command that set the timeout, with their output; a rollout plan from M7i to M8i with the check of every pool; behaviour of pgbouncer, pgx, node-postgres and JDBC drivers by default; measurement on a real v6 instance whether a packet from the middle of a flow revives the entry; default of Nitro v7 once documented -->

<a id="ct-06"></a>
## `CT-06` Tracked Connections per Instance
<!-- Connection Tracking |  | When packets are dropped although every rule allows them -->
The table has an end. When it's full, new connections are dropped although every rule allows them, and nothing in the rules shows why. AWS doesn't publish the size per instance type. It gives two counters on the instance instead.

```text
$ ethtool -S eth0 | grep conntrack          (values from AWS's documentation)
     conntrack_allowance_exceeded: 0        packets dropped because the table was full
     conntrack_allowance_available: 136812  entries that are still free
```

The 5-day limit fills the table with connections whose peer vanished without a FIN. Take these 136,812 free entries as an example:

| Vanished peers per second | Limit 432,000 s | Limit 350 s |
|---:|---|---|
| 1 | full after 136,812 s = 38 h | 350 entries, never full |
| 20 | full after 1.9 h | 7,000 entries, never full |
| 391 | full after 5.8 min | **the break-even**: 136,812 / 350 = 391 per second |

- **By hand**: the number of stale entries levels off at rate x limit. 20 per second x 350 s = 7,000. With 432,000 s it would be 8.64 million, so the table is full long before.
- **This is why AWS lowered the default.** Quiet pools pay for it, and busy front ends gain. Set the limit per interface according to which of both it is.
- **Alarm** on the free entries, not on the drops. At the first drop the customers already know.

Sources: [[1]](#r1)[[3]](#r3)[[8]](#r8)
<!-- deepen: measured allowance of several instance sizes from public tests, with their method; entries used by a proxy with two connections per request; short connections against keep-alive at 220 requests per second; NLB target as the usual victim -->

<a id="sg-07"></a>
## `SG-07` Security Group References
<!-- Security Group Rules | A name instead of an address | How a group as a source turns into addresses, and across which networks -->
Checkout's instances change their addresses with every deployment. The rule "5432 from `sg-checkout`" stays true, because it means the private addresses of all interfaces that carry this group right now.

| Between | Group as source, inbound | Group as target, outbound |
|---|---|---|
| the same VPC | yes | yes |
| two VPCs with peering | yes | yes |
| two VPCs at the same transit gateway | yes, if the option is on | **no** |
| two transit gateways that are peered | no | no |
| PrivateLink endpoint | no, use address ranges | no |

- **It lends nothing.** The database doesn't inherit the rules of `sg-checkout`. The name stands only for a set of addresses.
- **Private addresses only.** If checkout reaches the database by its public name and address, the reference doesn't match.
- **One group for several VPCs** is a different feature: a group can be associated with more VPCs in the same Region. Default groups are excluded.
- **How fast**: AWS says that changes apply automatically and names no time. The work behind it is the same as for a mapping, see [Virtual Private Cloud (VPC)](../virtual-private-cloud/README.md). A deployment that starts an instance and connects in the same second needs a retry.

Sources: [[9]](#r9)[[10]](#r10)[[11]](#r11)
<!-- deepen: how many hosts must learn of one new member of sg-checkout, computed; stale rules after a peering ends and the call that lists them; Azure application security groups and Google's network tags and service accounts next to it; limits of transit gateway references -->

<a id="na-08"></a>
## `NA-08` Ephemeral Ports & Rule Order
<!-- Network ACLs | A list without memory | Why answers need their own rule, and what order does to a list -->
The answer to checkout goes to port 41822, which checkout's kernel picked a moment ago. The network ACL doesn't know that it's an answer, so a rule must allow every port that a client could have picked.

| Client | Picks from | Share of its connections that fail with the rule 32768 to 60999 (**calc**) |
|---|---|---:|
| Linux, default | 32768 to 60999 | 0 % |
| Windows Server 2008 and later | 49152 to 65535 | 4,536 of 16,384 = **27.7 %** |
| NAT gateway, load balancer, Lambda | 1024 to 65535 | 36,280 of 64,512 = **56.2 %** |

One row by hand: a NAT gateway has 65,535 - 1,024 + 1 = 64,512 ports. The rule covers 60,999 - 32,768 + 1 = 28,232 of them. The other 36,280 fail. This assumes that all ports are picked equally often. The symptom is the worst kind: about every second connection works.

The data subnet of zone B, outbound:

| Rule | Ports | Target | Verdict |
|---:|---|---|---|
| 90 | all | 10.40.31.0/24, a blocked part of the application subnet | deny |
| 100 | 32768 to 60999 | 10.40.0.0/19 | allow |
| * | all | everything | deny |

- **The lowest number that matches decides**, and the rest isn't read. With number 110 instead of 90 the deny would never be reached for these ports. Leave gaps of 10 or 100 for the rule you'll need at night.
- **A wide answer rule is also a wide door.** Inbound 1024 to 65535 for answers includes port 5432 for new connections, because the list can't see who started. Behind it only the security group protects the database.
- **The default ACL allows everything**, and most teams leave it that way, for these reasons.

Sources: [[2]](#r2)[[4]](#r4)[[12]](#r12)
<!-- deepen: a complete pair of ACLs for public, application and data subnets with every rule; IPv6 rules; the flow log pair ACCEPT and REJECT that proves a missing answer rule; health checks of load balancers -->

<a id="na-09"></a>
## `NA-09` Network ACL Use Cases
<!-- Network ACLs |  | When a list without memory is the better tool -->
Security groups can only allow. If 203.0.113.0/24 attacks a public service that is open to everyone, no group can say "everyone but these". The network ACL can.

| You want to | Tool | Why |
|---|---|---|
| let checkout reach the database | security group | follows the instances, remembers answers |
| block one range | network ACL, a deny with a low number | groups have no deny |
| cut running connections at once | network ACL | doesn't respect existing entries |
| guarantee that no team opens the data subnet to the internet | network ACL, changed only by the network team | the team can change its groups, but not the border |
| block 50,000 attacking addresses | neither, use a web firewall or protection at the edge | an ACL ends at 40 rules per direction |

Addresses of attackers change quickly: in one study 85 % of them were seen on a single day only. A deny list at the subnet border is first aid, not a defense.

Sources: [[1]](#r1)[[12]](#r12)[[13]](#r13)
<!-- deepen: isolating one zone with an ACL as an exercise for a zone failure, and what it does to running connections; isolating a compromised instance, group first or ACL first -->

<a id="rm-10"></a>
## `RM-10` Security Group Quotas
<!-- Rule Management | Limits, open doors, dead rules | How rules per group and groups per interface limit each other -->
Every packet that needs a rule is compared with all rules of its interface, so AWS limits the product of two numbers and not only each of them.

| Quota | Default | Can grow to |
|---|---:|---|
| Rules per group, each direction, IPv4 and IPv6 counted apart | 60 | 1,000 / groups per interface |
| Groups per interface | 5 | 1,000 / rules per group |
| **Product** | 60 x 5 = 300 | **1,000** |
| Groups per Region | 2,500 | more on request |
| Network ACL rules, each direction | 20 | 40, AWS warns of slower packets |

- **You choose one**: with 5 groups per interface, 200 rules each. With 200 rules you can't have 6 groups.
- **What a rule costs**: another group counts as 1, however many members it has. A managed list of prefixes counts with its **maximum** size: a list with 3 entries and room for 50 uses 50 of the 60 rules.
- **The way out is almost always a reference.** One rule for `sg-checkout` replaces an address per instance.

Read on December 22, 2026. Sources: [[9]](#r9)[[12]](#r12)
<!-- deepen: Marola's groups counted per VPC; five patterns for groups (by role, by dependency, shared base) with rules used; the same quotas for Azure and Google -->

<a id="rm-11"></a>
## `RM-11` Open Ports to 0.0.0.0/0
<!-- Rule Management |  | How many minutes a forgotten open port stays unnoticed -->
"Only for the test, only for an hour" is longer than the internet needs. A single machine with 1 Gbit/s asked every IPv4 address for one port in under 45 minutes, and that was in 2013.

| Study of Unit 42, 2021 | Result |
|---|---|
| Honeypots with weak passwords: SSH, Samba, Postgres, RDP | 320 |
| Taken over within 24 hours | 80 % = 256 |
| Taken over within a week | all |
| Postgres honeypots that **one** attacker took within 30 seconds, by the study's own words | 96 % of 80, about 77 |

- **Two mistakes are needed.** `sg-orders-db` with 0.0.0.0/0 is reachable only if the instance also has a public address and a route to an internet gateway. [Public & Private Subnets](../public-private-subnets/README.md) is the second lock.
- **Prevent it, don't search for it**: forbid the open rule for database ports in the pipeline, and check the running account as well, because the hurried change is made by hand.

Sources: [[13]](#r13)[[15]](#r15)
<!-- deepen: a policy check that refuses the rule, with its output; how the 30 seconds were measured in the study; access without an open port through a session service -->

<a id="rm-12"></a>
## `RM-12` Unused Rule Detection
<!-- Rule Management |  | How to delete a rule without cutting off the yearly job -->
Nobody deletes a rule, because nobody knows who still needs it. The rule doesn't count its hits, but flow records name every connection.

1. **List the groups without an interface.** They filter nothing. Before you delete one, look for rules in other groups that name it as a source.
2. **Collect flow records** of the interfaces of `sg-orders-db` for longer than your rarest job, for Marola 13 months because of the yearly closing. Keep only source, target port and verdict, once a day.
3. **Match every accepted flow to a rule.** A rule without a match is a candidate.
4. **Remove it at a quiet hour**, and remember [CT-04](#ct-04): tracked connections go on. The removal is only proven once the old connections have ended.
5. **Watch for refusals** on that port for one full cycle, with the old rule ready to be put back.

Sources: [[1]](#r1)
<!-- deepen: the query over flow records with real columns; cost of 13 months of records for one database, computed; overlapping rules, where one flow matches two -->

<a id="rf-13"></a>
## `RF-13` Glossary
<!-- Reference | Terms and sources | Terms with an everyday image -->
| Term | Meaning | Image |
|---|---|---|
| Security group | allow rules at an interface, with memory | a doorkeeper who remembers faces |
| Network ACL | numbered allow and deny rules at the subnet border, without memory | a border post that asks everyone again |
| Tracking entry | one known connection and its timer | a stamp on the hand that fades |
| Tracked, untracked | with or without an entry | a stamp, or an open gate |
| Ephemeral port | the port that a client picks for one connection | the number on a cloakroom ticket |
| Group reference | a rule whose source is a group | "everyone from the kitchen" instead of 40 names |
| Keepalive | an empty packet that proves that the peer still exists | a nod during a long silence |
| Nitro v6 | a generation of AWS's network and storage cards | the same door with a more forgetful keeper |

<a id="rf-14"></a>
## `RF-14` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | AWS, "Amazon EC2 security group connection tracking", *EC2 User Guide*, read December 22, 2026 [link](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/security-group-connection-tracking.html) | `read` |
| <a id="r2"></a>2 | AWS, "Control subnet traffic with network access control lists", *VPC User Guide*, read December 22, 2026 [link](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-network-acls.html), and "Custom network ACLs", with the port ranges of clients [link](https://docs.aws.amazon.com/vpc/latest/userguide/custom-network-acl.html) | `read` |
| <a id="r3"></a>3 | AWS, "Best practices for TCP connection management on EC2", *Networking & Content Delivery Blog* [link](https://aws.amazon.com/blogs/networking-and-content-delivery/best-practices-for-tcp-connection-management-on-ec2/) | `read` |
| <a id="r4"></a>4 | Linux kernel documentation, "IP Sysctl": keepalive, SYN retries, `tcp_retries2`, local port range, read December 22, 2026 [link](https://docs.kernel.org/networking/ip-sysctl.html) | `read` |
| <a id="r5"></a>5 | AWS, "Instances built on the AWS Nitro System", *EC2 instance types*, read December 22, 2026 [link](https://docs.aws.amazon.com/ec2/latest/instancetypes/ec2-nitro-instances.html) | `read` |
| <a id="r6"></a>6 | PostgreSQL 17 documentation, "Connections and Authentication", 19.3.2 [link](https://www.postgresql.org/docs/17/runtime-config-connection.html) | `read` |
| <a id="r7"></a>7 | HikariCP 6.3.0, README: `keepaliveTime`, `maxLifetime` [link](https://raw.githubusercontent.com/brettwooldridge/HikariCP/HikariCP-6.3.0/README.md) | `read` |
| <a id="r8"></a>8 | AWS, "Monitor network performance for ENA settings on your EC2 instance", *EC2 User Guide* [link](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/monitoring-network-performance-ena.html) | `read` |
| <a id="r9"></a>9 | AWS, "Security group rules", *VPC User Guide*, read December 22, 2026 [link](https://docs.aws.amazon.com/vpc/latest/userguide/security-group-rules.html) | `read` |
| <a id="r10"></a>10 | AWS, "Associate security groups with multiple VPCs", *VPC User Guide* [link](https://docs.aws.amazon.com/vpc/latest/userguide/security-group-assoc.html) | `read` |
| <a id="r11"></a>11 | AWS, "Amazon VPC attachments in AWS Transit Gateway", security group referencing [link](https://docs.aws.amazon.com/vpc/latest/tgw/tgw-vpc-attachments.html), and "Amazon EC2 security groups" [link](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-security-groups.html) | `read` |
| <a id="r12"></a>12 | AWS, "Amazon VPC quotas", read December 22, 2026 [link](https://docs.aws.amazon.com/vpc/latest/userguide/amazon-vpc-limits.html) | `read` |
| <a id="r13"></a>13 | Unit 42, Palo Alto Networks, study of 320 honeypots in public clouds, 2021 [link](https://unit42.paloaltonetworks.com/exposed-services-public-clouds/) | `read` |
| <a id="r14"></a>14 | AWS, "Introducing configurable idle timeout for connection tracking", *Networking & Content Delivery Blog* [link](https://aws.amazon.com/blogs/networking-and-content-delivery/introducing-configurable-idle-timeout-for-connection-tracking/) | `read` |
| <a id="r15"></a>15 | Durumeric, Wustrow, Halderman, "ZMap: Fast Internet-Wide Scanning and Its Security Applications", *USENIX Security* 2013 [link](https://www.usenix.org/conference/usenixsecurity13/technical-sessions/paper/durumeric) | `read` |
