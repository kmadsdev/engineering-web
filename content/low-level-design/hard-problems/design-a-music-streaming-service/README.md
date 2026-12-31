<!-- HP-05.140 | plan | M -->
# Design a Music Streaming Service (Spotify)
`HP-05.140` [Low-Level Design](../../README.md) › LLD Practice Problems › Hard Problems

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

In code, a music service is a queue, a player with states and a license per country. The page goes from 30 seconds of buffered sound to playlists that 200 people edit.

**Needs**: [State](../../behavioral-patterns/state/README.md), [Iterator](../../behavioral-patterns/iterator/README.md). **Leads to**: [Design a Deck of Cards](../../easy-problems/design-a-deck-of-cards/README.md), [Observer](../../behavioral-patterns/observer/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Playback -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Playback</h3></td>
    <td><code>PL-01</code></td><td>Player State Machine</td><td>Buffering, seeking, ending and every button in between</td></tr>
    <tr><td><code>PL-02</code></td><td>Buffer Arithmetic</td><td>20 s without network at 160 kbit/s</td></tr>
    <tr><td><code>PL-03</code></td><td>Gapless Playback</td><td>Opening track 18 before 17 has ended</td></tr>
    <tr><td><code>PL-04</code></td><td>Adaptive Quality</td><td>When to change the bit rate</td></tr>
    <!-- Play Queue -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Play Queue</h3></td>
    <td><code>PQ-05</code></td><td>Queue Layers</td><td>Tracks added by hand before tracks from the playlist</td></tr>
    <tr><td><code>PQ-06</code></td><td>Shuffle Order</td><td>A fixed order from a seed, so that "back" works</td></tr>
    <tr><td><code>PQ-07</code></td><td>Random Versus Felt Random</td><td>Why real chance sounds broken to listeners</td></tr>
    <tr><td><code>PQ-08</code></td><td>Playlist Edits During Playback</td><td>What happens to the queue when track 18 is removed</td></tr>
    <!-- Playlists -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Playlists</h3></td>
    <td><code>PA-09</code></td><td>Playlist Ordering</td><td>Moving a track among 400 without renumbering</td></tr>
    <tr><td><code>PA-10</code></td><td>Collaborative Edits</td><td>Two people who drag the same track</td></tr>
    <tr><td><code>PA-11</code></td><td>Unavailable Tracks</td><td>A row that stays gray instead of vanishing</td></tr>
    <!-- Catalogue Model -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Catalogue Model</h3></td>
    <td><code>CM-12</code></td><td>Recording, Track, Album</td><td>One recording on nine albums</td></tr>
    <tr><td><code>CM-13</code></td><td>Territorial Licensing</td><td>A check by country and date at each play</td></tr>
    <!-- Session -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Session</h3></td>
    <td><code>SE-14</code></td><td>Device Handover</td><td>Position, queue and who is in charge</td></tr>
    <tr><td><code>SE-15</code></td><td>Concurrent Stream Limit</td><td>Two devices that both press play</td></tr>
    <tr><td><code>SE-16</code></td><td>Play Counting</td><td>The 30 s that make a play, and how to report them offline</td></tr>
    <!-- Implementation -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Implementation</h3></td>
    <td><code>IM-17</code></td><td>Music Player Implementation</td><td>Player, queue and shuffle in Java and TypeScript</td></tr>
    <tr><td><code>IM-18</code></td><td>Simulated Listener</td><td>Random buttons and an invariant after each</td></tr>
    <!-- Growth -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Growth</h3></td>
    <td><code>GR-19</code></td><td>Offline Downloads</td><td>Keys that expire and plays reported later</td></tr>
    <tr><td><code>GR-20</code></td><td>System Boundaries</td><td>What belongs to delivery networks and to recommendations</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-21</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-22</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Buffer**: Seconds of sound that are already here
- [L1] **Player**: Loading, playing, paused, waiting
- [L2] **Queue**: What was chosen, and what comes from the playlist
- [L3] **Session**: One listener, several devices, one of them playing
- [L4] **Catalog**: Tracks that are allowed in some countries
- [L5] **Payout**: Plays that turn into money

## Reference account
Ana with 2 devices, a playlist of 400 tracks, shuffle on, repeat off

## Running example
Track 17 plays on the phone, Ana moves it to the kitchen speaker, and the network drops for 20 s
