<!-- ENG-14.62 | base | M -->
# Externalized Configuration
`ENG-14.62` [Backend & APIs](../../README.md) › Server-Side Engineering › Request Handling

Configuration is the part of a program that can change without a build, a review or a test, unless someone insists on them. This page goes from one environment variable, which is only a string, to a value that reaches hundreds of thousands of servers in seconds. After it you can design settings that say where they came from, refuse nonsense before the first request, change while the program runs, and don't take the whole company down with one keystroke.

**Needs**: [Twelve-Factor App](../../../system-design/code-organization-styles/twelve-factor-app/README.md). **Leads to**: [Staged Configuration Rollouts](../../../devops-platform/release-strategies/staged-configuration-rollouts/README.md), [Feature Flags](../../../devops-platform/release-strategies/feature-flags/README.md), [Secrets Management (Vault)](../../../security/cryptography-in-practice/secrets-management/README.md), [ConfigMaps & Secrets](../../../devops-platform/workloads/configmaps-secrets/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Configuration Loading -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Configuration Loading</h3>
    <h8>From a string to a checked object</h8></td>
    <td><code>CL-01</code></td><td><a href="#cl-01">Configuration vs Code</a></td><td>Which of 74 values differ per place, and which are just code</td></tr>
    <tr><td><code>CL-02</code></td><td><a href="#cl-02">Environment Variables</a></td><td>How they reach a process, who else can read them, why they can't change</td></tr>
    <tr><td><code>CL-03</code></td><td><a href="#cl-03">Source Precedence</a></td><td>How to explain where a value came from</td></tr>
    <tr><td><code>CL-04</code></td><td><a href="#cl-04">Types & Units</a></td><td>How 5, 5s and 5000 stop being a guess</td></tr>
    <tr><td><code>CL-05</code></td><td><a href="#cl-05">Startup Validation</a></td><td>Why a wrong value should stop the program at once</td></tr>
    <!-- Runtime Changes -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Runtime Changes</h3>
    <h8>Changing a program that runs</h8></td>
    <td><code>RC-06</code></td><td><a href="#rc-06">Hot Reload & Atomic Updates</a></td><td>How a program changes its settings so that nobody sees half a change</td></tr>
    <tr><td><code>RC-07</code></td><td><a href="#rc-07">Configuration Propagation & Watches</a></td><td>How a change reaches 1,000 processes, and what a lost connection leaves</td></tr>
    <tr><td><code>RC-08</code></td><td><a href="#rc-08">Last Known Good Configuration</a></td><td>How a service starts when the config store doesn't answer</td></tr>
    <tr><td><code>RC-09</code></td><td><a href="#rc-09">Tenant Settings</a></td><td>When a value becomes data and moves to the database</td></tr>
    <!-- Change Safety -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Change Safety</h3>
    <h8>One value, all servers</h8></td>
    <td><code>CS-10</code></td><td><a href="#cs-10">Configuration Reviews & Rollouts</a></td><td>Which checks a config edit skips, and how to put them back</td></tr>
    <tr><td><code>CS-11</code></td><td><a href="#cs-11">Secrets Separation</a></td><td>Why the 6 take another road</td></tr>
    <tr><td><code>CS-12</code></td><td><a href="#cs-12">Failures</a></td><td>One value each: Google 2009, Facebook 2010, Cloudflare 2025</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Terms and sources</h8></td>
    <td><code>RF-13</code></td><td><a href="#rf-13">Glossary</a></td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-14</code></td><td><a href="#rf-14">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **String**: `5`, without a type and without a unit.
    - Topics: [CL-04](#cl-04)
- [L1] **Process**: A copy of the environment, made when the program starts.
    - Topics: [CL-02](#cl-02)
- [L2] **Layers**: Default, file, environment, command line, and who wins.
    - Topics: [CL-01](#cl-01), [CL-03](#cl-03)
- [L3] **Typed object**: All values checked, together, before the first request.
    - Topics: [CL-05](#cl-05)
- [L4] **Running program**: A pointer to the settings that is swapped in one step.
    - Topics: [RC-06](#rc-06)
- [L5] **Fleet**: 1,000 processes that hear of a change, or don't.
    - Topics: [RC-07](#rc-07), [RC-08](#rc-08), [RC-09](#rc-09)
- [L6] **Company**: A change that went around every safety step.
    - Topics: [CS-10](#cs-10), [CS-11](#cs-11), [CS-12](#cs-12)

## Reference service
The order service of Orchard, a fictional shop API.

| Parameter | Value | Origin |
|---|---|---|
| Settings | 74, of which 6 are secrets | set |
| Environments | 4: laptop, test, staging, production | set |
| Processes | 6 of this service, 1,000 in all of Orchard | set |
| Requests | 4,000/s | set |
| Time limit for a database query | 5 s | set |
| Usual time of the order query | 12 ms | set |
| The change that fails | the limit written as `5`, without a unit | set |

## Running example
Ana reviews the settings of the order service. The file for its database says `statement_timeout = 5`. The file for the proxy in front says `proxy_read_timeout 5`. Both were meant as 5 seconds. PostgreSQL reads 5 milliseconds, the query takes 12, and each order page fails. This one value goes through the whole page.

<a id="cl-01"></a>
## `CL-01` Configuration vs Code
<!-- Configuration Loading | From a string to a checked object | Which of 74 values differ per place, and which are just code -->
Configuration is what differs between the places where the same build runs. Everything else is code that happens to look like a setting. The Twelve-Factor App has a test for it: could you publish the source at this moment without exposing a credential [[1]](#r1)?

| Kind of value | Of the 74 (**set**) | Where it belongs |
|---|---:|---|
| differs per place: hosts, sizes, limits | 21 | environment or file per place |
| secret | 6 | secret store |
| changes while running: pause refunds | 9 | configuration service or [feature flag](../../../devops-platform/release-strategies/feature-flags/README.md) |
| the same everywhere, never changed | 38 | a constant in the code |

21 + 6 + 9 + 38 = 74 (**calc**). The last row is the finding: more than half of the settings are options that nobody uses, and each is one more way to be wrong. A constant gets a review, a test and a version. A setting gets them only if you build that.
<!-- deepen: how settings pile up (a flag for every doubt), a yearly cleanup with the last change date per setting, combinations: 9 switches make 512 programs, defaults that differ per environment -->

<a id="cl-02"></a>
## `CL-02` Environment Variables
<!-- Configuration Loading |  | How they reach a process, who else can read them, why they can't change -->
An environment variable is a string `NAME=value` that the kernel copies into the memory of a new program when it starts. It's a parting gift, not a connection. If the parent changes its own variable later, the child doesn't learn it. Real output of [five.sh](five.sh), where a child starts with `LIMIT=5s` and the parent then sets 800 ms:

```text
parent has 800ms
child sees 5s
```

That's why "change the variable" always means "restart the process".

**Who can read them?** On Linux the kernel shows the block as a file, with zero bytes between the entries:

```text
$ tr '\0' '\n' < /proc/4711/environ
DB_HOST=db-1.eu
DB_PASSWORD=...
```

| Reader | Can read it? |
|---|---|
| another program of the same user | yes |
| a process with the capability `CAP_SYS_PTRACE`, usually root | yes |
| another ordinary user | no. The kernel applies the same check as for a debugger [[2]](#r2)[[3]](#r3) |
| each program that yours starts | yes, it inherits the whole block unless you clear it |
| a crash report or debug page that prints the environment | yes, and it copies it to a place with other rules |

- **It's the state at the start.** If the program later changes its variables with `putenv`, the file doesn't show that [[2]](#r2). For the value that's in use now, ask the program, not `/proc`.
- **It has one type, the string.** No lists, no nesting, no difference between "empty" and "zero" unless you make one.
- **It's still a good choice** for a dozen plain values per place: every language and every platform can do it, and nobody commits it by accident.

Sources: [[2]](#r2)[[3]](#r3)
<!-- deepen: execve and the layout on the stack with real bytes, size limits per string and in total, dumpable flag and prctl, setenv is not safe with threads (glibc), `docker inspect` and the pod specification as further readers, systemd credentials and file descriptors as alternatives -->

<a id="cl-03"></a>
## `CL-03` Source Precedence
<!-- Configuration Loading |  | How to explain where a value came from -->
Values come in layers, and later layers win. At 03:00 the question isn't "what's the order" but "why is it 800?". So the loader has to remember the origin of each value. Real output of [config_lab.mjs](config_lab.mjs):

```text
  DB_HOST         db-1.eu  orders.conf
  DB_TIMEOUT      800      command line
  DB_POOL         60       environment
  REFUNDS_PAUSED  false    default
```

Remembering costs one more map. The file says `DB_POOL: 40`, and without the third column an hour goes by before someone thinks of the environment.

Who wins isn't the same everywhere, which is one more reason to print it:

| Program | From weakest to strongest | Does it tell the origin? |
|---|---|---|
| Orchard's loader | default, file, environment, command line | yes, at start and on an internal page |
| Spring Boot | default, file in the package, file outside, environment, Java system properties, command line, and more between them [[4]](#r4) | yes, with its `env` endpoint |
| PostgreSQL 17 | default, `postgresql.conf`, `postgresql.auto.conf`, command line, per database or role, session [[5]](#r5) | yes, `source`, `sourcefile` and `sourceline` in `pg_settings` |

- **Keep it at four layers.** Each further one doubles the number of explanations.
- **Print it without the secrets**: name and origin, and `***` for the value.

<!-- deepen: merging of lists and nested objects between layers (replace or append), Spring's complete order, an empty variable that overrides a good default, diff between staging and production as a daily report -->

<a id="cl-04"></a>
## `CL-04` Types & Units
<!-- Configuration Loading |  | How 5, 5s and 5000 stop being a guess -->
"5" is a string of one character. What it means is decided by the program that reads it, and programs disagree by a factor of 1,000:

| Program | A bare `5` for a time limit means | From |
|---|---|---|
| PostgreSQL 17, `statement_timeout` | **5 ms** | run, below |
| PostgreSQL 17, `authentication_timeout` | **5 s** | run, below |
| SQLite, `busy_timeout` | 5 ms | common knowledge |
| Spring Boot, a `Duration` | 5 ms, unless the field says otherwise | [[4]](#r4) |
| NGINX, any time | 5 s. "It is recommended to always specify a suffix" | [[6]](#r6) |
| systemd, `TimeoutStopSec` | 5 s | [[7]](#r7) |
| Go 1.27, `time.ParseDuration` | an error: "missing unit in duration" | [[8]](#r8) |
| Java 26, `Duration.parse` | an error: "Text cannot be parsed to a Duration" | run |

The first two rows are the same program and the same file. This is what it does with Ana's value ([five.sh](five.sh)):

```text
-- the same 5 twice in postgresql.conf, and where each value comes from
authentication_timeout | 5 | s | configuration file | t
statement_timeout | 5 | ms | configuration file | t
-- a query of 12 ms
ERROR:  canceling statement due to statement timeout
-- how many time settings have which unit
ms | 22
s | 10
min | 2
```

These two are no exception: of its 34 time settings, 22 count in milliseconds, 10 in seconds and 2 in minutes.

So the last two rows of the table are the best design: refuse. An error at the start costs a minute.

- **Put the unit into the value**: `5s`. If you can't, put it into the name: `DB_TIMEOUT_MS=5000`. Never neither.
- **Booleans are worse.** In JavaScript `Boolean("false")` is `true`, because each string that isn't empty is true. `Number("")` is 0. An empty variable then means "no limit" or "no connections". Accept exactly `true` and `false`, and refuse the rest.
- **Ranges are types too.** A pool of 0 and one of 60,000 are both whole numbers.

Sources: [[4]](#r4)[[6]](#r6)[[7]](#r7)[[8]](#r8)
<!-- deepen: sizes (8k, 8K, 8KB, 8KiB) in the same six programs, YAML that turns `no` into false and `3.10` into 3.1, zero and -1 as "without limit", schemas (JSON Schema, CUE) that check the file before it's deployed -->

<a id="cl-05"></a>
## `CL-05` Startup Validation
<!-- Configuration Loading |  | Why a wrong value should stop the program at once -->
A wrong value that's read at the start is found by the person who changed it. A wrong value that's read only when the backup server has to take over is found at 03:00 by someone else. So read and check everything before the first request, and list all errors at once:

```text
bad start
  DB_POOOL from environment: unknown name
  DB_HOST: missing, and it has no default
  DB_TIMEOUT="5" from orders.conf: needs a unit: 5ms, 5s or 5m
  DB_POOL="0" from orders.conf: want a whole number from 1 to 200
  REFUNDS_PAUSED="no" from environment: want true or false
```

The first line is the most useful one. A misspelled name is otherwise simply ignored, and the default stays.

**How common is the opposite?** Xu and colleagues read the source of six widely used systems and looked at 182 settings for reliability, such as fail-over and error handling [[9]](#r9):

| System | Settings studied | No check at start | Neither checked nor used until needed |
|---|---:|---:|---:|
| HDFS | 44 | 41 | 17 |
| YARN | 35 | 29 | 9 |
| HBase | 25 | 18 | 3 |
| Apache | 14 | 4 | 3 |
| Squid | 21 | 9 | 3 |
| MySQL | 43 | 6 | 2 |
| Together | 182 | 107 = 59 % (**calc**) | 37 = 20 % |

A wrong value in the last column sleeps until the emergency. In the tickets of one company, such sleeping errors were 47.6 % of the configuration problems, but 75 % of the severe ones [[9]](#r9). One case in Squid: a path that didn't exist, used only when logs rotate. The server hung for more than 7 hours, and finding the cause took 48.

- **Check more than the form.** Does the file exist and can this user read it? Does the name resolve? Use the value once, as the emergency would.
- **Don't check what may be down for a moment.** A service that refuses to start because its database is restarting turns one outage into two. A wrong *value* stops the start, a missing *neighbor* doesn't.
- **A stop is safe only in a rolling deploy.** The first of 6 instances fails, the other 5 keep the old values. If all 6 start at once, the check itself is the outage.

Sources: [[9]](#r9)
<!-- deepen: the generated checkers of the paper (PCheck found 75 % of 58 real errors), the same loader as a command in the build pipeline, deprecated names with a warning, readiness against liveness when a value is wrong -->

<a id="rc-06"></a>
## `RC-06` Hot Reload & Atomic Updates
<!-- Runtime Changes | Changing a program that runs | How a program changes its settings so that nobody sees half a change -->
A restart is the simplest way to change a setting: the new process reads everything once, and it's checked. Changing it in a running program is faster, and brings a new kind of error. The database moves from `db-1` with password `one` to `db-2` with password `two`. In the lab, 1,000 requests pass while that happens, and each needs both values:

```text
change field by field, request reads twice : {db-1/one:510,db-2/one:10,db-2/two:480}
pointer swap,          request reads twice : {db-1/one:500,db-1/two:10,db-2/two:490}
pointer swap,          request reads once  : {db-1/one:510,db-2/two:490}
```

- **Line 1**: the writer changes host, then password. 10 requests in between take the new host with the old password.
- **Line 2**: the writer now builds a complete new object and swaps one pointer. There is no half object any more, and still 10 requests are wrong. They read the host before the swap and the password after it.
- **Line 3**: both sides do their part. The request takes the pointer once, at its start, and keeps it to the end.

```js
live.now = Object.freeze(newSettings);       // writer: check first, then one assignment
const c = live.now;                          // request: once, then only c.host, c.pass
```

This is the whole recipe: **check, build new, swap once, read once.** In Go the pointer is an `atomic.Pointer`, in Java a `volatile` field. The old object lives until the last request that holds it is done.

- **Some values can't be swapped.** The size of a connection pool or a listening port has objects behind it that must be opened and drained. PostgreSQL says it for each of its 378 settings: 65 need a restart, 98 can be read again by the running server (`context` in `pg_settings`, counted on version 17.10).
- **If the new object is invalid, keep the old one and raise an alarm.** Otherwise a typo becomes an outage in seconds.
- **Show the version**: a metric with the version of the settings in use. Without it nobody can say whether instance 4 has heard of the change.

Each line of the output adds up to 1,000: 510 + 10 + 480, 500 + 10 + 490, 510 + 490 (**calc**). The requests come from [config_lab.mjs](config_lab.mjs) with Node.js 26.14, the counts of PostgreSQL from [five.sh](five.sh).
<!-- deepen: rotation of a password with two valid ones for a time, resizing a pool step by step, memory order on arm64 when the pointer is a plain field (link to HP-05), SIGHUP and its history, long requests that hold old settings for minutes -->

<a id="rc-07"></a>
## `RC-07` Configuration Propagation & Watches
<!-- Runtime Changes |  | How a change reaches 1,000 processes, and what a lost connection leaves -->
There are two ways to hear of a change: ask regularly, or keep a connection open and be told. In Kubernetes, how a value was attached decides whether it arrives at all:

| A ConfigMap used as | The running container sees a change |
|---|---|
| environment variable | never, only after a restart of the pod [[10]](#r10) |
| volume (files) | after a while: at most the sync period of the kubelet plus the delay of its cache, 1 min + 1 min in the documented defaults [[10]](#r10)[[11]](#r11) |
| volume with `subPath` | **never** [[10]](#r10) |

- **`subPath` is the trap.** It looks like the second row and behaves like the first.
- **The file changed, the program didn't.** With a volume, the program still has to notice and read again. The kubelet swaps a symbolic link named `..data`, so all files of the volume change in one step [[12]](#r12). That's the pointer swap of [RC-06](#rc-06) in a file system. And whoever opens two files one after the other can still get one old and one new.

**The sums for Orchard's 1,000 processes** (**calc**): asking every 10 s makes 100 requests/s and an average delay of 5 s. A watch makes 1,000 idle connections and almost no delay. Its weak spot is the broken connection: a process that doesn't notice it keeps old settings, happily and without an error. So a watch needs three things: a heartbeat, a version number to resume from, and a slow poll behind it, once in some minutes.

Sources: [[10]](#r10)[[11]](#r11)[[12]](#r12)
<!-- deepen: etcd revisions and what happens after compaction, all 1,000 processes that reconnect at once, xDS with acknowledged and refused versions, order of two dependent changes, the rolling restart that a hash of the ConfigMap in the pod template triggers -->

<a id="rc-08"></a>
## `RC-08` Last Known Good Configuration
<!-- Runtime Changes |  | How a service starts when the config store doesn't answer -->
A central store for settings is a dependency of everything. If it's needed for each start, its outage stops each deploy, each new instance and each recovery. The way out: every host keeps the last settings that worked, on its own disk.

```text
1. ask the store, limit 2 s        -> answer and valid: use it, write it to disk
2. no answer, or invalid           -> take the copy from disk, start, raise an alarm
3. no copy either (first start)    -> built-in defaults if they're safe, otherwise stop
```

Facebook's system does this. An agent on each server caches settings on disk, and if the agent itself is dead, the application reads that cache directly [[13]](#r13). Old settings are nearly always better than none, except for one kind: a permission that was taken away. The general principle is in [Control Plane vs Data Plane](../../../system-design/core-trade-offs/control-plane-vs-data-plane/README.md) and [Static Stability](../../../reliability-performance/resilience-patterns/static-stability/README.md).
<!-- deepen: a poison value that crashes the program, is cached and crashes it again after each restart (write the copy only after some healthy minutes), age of the copy as a metric, a yearly exercise with the store switched off -->

<a id="rc-09"></a>
## `RC-09` Tenant Settings
<!-- Runtime Changes |  | When a value becomes data and moves to the database -->
"Shop 88213 may send 500 requests/s" isn't configuration of the program. It's a fact about a customer, and there are thousands of them.

| Question | Setting of the service | Setting of a customer |
|---|---|---|
| How many values | 74 | 12,000 integrations × 5 = 60,000 (**set**, **calc**) |
| Who changes it | an engineer, with a review | support, or the customer |
| Where it lives | repository, config store | a table, with permissions and an [audit trail](../../correctness-patterns/audit-trails/README.md) |
| How it's read | once, then a pointer | with the customer's row, from a cache with a short lifetime |

The sign that it's time to move: a file in the repository with a list of customer names in it.
<!-- deepen: default, plan, customer as layers with an origin again, cache invalidation per customer, a plan change that must be effective now, limits against overriding too much -->

<a id="cs-10"></a>
## `CS-10` Configuration Reviews & Rollouts
<!-- Change Safety | One value, all servers | Which checks a config edit skips, and how to put them back -->
Code goes through review, build, tests and a rollout in steps. A changed value often goes to all servers at once, because that's what config systems are good at. At Facebook in 2015 a committed change needed 5 s for Git, 5 s to be fetched and 4.5 s to reach hundreds of thousands of servers [[13]](#r13). Together 14.5 s: faster than anyone can read an alarm.

What a small step is worth, for a bad value that is noticed after 2 minutes (**calc**):

| Rollout | Requests that fail |
|---|---:|
| all 1,000 processes at once | 4,000/s × 120 s = 480,000 |
| first 10 processes, 1 % | 40/s × 120 s = 4,800 |

Facebook's paper has the numbers that change how one thinks about it [[13]](#r13):

- **Tiny edits.** About half of all updates to raw settings touch two lines, which is one changed line. Small isn't safe, small is normal.
- **Old settings wake up.** 35 % weren't changed in 300 days, yet 29 % of the updates hit settings that are older than 300 days. The person who wrote them has moved on.
- **16 % of the severe incidents** of three months came from configuration. Of these, 42 % were plain errors, 36 % subtle ones such as load, and **22 % were correct changes that woke a bug in the code**. No check of the value finds this last kind. Only a small first step does.
- **The canary was right.** It refused a change because some instances crashed. The engineer found the edit too trivial to be wrong, overrode the refusal, and caused more crashes.

The minimum: settings in version control, a reviewer, the loader's check in the pipeline, a first step of 1 %, and a way back that's one command. The steps themselves belong to [Staged Configuration Rollouts](../../../devops-platform/release-strategies/staged-configuration-rollouts/README.md).

Sources: [[13]](#r13)
<!-- deepen: Facebook's validators and generated settings (thrift schema, config as code), 20 servers then a full cluster, emergency changes and who may skip steps, how long to wait per step for settings that act only under load -->

<a id="cs-11"></a>
## `CS-11` Secrets Separation
<!-- Change Safety |  | Why the 6 take another road -->
Six of the 74 values are worth money to a stranger. They have other rules in each respect, so they shouldn't sit in the same file.

| | Ordinary setting | Secret |
|---|---|---|
| Who may read it | every engineer. That's useful | the service, and nobody by default |
| In Git, in logs, on the origin page | yes | never |
| Changed | when needed | regularly, with two valid ones for a while |
| After a leak | nothing | replace it now, deleting the line isn't enough |

In the settings, write only the reference, such as `DB_PASSWORD_FILE=/run/secrets/db`. A file has two advantages over a variable: child processes don't inherit it, and it can change while the program runs, if it's mounted as a volume without `subPath` [[10]](#r10). Everything else is in [Secrets Management (Vault)](../../../security/cryptography-in-practice/secrets-management/README.md).

The rows are **set** for Orchard, the inheritance is explained in [CL-02](#cl-02).
<!-- deepen: how secrets leak through crash reports (example with source), short-lived credentials per process, Kubernetes Secrets and what base64 isn't, a scanner in the pipeline -->

<a id="cs-12"></a>
## `CS-12` Failures
<!-- Change Safety |  | One value each: Google 2009, Facebook 2010, Cloudflare 2025 -->
Each of these outages is one changed value or file that reached everything.

| Outage | The value | Why it became big | Lesson |
|---|---|---|---|
| **Google Search, 31 January 2009**: "This site may harm your computer" on every result, about 40 minutes per user [[14]](#r14) | `/` in a list of harmful addresses, which matches all of them | the value was valid in form. Its *meaning* was "everything" | check what a list matches: a rule that hits 100 % is an error |
| **Facebook, 23 September 2010**: down for about 2.5 hours [[15]](#r15) | one value in the central store that the clients took for invalid | each client "repaired" it with a query to the database: hundreds of thousands per second. Errors looked like invalid values again, so the loop fed itself | on an invalid value keep the old one. Never have all clients repair at once |
| **Cloudflare, 18 November 2025** [[16]](#r16) | a generated file that doubled in size, above a limit in the program | generated files are settings as well, and went to the whole network | [Cloudflare Outage (2025)](../../../reliability-performance/outage-case-studies/cloudflare-outage/README.md) |

Google's rollout went in steps, and this shows in the numbers: errors appeared between 6:27 and 6:40 and disappeared between 7:10 and 7:25 [[14]](#r14). So the rollout was complete 13 minutes after the first error, and the way back began after 43 (**calc**). Steps help only if they take longer than noticing does.

Facebook got out by turning the site off, so that the databases could recover [[15]](#r15). A loop like this needs a way to stop the clients. Plan it before. The outage of Google Cloud in June 2025 is told in [Google Cloud Platform / GCP](../../../systems/google-cloud-platform-gcp/README.md).

Sources: [[14]](#r14)[[15]](#r15)[[16]](#r16)
<!-- deepen: timeline of Facebook 2010 minute by minute, a test address in production with a real source, a default of zero that switched something off, HDFS fail-over setting from the OSDI paper reproduced in the lab -->

<a id="rf-13"></a>
## `RF-13` Glossary
<!-- Reference | Terms and sources | Terms with an everyday image -->
| Term | Meaning | Everyday image |
|---|---|---|
| Environment variable | a string copied into a program at its start | a note in the lunch box, written at home |
| Precedence | which of several sources wins | the sticker on top of the printed price |
| Latent error | a wrong value that shows only when it's used | a flat spare wheel |
| Hot reload | new settings without a restart | changing the station while driving |
| Snapshot | the settings of one moment, never changed afterwards | a printed timetable |
| Watch | an open connection that reports changes | being called instead of calling |
| Last known good | the newest settings that have worked | yesterday's key that still fits |
| Canary | the few servers that get a change first | tasting before serving |

<a id="rf-14"></a>
## `RF-14` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | *The Twelve-Factor App*, "Config" [link](https://12factor.net/config) | `read` |
| <a id="r2"></a>2 | *Linux manual pages* 6.20, proc_pid_environ(5) [link](https://man7.org/linux/man-pages/man5/proc_pid_environ.5.html) | `read` |
| <a id="r3"></a>3 | *Linux manual pages*, ptrace(2), "Ptrace access mode checking" [link](https://man7.org/linux/man-pages/man2/ptrace.2.html) | `read` |
| <a id="r4"></a>4 | Spring Boot documentation, "Externalized Configuration", opened December 2026 [link](https://docs.spring.io/spring-boot/reference/features/external-config.html) | `read` |
| <a id="r5"></a>5 | PostgreSQL 17 documentation, 19.1 "Setting Parameters" [link](https://www.postgresql.org/docs/17/config-setting.html) | `read` |
| <a id="r6"></a>6 | NGINX documentation, "Configuration file measurement units" [link](https://nginx.org/en/docs/syntax.html) | `read` |
| <a id="r7"></a>7 | systemd documentation, systemd.service [link](https://www.freedesktop.org/software/systemd/man/latest/systemd.service.html) | `read` |
| <a id="r8"></a>8 | Go 1.27.0, `time/format.go` [link](https://raw.githubusercontent.com/golang/go/go1.27.0/src/time/format.go) | `read` |
| <a id="r9"></a>9 | Xu, Jin, Huang, Zhou, Lu, Jin, Pasupathy, "Early Detection of Configuration Errors to Reduce Failure Damage", *OSDI* 2016, tables 1 and 3 to 6 [link](https://www.usenix.org/system/files/conference/osdi16/osdi16-xu.pdf) | `read` |
| <a id="r10"></a>10 | Kubernetes documentation, "ConfigMaps", opened December 2026 [link](https://kubernetes.io/docs/concepts/configuration/configmap/) | `read` |
| <a id="r11"></a>11 | Kubernetes documentation, "Configure a Pod to Use a ConfigMap", opened December 2026 [link](https://kubernetes.io/docs/tasks/configure-pod-container/configure-pod-configmap/) | `read` |
| <a id="r12"></a>12 | Kubernetes 1.36.0, `atomic_writer.go` [link](https://raw.githubusercontent.com/kubernetes/kubernetes/v1.36.0/pkg/volume/util/atomic_writer.go) | `read` |
| <a id="r13"></a>13 | Tang and others, "Holistic Configuration Management at Facebook", *SOSP* 2015, sections 3 and 6 [link](https://sigops.org/s/conferences/sosp/2015/current/2015-Monterey/printable/008-tang.pdf) | `read` |
| <a id="r14"></a>14 | Google, "'This site may harm your computer' on every search result?!?!", 31 January 2009 [link](https://web.archive.org/web/2009id_/http://googleblog.blogspot.com/2009/01/this-site-may-harm-your-computer-on.html) | `read` |
| <a id="r15"></a>15 | Johnson, "More Details on Today's Outage", Facebook, 23 September 2010 [link](https://engineering.fb.com/2010/09/23/uncategorized/more-details-on-today-s-outage/) | `read` |
| <a id="r16"></a>16 | Cloudflare, "Cloudflare outage on November 18, 2025" [link](https://blog.cloudflare.com/18-november-2025-outage/) | `read` |
