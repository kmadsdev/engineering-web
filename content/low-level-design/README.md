# Low-Level Design
`HP-05` [Engineering Archive](../README.md)

The subjects of Low-Level Design. `plan` pages have the structure, `base` pages the facts with their sources. `deep` pages are learning paths that start from zero: a scene from real life, how it works, the deep dive, and something to build.

## Start here
The pages that most others stand on, in the order to read them: [Classes & Objects](building-blocks/classes-objects/README.md) → [Enums](building-blocks/enums/README.md) → [Event Loop](execution-models/event-loop/README.md) → [Interfaces](building-blocks/interfaces/README.md) → [Encapsulation](four-pillars/encapsulation/README.md) → [Race Conditions & Critical Sections](concurrency-basics/race-conditions-critical-sections/README.md) → [Compare-and-Swap (CAS)](synchronization-primitives/compare-and-swap/README.md) → [Mutex (Mutual Exclusion)](synchronization-primitives/mutex/README.md) → [Condition Variables](synchronization-primitives/condition-variables/README.md).

```mermaid
flowchart LR
    nHP_05_01(["✓ Classes #amp; Objects"])
    nHP_05_02(["✓ Enums"])
    nHP_05_76(["✓ Event Loop"])
    nHP_05_03(["✓ Interfaces"])
    nHP_05_07(["✓ Encapsulation"])
    nHP_05_73(["✓ Race Conditions #amp; Critical Sections"])
    nHP_05_89(["✓ Compare-and-Swap (CAS)"])
    nHP_05_83(["✓ Mutex (Mutual Exclusion)"])
    nHP_05_85(["✓ Condition Variables"])
    nHP_05_01 --> nHP_05_03
    nHP_05_01 --> nHP_05_07
    nHP_05_73 --> nHP_05_89
    nHP_05_73 --> nHP_05_83
    nHP_05_89 --> nHP_05_83
    nHP_05_83 --> nHP_05_85
```
*Figure 1: The start pages. An arrow goes from what a page needs to the pages that build on it. A check mark and a rounded box mean a finished learning path.*

## Subjects
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Subject</th>
    <th>What it answers</th>
    <th>Depth</th>
</tr></thead><tbody>
    <!-- Building Blocks -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Building Blocks</h3>
    <h8>Object-Oriented Design</h8></td>
    <td nowrap><code>HP-05.01</code></td><td><a href="building-blocks/classes-objects/README.md">Classes & Objects</a></td><td>What an object is in memory, who may change it, and how a class survives a thousand callers</td><td>deep</td></tr>
    <tr><td nowrap><code>HP-05.02</code></td><td><a href="building-blocks/enums/README.md">Enums</a></td><td>How a closed set of names becomes an integer, and what breaks when the set grows</td><td>deep</td></tr>
    <tr><td nowrap><code>HP-05.03</code></td><td><a href="building-blocks/interfaces/README.md">Interfaces</a></td><td>How code calls something it has never seen, and how that promise stays kept for ten years</td><td>deep</td></tr>
    <tr><td nowrap><code>HP-05.04</code></td><td><a href="building-blocks/abstract-classes/README.md">Abstract Classes</a></td><td>What a half-finished class gives its children, and what it takes away from them</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.05</code></td><td><a href="building-blocks/immutable-objects/README.md">Immutable Objects</a></td><td>Why a value that never changes needs no lock, and what it costs to change it anyway</td><td>deep</td></tr>
    <tr><td nowrap><code>HP-05.06</code></td><td><a href="building-blocks/object-equality-hashing/README.md">Object Equality & Hashing</a></td><td>When two objects count as the same, and how one wrong hash loses data in a map</td><td>deep</td></tr>
    <!-- Four Pillars -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Four Pillars</h3>
    <h8>Object-Oriented Design</h8></td>
    <td nowrap><code>HP-05.07</code></td><td><a href="four-pillars/encapsulation/README.md">Encapsulation</a></td><td>How few lines of code can break a rule about your data, and how to keep it that way</td><td>deep</td></tr>
    <tr><td nowrap><code>HP-05.08</code></td><td><a href="four-pillars/abstraction/README.md">Abstraction</a></td><td>Which details can be hidden without lying, and what happens when they come back</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.09</code></td><td><a href="four-pillars/inheritance/README.md">Inheritance</a></td><td>What a child class really receives from its parent, and why it can't give it back</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.10</code></td><td><a href="four-pillars/polymorphism/README.md">Polymorphism</a></td><td>How one line of code runs different functions, and what each way of choosing costs</td><td>deep</td></tr>
    <!-- Class Relationships -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Class Relationships</h3>
    <h8>Object-Oriented Design</h8></td>
    <td nowrap><code>HP-05.11</code></td><td><a href="class-relationships/association/README.md">Association</a></td><td>How one object finds another, and who keeps both ends of the link true</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.12</code></td><td><a href="class-relationships/aggregation/README.md">Aggregation</a></td><td>What it means to hold a part that you don't own, and that may leave or outlive you</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.13</code></td><td><a href="class-relationships/composition/README.md">Composition</a></td><td>What owning a part means for its bytes, its lifetime, its locks and its deletion</td><td>deep</td></tr>
    <tr><td nowrap><code>HP-05.14</code></td><td><a href="class-relationships/dependency/README.md">Dependency</a></td><td>What must be rebuilt, retested and redeployed when one thing changes</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.15</code></td><td><a href="class-relationships/realization/README.md">Realization</a></td><td>How a type proves that it keeps an interface's promise, and who checks the proof</td><td>plan</td></tr>
    <!-- UML Diagrams -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>UML Diagrams</h3>
    <h8>Object-Oriented Design</h8></td>
    <td nowrap><code>HP-05.16</code></td><td><a href="uml-diagrams/class-diagrams/README.md">Class Diagrams</a></td><td>Which few boxes and lines let another engineer judge a model in two minutes</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.17</code></td><td><a href="uml-diagrams/sequence-diagrams/README.md">Sequence Diagrams</a></td><td>Who calls whom in which order, and what happens when an answer never comes</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.18</code></td><td><a href="uml-diagrams/state-machine-diagrams/README.md">State Machine Diagrams</a></td><td>Which events are legal now, and what the thing does with the ones that aren't</td><td>deep</td></tr>
    <tr><td nowrap><code>HP-05.19</code></td><td><a href="uml-diagrams/activity-diagrams/README.md">Activity Diagrams</a></td><td>Which steps of a process can run together, and where they have to wait for each other</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.20</code></td><td><a href="uml-diagrams/use-case-diagrams/README.md">Use Case Diagrams</a></td><td>Who wants what from the system, and why the text matters more than the ovals</td><td>plan</td></tr>
    <!-- Simplicity -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Simplicity</h3>
    <h8>Design Principles</h8></td>
    <td nowrap><code>HP-05.21</code></td><td><a href="simplicity/dry-principle/README.md">DRY Principle</a></td><td>Which repetitions are one fact written twice, and which only look alike</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.22</code></td><td><a href="simplicity/yagni-principle/README.md">YAGNI Principle</a></td><td>What a feature costs before anybody uses it, and which early decisions are worth it anyway</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.23</code></td><td><a href="simplicity/kiss-principle/README.md">KISS Principle</a></td><td>How to measure whether something is simple, and where the complexity goes when you remove it</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.24</code></td><td><a href="simplicity/principle-of-least-astonishment/README.md">Principle of Least Astonishment</a></td><td>How to find out what a caller expects, and what a surprise costs once it's public</td><td>plan</td></tr>
    <!-- SOLID -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>SOLID</h3>
    <h8>Design Principles</h8></td>
    <td nowrap><code>HP-05.25</code></td><td><a href="solid/single-responsibility/README.md">Single Responsibility</a></td><td>Whose request can force this file to change, and why the answer should be one group</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.26</code></td><td><a href="solid/open-closed/README.md">Open/Closed</a></td><td>Where to put the point that new code plugs into, and why most code shouldn't have one</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.27</code></td><td><a href="solid/liskov-substitution/README.md">Liskov Substitution</a></td><td>When a subtype can stand in for its parent without any caller noticing</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.28</code></td><td><a href="solid/interface-segregation/README.md">Interface Segregation</a></td><td>Why a caller should see only the methods it uses, and what it saves when it does</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.29</code></td><td><a href="solid/dependency-inversion/README.md">Dependency Inversion</a></td><td>Which way the arrows between modules should point, and who owns the interface between them</td><td>plan</td></tr>
    <!-- Coupling & Cohesion -->
    <tr><td rowspan="8" align="left" valign="middle">
    <h3>Coupling & Cohesion</h3>
    <h8>Design Principles</h8></td>
    <td nowrap><code>HP-05.30</code></td><td><a href="coupling-cohesion/high-cohesion-low-coupling/README.md">High Cohesion & Low Coupling</a></td><td>How to cut a system so that one change stays in one place</td><td>deep</td></tr>
    <tr><td nowrap><code>HP-05.31</code></td><td><a href="coupling-cohesion/separation-of-concerns/README.md">Separation of Concerns</a></td><td>How to think about one thing at a time, and what to do with concerns that refuse to be separated</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.32</code></td><td><a href="coupling-cohesion/composition-over-inheritance/README.md">Composition Over Inheritance</a></td><td>Why behavior is better assembled from parts than received from a parent</td><td>deep</td></tr>
    <tr><td nowrap><code>HP-05.33</code></td><td><a href="coupling-cohesion/law-of-demeter/README.md">Law of Demeter</a></td><td>How far through other people's objects your code may reach</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.34</code></td><td><a href="coupling-cohesion/tell-dont-ask/README.md">Tell, Don't Ask</a></td><td>Where a decision should live when the data for it is somewhere else</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.35</code></td><td><a href="coupling-cohesion/command-query-separation/README.md">Command-Query Separation</a></td><td>Why a question shouldn't change the answer, and which operations must do both</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.36</code></td><td><a href="coupling-cohesion/dependency-injection/README.md">Dependency Injection</a></td><td>Who builds the objects, in which order, and how a program of 2,000 parts gets wired</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.37</code></td><td><a href="coupling-cohesion/deep-vs-shallow-modules/README.md">Deep vs Shallow Modules</a></td><td>How much a module hides behind what it shows, and why that ratio decides its worth</td><td>deep</td></tr>
    <!-- Creational Patterns -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Creational Patterns</h3>
    <h8>Design Patterns</h8></td>
    <td nowrap><code>HP-05.38</code></td><td><a href="creational-patterns/singleton/README.md">Singleton</a></td><td>How to make exactly one object, one of what, and why the global access hurts more than the count</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.39</code></td><td><a href="creational-patterns/factory-method/README.md">Factory Method</a></td><td>How code creates an object whose class it can't name</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.40</code></td><td><a href="creational-patterns/abstract-factory/README.md">Abstract Factory</a></td><td>How to create objects that must match each other, without naming the family everywhere</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.41</code></td><td><a href="creational-patterns/builder/README.md">Builder</a></td><td>How to construct an object with 20 settings and still never see it half finished</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.42</code></td><td><a href="creational-patterns/prototype/README.md">Prototype</a></td><td>How to make a new object by copying one, and how deep the copy has to go</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.43</code></td><td><a href="creational-patterns/object-pool/README.md">Object Pool</a></td><td>When keeping an object is cheaper than making one, and what comes back dirty</td><td>plan</td></tr>
    <!-- Structural Patterns -->
    <tr><td rowspan="7" align="left" valign="middle">
    <h3>Structural Patterns</h3>
    <h8>Design Patterns</h8></td>
    <td nowrap><code>HP-05.44</code></td><td><a href="structural-patterns/adapter/README.md">Adapter</a></td><td>How to make two contracts fit when neither side can change</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.45</code></td><td><a href="structural-patterns/bridge/README.md">Bridge</a></td><td>How to let two things vary on their own when a class tree would multiply them</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.46</code></td><td><a href="structural-patterns/composite/README.md">Composite</a></td><td>How one operation can treat a leaf and a tree of 100,000 nodes the same way</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.47</code></td><td><a href="structural-patterns/decorator/README.md">Decorator</a></td><td>How to add behavior around a call without touching it, and why the order of layers matters</td><td>deep</td></tr>
    <tr><td nowrap><code>HP-05.48</code></td><td><a href="structural-patterns/facade/README.md">Facade</a></td><td>How to give most callers one easy door without locking the others out</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.49</code></td><td><a href="structural-patterns/flyweight/README.md">Flyweight</a></td><td>How a million objects can share the parts that never differ</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.50</code></td><td><a href="structural-patterns/proxy/README.md">Proxy</a></td><td>How to stand in front of an object and decide if, when and where the real call happens</td><td>plan</td></tr>
    <!-- Behavioral Patterns -->
    <tr><td rowspan="12" align="left" valign="middle">
    <h3>Behavioral Patterns</h3>
    <h8>Design Patterns</h8></td>
    <td nowrap><code>HP-05.51</code></td><td><a href="behavioral-patterns/iterator/README.md">Iterator</a></td><td>How to walk a collection you can't see into, and what happens when it changes under you</td><td>deep</td></tr>
    <tr><td nowrap><code>HP-05.52</code></td><td><a href="behavioral-patterns/observer/README.md">Observer</a></td><td>How an object tells others that it changed without knowing them, and who gets hurt</td><td>deep</td></tr>
    <tr><td nowrap><code>HP-05.53</code></td><td><a href="behavioral-patterns/strategy/README.md">Strategy</a></td><td>How to hand an algorithm to code that only knows when to run it</td><td>deep</td></tr>
    <tr><td nowrap><code>HP-05.54</code></td><td><a href="behavioral-patterns/command/README.md">Command</a></td><td>What becomes possible when a call is turned into a thing you can store</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.55</code></td><td><a href="behavioral-patterns/state/README.md">State</a></td><td>How to write a state machine so that a missing case can't hide</td><td>deep</td></tr>
    <tr><td nowrap><code>HP-05.56</code></td><td><a href="behavioral-patterns/template-method/README.md">Template Method</a></td><td>How a parent fixes the order of steps and lets others fill in a few of them</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.57</code></td><td><a href="behavioral-patterns/visitor/README.md">Visitor</a></td><td>How to add an operation to 60 node types without opening one of them</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.58</code></td><td><a href="behavioral-patterns/mediator/README.md">Mediator</a></td><td>How to replace 45 conversations between 10 objects with one place that decides</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.59</code></td><td><a href="behavioral-patterns/memento/README.md">Memento</a></td><td>How to save an object's past without showing anyone what is inside</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.60</code></td><td><a href="behavioral-patterns/chain-of-responsibility/README.md">Chain of Responsibility</a></td><td>How a request travels past handlers until one takes it, and what happens if none does</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.61</code></td><td><a href="behavioral-patterns/interpreter/README.md">Interpreter</a></td><td>When a small language is the right answer, and how to run one without regret</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.62</code></td><td><a href="behavioral-patterns/null-object/README.md">Null Object</a></td><td>When doing nothing is a correct answer, and when it hides a failure</td><td>plan</td></tr>
    <!-- Application Patterns -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Application Patterns</h3>
    <h8>Design Patterns</h8></td>
    <td nowrap><code>HP-05.63</code></td><td><a href="application-patterns/repository/README.md">Repository</a></td><td>How business code can ask for objects as if they were all in memory, and where that fails</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.64</code></td><td><a href="application-patterns/unit-of-work/README.md">Unit of Work</a></td><td>How changes to many objects become one transaction in the right order</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.65</code></td><td><a href="application-patterns/active-record-vs-data-mapper/README.md">Active Record vs Data Mapper</a></td><td>Whether an object should know its own table, and when that question becomes expensive</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.66</code></td><td><a href="application-patterns/data-transfer-objects/README.md">Data Transfer Objects (DTOs)</a></td><td>Why the shape that travels shouldn't be the shape you work with</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.67</code></td><td><a href="application-patterns/specification/README.md">Specification</a></td><td>How one business rule can check an object, build a query and explain a refusal</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.68</code></td><td><a href="application-patterns/mvc-mvp-mvvm/README.md">MVC, MVP & MVVM</a></td><td>Where the state of a screen lives, and who is allowed to change it</td><td>plan</td></tr>
    <!-- Concurrency Basics -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Concurrency Basics</h3>
    <h8>Concurrency & Multithreading</h8></td>
    <td nowrap><code>HP-05.69</code></td><td><a href="concurrency-basics/introduction-to-concurrency/README.md">Introduction to Concurrency</a></td><td>What changes in a program the moment two things are in progress at once</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.70</code></td><td><a href="concurrency-basics/concurrency-vs-parallelism/README.md">Concurrency vs Parallelism</a></td><td>Whether your problem is many things in progress or one thing that must finish sooner</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.71</code></td><td><a href="concurrency-basics/processes-vs-threads/README.md">Processes vs Threads</a></td><td>What two workers should share, and who dies when one of them crashes</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.72</code></td><td><a href="concurrency-basics/thread-lifecycle-states/README.md">Thread Lifecycle & States</a></td><td>What a thread is doing right now, and how to make it stop</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.73</code></td><td><a href="concurrency-basics/race-conditions-critical-sections/README.md">Race Conditions & Critical Sections</a></td><td>How the order of events decides the result, and how to find the smallest part that must not be split</td><td>deep</td></tr>
    <tr><td nowrap><code>HP-05.74</code></td><td><a href="concurrency-basics/memory-models-happens-before/README.md">Memory Models & Happens-Before</a></td><td>Which writes of another thread you're allowed to see, and what the language promises if you ask properly</td><td>deep</td></tr>
    <!-- Execution Models -->
    <tr><td rowspan="8" align="left" valign="middle">
    <h3>Execution Models</h3>
    <h8>Concurrency & Multithreading</h8></td>
    <td nowrap><code>HP-05.75</code></td><td><a href="execution-models/virtual-threads-coroutines/README.md">Virtual Threads & Coroutines</a></td><td>How a million tasks can wait at the same time on 8 kernel threads</td><td>deep</td></tr>
    <tr><td nowrap><code>HP-05.76</code></td><td><a href="execution-models/event-loop/README.md">Event Loop</a></td><td>How one thread serves 10,000 connections, and why one slow function stops them all</td><td>deep</td></tr>
    <tr><td nowrap><code>HP-05.77</code></td><td><a href="execution-models/futures-async-await/README.md">Futures & Async/Await</a></td><td>How a value that doesn't exist yet can be passed around, combined, failed and canceled</td><td>deep</td></tr>
    <tr><td nowrap><code>HP-05.78</code></td><td><a href="execution-models/actor-model/README.md">Actor Model</a></td><td>What a program looks like when nothing is shared and everything is sent</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.79</code></td><td><a href="execution-models/channels/README.md">Channels (CSP)</a></td><td>How two tasks hand over a value, and what the size of the buffer between them means</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.80</code></td><td><a href="execution-models/fork-join-work-stealing/README.md">Fork-Join & Work Stealing</a></td><td>How to split one job over many cores when nobody knows how long the pieces take</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.81</code></td><td><a href="execution-models/structured-concurrency/README.md">Structured Concurrency</a></td><td>Why no task should outlive the block that started it</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.82</code></td><td><a href="execution-models/reactive-streams/README.md">Reactive Streams</a></td><td>How a slow reader tells a fast writer to wait, without blocking a thread</td><td>plan</td></tr>
    <!-- Synchronization Primitives -->
    <tr><td rowspan="11" align="left" valign="middle">
    <h3>Synchronization Primitives</h3>
    <h8>Concurrency & Multithreading</h8></td>
    <td nowrap><code>HP-05.83</code></td><td><a href="synchronization-primitives/mutex/README.md">Mutex (Mutual Exclusion)</a></td><td>How one word in memory lets one thread in and puts the others to sleep</td><td>deep</td></tr>
    <tr><td nowrap><code>HP-05.84</code></td><td><a href="synchronization-primitives/semaphores/README.md">Semaphores</a></td><td>How to let exactly n in, and why a semaphore isn't a mutex</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.85</code></td><td><a href="synchronization-primitives/condition-variables/README.md">Condition Variables</a></td><td>How to sleep until something is true, without missing the moment</td><td>deep</td></tr>
    <tr><td nowrap><code>HP-05.86</code></td><td><a href="synchronization-primitives/coarse-grained-vs-fine-grained-locking/README.md">Coarse-Grained vs Fine-Grained Locking</a></td><td>How many locks a structure needs, and what each additional one costs</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.87</code></td><td><a href="synchronization-primitives/reentrant-locks/README.md">Reentrant Locks</a></td><td>What happens when a thread locks what it already holds, and why some languages forbid it</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.88</code></td><td><a href="synchronization-primitives/try-lock-timed-locking/README.md">Try-Lock & Timed Locking</a></td><td>What to do instead of waiting for a lock, and why giving up needs a plan</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.89</code></td><td><a href="synchronization-primitives/compare-and-swap/README.md">Compare-and-Swap (CAS)</a></td><td>How to change shared memory without a lock, if and only if nobody else did</td><td>deep</td></tr>
    <tr><td nowrap><code>HP-05.90</code></td><td><a href="synchronization-primitives/atomics-memory-barriers/README.md">Atomics & Memory Barriers</a></td><td>Which order to ask for, and what each word costs in instructions</td><td>deep</td></tr>
    <tr><td nowrap><code>HP-05.91</code></td><td><a href="synchronization-primitives/spinlocks/README.md">Spinlocks</a></td><td>When waiting in a loop beats sleeping, and why it's a trap in user space</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.92</code></td><td><a href="synchronization-primitives/barriers-latches/README.md">Barriers & Latches</a></td><td>How threads wait for each other, once or round after round</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.93</code></td><td><a href="synchronization-primitives/lock-free-data-structures/README.md">Lock-Free Data Structures</a></td><td>How threads can share a structure so that a stopped thread never stops the others</td><td>plan</td></tr>
    <!-- Concurrency Challenges -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Concurrency Challenges</h3>
    <h8>Concurrency & Multithreading</h8></td>
    <td nowrap><code>HP-05.94</code></td><td><a href="concurrency-challenges/deadlock/README.md">Deadlock</a></td><td>How two threads can wait for each other for ever, and how to make it impossible</td><td>deep</td></tr>
    <tr><td nowrap><code>HP-05.95</code></td><td><a href="concurrency-challenges/livelock/README.md">Livelock</a></td><td>How everyone can be busy and nobody gets anywhere</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.96</code></td><td><a href="concurrency-challenges/starvation/README.md">Starvation</a></td><td>How one thread can wait for ever while the system looks fast</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.97</code></td><td><a href="concurrency-challenges/priority-inversion/README.md">Priority Inversion</a></td><td>How a task of low importance can stop the most important one</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.98</code></td><td><a href="concurrency-challenges/lock-contention/README.md">Lock Contention</a></td><td>Why adding cores made it slower, and which lock is to blame</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.99</code></td><td><a href="concurrency-challenges/aba-problem/README.md">ABA Problem</a></td><td>How a value can look unchanged after everything changed, and four ways to notice</td><td>plan</td></tr>
    <!-- Concurrency Patterns -->
    <tr><td rowspan="7" align="left" valign="middle">
    <h3>Concurrency Patterns</h3>
    <h8>Concurrency & Multithreading</h8></td>
    <td nowrap><code>HP-05.100</code></td><td><a href="concurrency-patterns/signaling-pattern/README.md">Signaling Pattern</a></td><td>How one thread tells another that something has happened, without either being lost</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.101</code></td><td><a href="concurrency-patterns/thread-pool-pattern/README.md">Thread Pool Pattern</a></td><td>How many threads, how long a queue, and what to do with the task that doesn't fit</td><td>deep</td></tr>
    <tr><td nowrap><code>HP-05.102</code></td><td><a href="concurrency-patterns/producer-consumer-pattern/README.md">Producer-Consumer Pattern</a></td><td>How two sides with different speeds work together without losing data or memory</td><td>deep</td></tr>
    <tr><td nowrap><code>HP-05.103</code></td><td><a href="concurrency-patterns/reader-writer-pattern/README.md">Reader-Writer Pattern</a></td><td>How many can read at once while one writes, and why this lock often disappoints</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.104</code></td><td><a href="concurrency-patterns/reactor-proactor/README.md">Reactor & Proactor</a></td><td>Who reads the bytes, your program after a hint or the kernel before it calls you</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.105</code></td><td><a href="concurrency-patterns/double-checked-locking/README.md">Double-Checked Locking</a></td><td>Why a famous trick to skip a lock was broken for ten years, and the one word that repairs it</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.106</code></td><td><a href="concurrency-patterns/thread-confinement/README.md">Thread Confinement</a></td><td>How to avoid sharing altogether, and how to prove that nobody shares by accident</td><td>plan</td></tr>
    <!-- Easy Problems -->
    <tr><td rowspan="9" align="left" valign="middle">
    <h3>Easy Problems</h3>
    <h8>LLD Practice Problems</h8></td>
    <td nowrap><code>HP-05.107</code></td><td><a href="easy-problems/design-a-parking-lot/README.md">Design a Parking Lot</a></td><td>How to give 500 spots to cars that arrive together, and charge each one the right amount</td><td>deep</td></tr>
    <tr><td nowrap><code>HP-05.108</code></td><td><a href="easy-problems/design-stack-overflow/README.md">Design Stack Overflow</a></td><td>How votes, reputation and an accepted answer stay consistent when people change their minds</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.109</code></td><td><a href="easy-problems/design-a-vending-machine/README.md">Design a Vending Machine</a></td><td>How a machine takes coins, gives change and never keeps both money and chocolate</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.110</code></td><td><a href="easy-problems/design-a-logging-framework/README.md">Design a Logging Framework</a></td><td>How to record 100,000 lines per second without slowing the program that writes them</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.111</code></td><td><a href="easy-problems/design-a-traffic-signal-system/README.md">Design a Traffic Signal System</a></td><td>How to change lights so that two greens that cross can never happen</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.112</code></td><td><a href="easy-problems/design-a-task-management-system/README.md">Design a Task Management System</a></td><td>How tasks, blockers and order in a list stay right when a whole team edits them</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.113</code></td><td><a href="easy-problems/design-tic-tac-toe/README.md">Design Tic-Tac-Toe</a></td><td>How to find a winner in one step, and what changes when the board grows to 1,000 by 1,000</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.114</code></td><td><a href="easy-problems/design-snakes-ladders/README.md">Design Snakes & Ladders</a></td><td>How to model a game that is only a table and a die, and how to test luck</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.115</code></td><td><a href="easy-problems/design-a-deck-of-cards/README.md">Design a Deck of Cards</a></td><td>How to shuffle fairly, and how one deck serves many games</td><td>plan</td></tr>
    <!-- Medium Problems -->
    <tr><td rowspan="16" align="left" valign="middle">
    <h3>Medium Problems</h3>
    <h8>LLD Practice Problems</h8></td>
    <td nowrap><code>HP-05.116</code></td><td><a href="medium-problems/design-an-atm/README.md">Design an ATM</a></td><td>How the account, the paper money and the customer's hand end up agreeing</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.117</code></td><td><a href="medium-problems/design-a-social-network/README.md">Design a Social Network (Facebook, LinkedIn)</a></td><td>Who may see what, and how a friendship stays the same from both sides</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.118</code></td><td><a href="medium-problems/design-an-lru-cache/README.md">Design an LRU Cache</a></td><td>How to find and forget in constant time, and why real caches stopped keeping the list</td><td>deep</td></tr>
    <tr><td nowrap><code>HP-05.119</code></td><td><a href="medium-problems/design-a-pub-sub-system/README.md">Design a Pub/Sub System</a></td><td>How one message reaches many readers in one program without the slowest holding the rest</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.120</code></td><td><a href="medium-problems/design-an-elevator-system/README.md">Design an Elevator System</a></td><td>Which car should answer which call, and how to be sure the doors never open in between</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.121</code></td><td><a href="medium-problems/design-a-car-rental-system/README.md">Design a Car Rental System</a></td><td>How to promise a class of car for next week without knowing which car it will be</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.122</code></td><td><a href="medium-problems/design-an-online-auction-system/README.md">Design an Online Auction System</a></td><td>Who wins when two bids arrive in the last second, and who says when that second ends</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.123</code></td><td><a href="medium-problems/design-a-hotel-management-system/README.md">Design a Hotel Management System</a></td><td>How to sell nights of a room type, more than you have, and still give everybody a bed</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.124</code></td><td><a href="medium-problems/design-a-digital-wallet/README.md">Design a Digital Wallet</a></td><td>How money moves from one balance to another so that no cent appears or disappears</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.125</code></td><td><a href="medium-problems/design-an-airline-management-system/README.md">Design an Airline Management System</a></td><td>How seats are sold on flights that change planes, crews and times after the sale</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.126</code></td><td><a href="medium-problems/design-a-library-management-system/README.md">Design a Library Management System</a></td><td>How to lend copies of a book, and who gets the next one that comes back</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.127</code></td><td><a href="medium-problems/design-a-restaurant-management-system/README.md">Design a Restaurant Management System</a></td><td>How four plates for one table become ready at the same minute</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.128</code></td><td><a href="medium-problems/design-a-meeting-scheduler/README.md">Design a Meeting Scheduler</a></td><td>How to find a free hour for 8 people and a room, in 4 time zones, every second Tuesday</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.129</code></td><td><a href="medium-problems/design-an-in-memory-file-system/README.md">Design an In-Memory File System</a></td><td>How a path becomes a file, and how to move a folder while others walk through it</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.130</code></td><td><a href="medium-problems/design-a-text-editor-with-undo/README.md">Design a Text Editor with Undo</a></td><td>How to insert a letter into a 100 MB file in no time, and take it back again</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.131</code></td><td><a href="medium-problems/design-a-package-locker/README.md">Design a Package Locker</a></td><td>How to fit parcels into boxes of 3 sizes and open the right door for the right person</td><td>plan</td></tr>
    <!-- Hard Problems -->
    <tr><td rowspan="12" align="left" valign="middle">
    <h3>Hard Problems</h3>
    <h8>LLD Practice Problems</h8></td>
    <td nowrap><code>HP-05.132</code></td><td><a href="hard-problems/design-cricinfo/README.md">Design CricInfo</a></td><td>How one ball changes ten numbers, and how to correct a ball from two overs ago</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.133</code></td><td><a href="hard-problems/design-splitwise/README.md">Design Splitwise</a></td><td>How shared costs become debts, and how few payments can settle them</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.134</code></td><td><a href="hard-problems/design-a-chess-game/README.md">Design a Chess Game</a></td><td>How to know every legal move, and prove by counting to 119,060,324 that you do</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.135</code></td><td><a href="hard-problems/design-a-ride-sharing-service/README.md">Design a Ride-Sharing Service (Uber)</a></td><td>How one driver gets exactly one trip, and what the trip costs when the plan changes</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.136</code></td><td><a href="hard-problems/design-a-course-registration-system/README.md">Design a Course Registration System</a></td><td>How 20,000 students get their seats in the first minute, and who moves up from the waiting list</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.137</code></td><td><a href="hard-problems/design-a-ticket-booking-system/README.md">Design a Ticket Booking System (Movies, Concerts)</a></td><td>How to hold a seat while someone types a card number, and sell it exactly once</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.138</code></td><td><a href="hard-problems/design-an-online-shopping-system/README.md">Design an Online Shopping System (Amazon)</a></td><td>How a cart becomes an order with the right price, the right stock and one payment</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.139</code></td><td><a href="hard-problems/design-a-stock-brokerage-system/README.md">Design a Stock Brokerage System</a></td><td>How an order finds its counterpart, and how the broker never lets a client spend money twice</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.140</code></td><td><a href="hard-problems/design-a-music-streaming-service/README.md">Design a Music Streaming Service (Spotify)</a></td><td>What plays next, on which device, and who gets paid for it</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.141</code></td><td><a href="hard-problems/design-a-food-delivery-service/README.md">Design a Food Delivery Service (Swiggy)</a></td><td>How three parties who can all say no still bring a warm meal in 35 minutes</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.142</code></td><td><a href="hard-problems/design-a-spreadsheet/README.md">Design a Spreadsheet (Excel)</a></td><td>How one changed cell updates exactly the cells that depend on it, in the right order</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.143</code></td><td><a href="hard-problems/design-a-rules-engine/README.md">Design a Rules Engine</a></td><td>How a business can change its rules every day without surprising itself</td><td>plan</td></tr>
    <!-- Concurrency Problems -->
    <tr><td rowspan="10" align="left" valign="middle">
    <h3>Concurrency Problems</h3>
    <h8>LLD Practice Problems</h8></td>
    <td nowrap><code>HP-05.144</code></td><td><a href="concurrency-problems/print-foobar-alternately/README.md">Print FooBar Alternately</a></td><td>How two threads take turns, and what each way of taking turns costs</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.145</code></td><td><a href="concurrency-problems/print-zero-even-odd/README.md">Print Zero Even Odd</a></td><td>How to steer three threads when the next one depends on a count</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.146</code></td><td><a href="concurrency-problems/fizz-buzz-multithreaded/README.md">Fizz Buzz Multithreaded</a></td><td>How four threads share one counter when each has its own rule for when to act</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.147</code></td><td><a href="concurrency-problems/building-h2o-molecule/README.md">Building H2O Molecule</a></td><td>How to group threads as two and one, so that no molecule mixes with the next</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.148</code></td><td><a href="concurrency-problems/design-a-thread-safe-cache-with-ttl/README.md">Design a Thread-Safe Cache with TTL</a></td><td>How to forget on time, load once and never serve a value that was already replaced</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.149</code></td><td><a href="concurrency-problems/design-a-concurrent-hashmap/README.md">Design a Concurrent HashMap</a></td><td>How many threads can use one table, even while it moves to a larger one</td><td>deep</td></tr>
    <tr><td nowrap><code>HP-05.150</code></td><td><a href="concurrency-problems/design-a-thread-safe-blocking-queue/README.md">Design a Thread-Safe Blocking Queue</a></td><td>How to write the queue that every thread pool stands on, and show that it never loses an item</td><td>deep</td></tr>
    <tr><td nowrap><code>HP-05.151</code></td><td><a href="concurrency-problems/design-a-concurrent-bloom-filter/README.md">Design a Concurrent Bloom Filter</a></td><td>Why a structure that only ever sets bits needs almost no synchronization</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.152</code></td><td><a href="concurrency-problems/multi-threaded-merge-sort/README.md">Multi-Threaded Merge Sort</a></td><td>Why 10 cores make a sort perhaps 5 times faster, and which step is to blame</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-05.153</code></td><td><a href="concurrency-problems/dining-philosophers/README.md">Dining Philosophers</a></td><td>Five threads, five forks, and which cure costs how much eating</td><td>plan</td></tr>
</tbody></table>
