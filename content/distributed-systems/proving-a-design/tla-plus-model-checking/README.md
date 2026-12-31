<!-- AD-08.108 | plan | L -->
# TLA+ & Model Checking
`AD-08.108` [Distributed Systems](../../README.md) › Correctness › Proving a Design

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Two withdrawals of three steps each can interleave in 20 ways, and 18 of them lose money. A person tests two. A model checker visits all of them. The page writes that account as states and steps, grows it into a commit protocol and a Raft election, fights the explosion of states, and shows what engineers at Amazon and others found.

**Needs**: [Safety & Liveness](../safety-liveness/README.md), [Lost Updates & Write Skew](../../../data-storage/isolation-locking/lost-updates-write-skew/README.md). **Leads to**: [Deterministic Simulation Testing](../deterministic-simulation-testing/README.md), [Raft](../../consensus/raft/README.md), [Property-Based Testing](../../../engineering-craft/test-techniques/property-based-testing/README.md), [Two-Phase Commit (2PC)](../../transaction-protocols/two-phase-commit/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Concurrent Withdrawals -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Concurrent Withdrawals</h3></td>
    <td><code>CW-01</code></td><td>Interleavings</td><td>20 orders, 18 lost updates, listed by a program</td></tr>
    <tr><td><code>CW-02</code></td><td>Limits of Testing</td><td>The chance of hitting a window of 1 µs, computed</td></tr>
    <tr><td><code>CW-03</code></td><td>State Graph</td><td>The account as a graph on one page</td></tr>
    <!-- Specification Language -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Specification Language</h3></td>
    <td><code>SL-04</code></td><td>Init & Next</td><td>Reading a specification of 20 lines, line by line</td></tr>
    <tr><td><code>SL-05</code></td><td>Operators, Sets & Functions</td><td>The few symbols that cover most specifications</td></tr>
    <tr><td><code>SL-06</code></td><td>PlusCal</td><td>The same account as an algorithm, and what it's translated to</td></tr>
    <tr><td><code>SL-07</code></td><td>Invariants & Temporal Properties</td><td>Types, invariants and properties over time</td></tr>
    <tr><td><code>SL-08</code></td><td>Stuttering & Refinement</td><td>Why stuttering lets one specification refine another</td></tr>
    <tr><td><code>SL-09</code></td><td>Weak & Strong Fairness</td><td>The condition without which nothing ever finishes</td></tr>
    <!-- Model Checking -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Model Checking</h3></td>
    <td><code>MC-10</code></td><td>TLC Breadth-First Search</td><td>Queue, fingerprints and the shortest path to an error</td></tr>
    <tr><td><code>MC-11</code></td><td>Counterexample Traces</td><td>The trace of the lost withdrawal, state by state</td></tr>
    <tr><td><code>MC-12</code></td><td>State Explosion</td><td>States for 2, 3 and 4 processes, measured</td></tr>
    <tr><td><code>MC-13</code></td><td>State Space Reduction</td><td>Constants, symmetry, constraints and views, with the states saved</td></tr>
    <tr><td><code>MC-14</code></td><td>Small Scope Hypothesis</td><td>Why 3 nodes find most bugs, and what they can't show</td></tr>
    <tr><td><code>MC-15</code></td><td>Apalache & TLAPS</td><td>Solvers in Apalache and proofs in TLAPS</td></tr>
    <!-- Protocol Models -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Protocol Models</h3></td>
    <td><code>PM-16</code></td><td>Network Model</td><td>Lost, repeated and reordered messages in three lines</td></tr>
    <tr><td><code>PM-17</code></td><td>Crash Model</td><td>Durable and volatile variables, and the forgotten vote again</td></tr>
    <tr><td><code>PM-18</code></td><td>Two-Phase Commit Model</td><td>From the four messages to the blocked state</td></tr>
    <tr><td><code>PM-19</code></td><td>Raft Election Model</td><td>Terms, votes and the invariant of one leader per term</td></tr>
    <tr><td><code>PM-20</code></td><td>Abstraction Level</td><td>Detail that finds bugs and detail that only costs time</td></tr>
    <!-- Code Conformance -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Code Conformance</h3></td>
    <td><code>CC-21</code></td><td>Model-Code Gap</td><td>What a correct design says about the program</td></tr>
    <tr><td><code>CC-22</code></td><td>Trace Validation</td><td>Checking real logs with the specification</td></tr>
    <tr><td><code>CC-23</code></td><td>Model-Based Test Generation</td><td>Generated cases, and what MongoDB learned from both ways</td></tr>
    <!-- Industrial Use -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Industrial Use</h3></td>
    <td><code>IU-24</code></td><td>Amazon (DynamoDB, S3)</td><td>What was found in DynamoDB, S3 and others, and in how many weeks</td></tr>
    <tr><td><code>IU-25</code></td><td>Kafka, Azure & CockroachDB</td><td>Published specifications and the bugs they found</td></tr>
    <tr><td><code>IU-26</code></td><td>P & Alloy</td><td>Which tool for which question</td></tr>
    <tr><td><code>IU-27</code></td><td>Unsuitable Problems</td><td>Designs that a table and a colleague check faster</td></tr>
    <!-- Reference -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-28</code></td><td>Symbol Table</td><td>Every operator used here with a plain reading</td></tr>
    <tr><td><code>RF-29</code></td><td>Code Lab</td><td>The account in TLA+ and in 60 lines of Python, with the same counterexample</td></tr>
    <tr><td><code>RF-30</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-31</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Variable**: One value at one instant
- [L1] **State**: All variables together
- [L2] **Step**: A formula about now and next
- [L3] **Behavior**: One path through the graph
- [L4] **State graph**: Every reachable state, millions of them
- [L5] **Invariant**: A sentence that holds in each of them
- [L6] **Design**: A protocol understood before it's built
- [L7] **Team**: Engineers who argue about a page of mathematics

## Reference model
1 account with 100, 2 withdrawals of 3 steps each (read, compute, write), 20 interleavings, checked with TLC

## Running example
Ana withdraws 60 at two cash machines at the same time from a balance of 100
