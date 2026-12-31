# Decisions

Each one: what was decided, why, and what was rejected.

## Build and content

1. **No framework, a prerender script of about 100 lines.** The site has seven kinds of pages and no server. Rejected: Astro, Next.js and React Router's framework mode. They'd bring a content pipeline that the archive's dialect doesn't fit into, and more to learn for whoever comes next.
2. **The archive's text is in a page only once.** The HTML holds it, and the page's data has an empty place instead. React leaves it as it is when it takes the page over. A finished page is 41 KB compressed. With the text in the data as well, each page would hold it twice.
3. **Moving to another page fetches its HTML file and reads the data out of it.** So there's one file per page and not a second one with JSON, and a page that was fetched ahead is also the page that a reload gets. Rejected: a JSON file per page.
4. **The index of an area comes from its `README.md`**, which a script of the archive writes from `map.yaml`. Rejected: reading `map.yaml`, because it needs a YAML parser and doesn't have the paths and questions.
5. **The parser is made for the dialect and stops at what it doesn't know.** A missing picture, a link to nothing or a slow motion without texts is reported, and in the deployment the build fails. Rejected: showing the archive's HTML tables of topics as they are. They're read as data.
6. **Links to areas that aren't on the site become dotted text** with "not on the site yet". Rejected: links to the files of the archive, because the reader would land on a raw page outside of the site.
   A link to a topic that isn't on its page any more goes to the top of that page, and the build prints it. That's a slip in the archive, and it shouldn't hold back the deployment of all other pages.
7. **Mermaid runs during `pnpm sync`, in the version that the archive uses (11.16.0, decision 56).** So the diagrams are the same as there, no reader downloads 3.5 MB, and the deployment needs no Mermaid. Text in them is SVG text in Arial or Helvetica, because pictures can't use the site's font.
8. **Dark drawings are second files with other colors.** The build maps each color: gray changes sides, a tint is thinned with the card instead of white, a strong color stays or gets lighter. Rejected: CSS variables, because a picture in an `<img>` can't see the page's variables, and `filter: invert`, because it turns blue into orange.
9. **Photos are WebP in 720 and 1,152 px**, made during the sync. Rejected: AVIF. It saves a little more, but each photo would need a second format for old browsers.

## Reading

10. **The levels are tabs, and the closed ones are `hidden="until-found"`.** The browser's own search finds text in them and opens the right one. React writes only `hidden`, so the build and an effect set the value. In a browser without it the closed levels are simply hidden.
11. **"Continue" remembers the topic that was last in the upper part of the window**, not only the page. Outlines aren't remembered: nobody wants to come back to them.
12. **The panel on the right starts open on subjects and closed elsewhere.** On a subject it's the list of contents. On an overview the room is worth more.
13. **A source number shows its source in the panel.** On a phone it comes up from the bottom. The text stays where it was.
14. **"Start with" leads to the first finished page of the reading path**, although an outline stands before it. A beginner shouldn't meet an outline first.
15. **"Check yourself" asks for the right correction, not for true or false.** All sentences in the table "What People Get Wrong" are wrong, so true or false would be no question. The other two answers are corrections of other sentences.

## Slow motion

16. **The player moves the clock of the drawing by hand**, frame by frame. So all parts show the same moment, a step can stop at its end, and a change of colors keeps the place. The texts of the steps come from the captions in the drawing, because the `<desc>` of three drawings doesn't list them.
17. **One step plays and then waits.** With reduced motion it shows the end of the step at once.

## Labs

18. **A lab is a model and a drawing in two files.** Tests compare the model with the numbers in `content/`, so a changed page shows up as a failed test.
19. **Values that the pages don't have are chosen for the lab**: 5,000 questions a second for one copy of the program (Request path) and the room in the order book (Slow mail), both marked in the lab. In "Follow a packet" the office computer and its port 62001 are invented, from the range that the page gives for Windows.
20. **Request path calculates the wait with the Erlang C formula** for 24 cores and 2 ms per load. The page gives the trips and the limit, but no wait in between. When more comes than the database can do, the lab says "no end" and no number.
21. **Race shows all ten orders.** Only one of them is wrong, and the text says at once that this doesn't mean one time in ten.
22. **A lab is solved when the setting stands still for 0.7 s**, so that dragging a slider past the answer doesn't count.
23. **Labs load when they come near the window.** Their room is kept free, so nothing jumps.

## Look

24. **Colors, radii and distances are read from Cloudscape's design tokens at build time**, only those that are used. Its components would load several times as much as the whole site.
25. **The page's background is a shade off white** (`#fbfbfc`, and `#0f141a` in the dark), so that the white containers stand out.
26. **Colors of code are the site's own**, because the tokens have none. They were checked for contrast in both themes.
27. **Outlines have dashed borders and no white containers**, and in lists they're gray. That a page isn't finished should be seen before it's read.
28. **Texts, drawings, programs and code are under one license, MIT.** A reader who wants to reuse a page has to understand only one set of terms. Photos keep their own licenses, which stand below each photo and in the table of the About page. Rejected: a Creative Commons license for the texts, because then a page and the program in it would have different rules.

## Review, round 1

29. **The search compares words without a regular expression.** The words "stale-set race" made an invalid expression, and the error emptied the whole window. A test now searches for words with signs in them. Rejected: escaping the signs, which is what failed.
30. **A first visit shows no "0 of 549".** The progress line says how many topics the finished pages have and how one is counted. The bar appears with the first topic that's marked as read. A zero is a discouraging first sentence.
31. **"Open on its own page" instead of "Open alone".** A label says what happens after the click.
32. **A link to a topic moves the keyboard's place to that topic**, as a link inside of a page does in a browser. Before, the next Tab started at the top of the page. Not while the search is still open.
33. **Headings inside a lab keep their look and get their level from the lab's frame** (`aria-level`). A lab stands under an `h1`, an `h2` or an `h3`, and a fixed `h4` skipped levels.
34. **A lab's red line says the reason, not only the limit**: how much reaches the database, how much it can answer, and what happens to the rest. The switch of the replay is called "The price is: not in the cache / in the cache", because "The copy is: missing / there" needs the page to be understood.
35. **What a lab makes up is marked in the lab**, not only here: the office computer and its port in "Follow a packet".
36. **Between 720 and 899 px the top bar drops the word of the theme and narrows the search.** That's a laptop at 200 % zoom, where "About" stood outside of the window and the page scrolled sideways.
37. **The About page names Cloudflare.** The site itself has no accounts and sets no cookies, and progress stays in the browser. Cloudflare delivers the site and counts visits with a small script of its own, a setting of the whole domain. The site doesn't block it. The earlier sentence said that nobody counts visitors, which wasn't true.
38. **Without JavaScript a finished page shows all its levels, one below the other**, and no tabs. Before, only Level 1 could be read: the other levels were closed, and the tabs that open them need a script. A `noscript` style in `index.html` does it. The labs, the search and "Check yourself" still need JavaScript, and the labs say so.
39. **A first read topic shows as "under 1 %".** One of 549 rounded to "0 %", next to the sentence that says the reader has read one.

## Review, round 2

40. **A part that fails says so in its own place.** A lab, a slow motion, "Check yourself" and the search each stand in a guard. If one throws an error, one sentence takes its place and the rest of the page goes on. Before, any error emptied the window. The address parameter `?break=lab` (or `player`, `quiz`, `search`) forces the failure after the page has loaded. Only the browser test uses it. Rejected: one guard around the whole page, which would still lose the text.
41. **Request path tells one story when the database is full.** The shop sends away what the database can't answer, so that the line doesn't grow without end. Those who get in wait "long", without a number, because the page gives none for a full database. Before, the lab showed "Sent away" and "Wait: no end" side by side.
42. **A link "All chapters" stands next to the start button.** On a phone the chapters are about 4,000 px down. The order of the overview stays.
43. **Without JavaScript, buttons that do nothing are hidden**: the tabs, "Next", "Mark as read", "Copy", the full-size button, the search, the theme, the two toggles of the frame, the player's bar, "Check yourself", and the filter of the subject table. The table's column heads stay, because they hold the names of the columns.
44. **Request path shows the time that one request spends at the cache and at the database**, on the boxes themselves. Consignado Cloud does the same with its orders. So the reader sees where the time goes, and not only the sum below the drawing.

## More areas

45. **All texts of an area stand in `src/areas.ts`**, in the order of the menus: name, first sentence, line, description and the lab at the top. The start page, the page titles, the About page and the browser test read the list. Before, a new area meant changes in seven files. The title of the start page names no area any more, because a title with ten names can't be read. Rejected: one file per area, because the order would need a place of its own.
46. **"Lose the answer" is the lab at the top of Backend & APIs.** A phone call that breaks off needs no word of computer science, and one click shows the harm. In the lab Ben's bakery takes the money itself: the page's shop, payment company and bank are three, and two books are enough to show why both must know the word. The five breaks A to E are those of the page's `crash_lab.py`, and a test compares all ten rows.
47. **"Check yourself" finds its table by the head row** ("People say", "People think"), with two or three columns, or a list of bold sentences. Before, four finished pages of Backend & APIs and Bounded Contexts had no questions, and on some pages the head row was one of them.

## Drawings on a phone

48. **Below 700 px a drawing keeps the width at which its smallest text is 10 px high, and scrolls inside its frame.** The build reads the smallest text of each file, so most drawings are 662 px wide instead of 860, and half of one is visible at once. A line below says "Swipe sideways to see the rest", and only if something is hidden. Rejected: turning the drawing by 90 degrees, because everybody has to turn the phone back for the text; and a second drawing for phones, because there are more than 800 of them.
49. **The button for the full size stands below the picture, next to the caption, on every width.** On the picture it always covered something.
50. **On a phone the slow motion scrolls to the part that the step shows.** The player looks at which groups appear in a step. With reduced motion it shows the end of each step. Before, it showed the last picture at every step, because the drawings turn their own animation off.

## Labs of Backend & APIs

51. **"Fill the jar" has a clock that only the reader moves.** At 100 tokens a second nobody could follow a real clock, and with buttons every row is one of the page's `slowmotion.py`. The lab starts at the carousel with one token every ten minutes, because somebody who has never programmed knows a jar and not a request. The race of the two gateways stands in the same lab with Pia and Oskar, the page's own picture of it.
52. **In "Turn the page" the reader takes down any card, and the next picture is always outlined.** So one sees before the click which card will be read twice. The wall shows five rows of the page's 1,000 cards, enough for the four pictures of the page.
53. **In "Take a message apart" the new program writes and the old one reads.** The page tells it the other way round and says that both directions are the same. This way it fits the task: a program that nobody has changed gets it wrong. The fertilizer as a text ("48 sacks") is made up for the lab, to show a length on the wire.
54. **"Who gets the cookie?" is solved only if the tag is right in Chrome, Firefox and Safari.** In Chrome a missing SameSite looks safe, and that's the trap of the page. The lab shows six requests and one script, because `HttpOnly` is about scripts and not about requests. The addresses are made up from the page's hosts.

## Ten areas

55. **The start page keeps one card per area, up to ten of them.** Three stand in a row at 1,440 px and two at 1,024 px. On a phone the cards leave out their list of finished pages, because ten cards were 5,400 px high with it and are 3,300 px without. Tried with 3, 5 and 10 cards. Rejected: small tiles for later areas, because the areas are equal.
56. **Mermaid is a development dependency with a fixed version.** Before, the sync read it from a hidden folder of the archive, so the site couldn't be synced with a copy of the archive that lacks it. Both files are the same, byte for byte. When the archive changes its version, this one has to follow.
57. **The stand-in for the font has a bold of its own.** With one file for all weights, the browser drew bold text by thickening the regular one, and headings wrapped differently until Open Sans arrived. On the overview of Backend & APIs the shift went from 0.021 to 0. Of 124 measured pages (all finished ones, on a phone and a laptop), 121 are below 0.05 and the highest is 0.082. Rejected: `font-display: optional`, because a first visit on a slow line would never see Open Sans.

## Review of the third area

58. **A lab says "You haven't solved it yet" with an empty box, and "You solved it" with a ticked one.** Before, it said "Not done yet" with the dashed circle that means "Outline" on a page, and that read as if the lab itself weren't finished. The circles say how far a page is. The boxes say what this visitor has done. Rejected: no sign for an unsolved lab, because the list of labs then shows less clearly which ones are left.
59. **The parts of the start page's cards share their rows.** A description of two lines put the numbers of one card 20 px above the others. With a subgrid the heads are as high as the highest one. Rejected: a fixed height for the description, because the next area's text may have four lines.
60. **A part of a lab that's drawn again keeps the keyboard's focus.** The switches of the cookie lab, the two windows of the jar and the sort buttons of the subject table were built anew at every press, so a second press of Space or Enter went nowhere. They are the same elements now. When a button goes away for good (a card that's taken down, a window that's done), the focus goes to what takes its place.
61. **In "Who gets the cookie?" the sum stays at the lower edge of the screen and names what's wrong.** On a phone the switches stand up to 1,000 px above the requests they change, and a turned switch changed nothing in sight. Now "Not right in Chrome: the shop and the script" is visible as long as the lab is. The seven requests stay one list with their reasons. Rejected: a row of seven dots in their place, because the reason under each request is what the lab teaches.
62. **A lab that isn't solved says what's missing.** "Turn the page" does it when the second rule ran over a wall on which nothing moved, and "Lose the answer" after its sum of seven moments. In "Fill the jar" the answers read "200 pass: 200" and "150 refused: 429", because "200 × 200" looked like a product.
63. **The newest area has the word "New" on the start page.** It's the field `fresh` in `src/areas.ts`, and it moves with the next area. It has no date, because the day of publishing isn't known when the entry is written.
64. **Three older pages still move by one line while they load.** On each of them one line of text breaks differently in the stand-in font than in Open Sans: the first paragraph of URL Shortener, and a row of links in Tenant Isolation. Everything below moves by 20 to 28 px. Measured at 1,440 px on a slow line: 0.082, 0.054, and 0.010 for Live Data Migration. Not repaired: a stand-in tuned to these texts would move others. Rejected again: `font-display: optional`.

## Labs of Distributed Systems

65. **"Cut the line" is the lab at the top of Distributed Systems.** Two offices, three free seats and one button need no word of computer science, and after three clicks one seat belongs to two people. The five customers come in the page's order, so the lab ends with the page's 42 tickets, and a test compares every answer with the output of `timeline.py`. The page's third office isn't in the lab. With two offices the reader decides who goes on, and that's the choice the theorem is about.
66. **"Choose a leader" has no clock.** The reader decides which machine loses patience and when the next message arrives. With real timers (150 to 300 ms) nobody could cut a line between two messages. A cut also takes away the messages that are under way across it, so the reader can play the page's afternoon line by line, and a test does. Rejected: arrows that fly between the machines. The message stands as a sentence below them, and its two machines have a frame.
67. **The rules of the election are tested with 3,000 random runs.** Messages arrive in any order or never, and machines go off or are cut off. No run has two leaders in one term, changes a confirmed entry, or elects a leader that lacks one. The same test without the rule for older logs finds changed entries in dozens of 600 runs, so it can see the mistake that it looks for.
68. **The rule for older logs can be switched off in the lab.** "Try to lose a confirmed order" can only fail while the rule holds. With "Anybody who asks" the same steps lose it. That starts a new group and doesn't count for the task.
69. **In "The late writer" two sliders and one switch show the whole story at once**, without a player. The page has a slow motion of the same ten seconds right below. The moments are those of `story.py`. Only one thing is chosen for the lab and marked there: B asks for the lock from the moment when order 119 comes in. The pause goes up to 90 s, the longest fault of a network that the page names, and the lock only up to 60 s. So a longer lock can always be beaten.
70. **"How many have to answer?" shows the worst case.** The new note lies on exactly the W machines that the writer waited for. In a real store the others often have it a moment later, and the lab says that this hides the mistake in a test. N ends at 6, because 20 groups can still be read on a phone.
71. **Labs with three or four parts show them as a list with ticks.** One sentence as a task was enough for two steps, but not for four. The list also says what's still missing.
72. **No lab for Two-Phase Commit yet.** The four above needed the time for their tests. The page has two slow motions of the coordinator's crash.

## Small things after the third area

73. **A wide table says "Swipe sideways to see the rest" in a line above it.** On a drawing the line stands below. But a table on a phone can be higher than the screen, and there the reader would see it too late. A script measures the table, because its width depends on the text. It measures before the page goes to the topic of a link, so the line doesn't push the topic away. Rejected: a shadow at the edge, which many people don't read as a hint.
74. **In "Who gets the cookie?" the sum stands between the switches and the requests** (it was below them, decision 61). It still stays at the lower edge while the switches are in sight, and it never covers a request.
75. **On a phone "Lose the answer" scrolls to its question.** Below the first lightning bolts "What does he do?" stood outside of the screen, and only the color of the bolt changed. It scrolls just as far as needed, and not at all on a laptop.

## Review of the fourth area

76. **"Choose a leader" says what a late message is.** A yes that arrived after the third vote was reported as "gets a no", and an answer to a machine that no longer led was taken without a word. Both get a sentence of their own, so every press on "Next message" shows a result. A test delivers the late vote and compares the sentence.
77. **The three buttons under the messages never switch themselves off.** "To the end" was disabled after its own press, so the keyboard's focus fell back to the top of the page. They now carry `aria-disabled`, look the same as before, do nothing while there's nothing to do, and keep the focus. The browser test checks it, and its contrast check leaves them out like every button that's switched off. Rejected: moving the focus to another button, which a reader doesn't expect.
78. **On a phone the bar with the next message holds one row of buttons.** It was 130 to 190 px high and is 94 to 154 px now, 118 px for most messages. "Start again" moved to the row with "Who gets a vote", because both begin a new group, and the play sign is left out below 740 px. Rejected: cutting the message after two lines. The question of a machine that asks for votes is the sentence the lab is about.
79. **A test plays the case of the paper's Figure 8 with the lab's own buttons.** Ana's line of term 7 lies on three machines, no leader of a later term has counted it, and a leader of term 10 replaces it. The lab calls that order lost and never confirmed, which is right. The rule that a leader counts only lines of its own term stays in the model, because it's the page's rule. But it never decides anything here: each new leader writes an empty line first, and every answer it gets reaches at least that line. Taking the rule out changes no test, also not the 3,000 random runs.
80. **In "Cut the line" a new round keeps the line as it is.** "Start again with these rules" mended it without a word, so the first round with new rules ended with "Now cut the line first". The storm goes on until the reader ends it.
81. **"The late writer" counts any pause that was too long for the first lock.** The second step asked for the same pause as the first. After a pause of 90 s no lock on the slider is long enough, and a shorter pause never counted, so the lab couldn't be solved without a reload. The step now reads "not with a shorter pause", the verdict names the way out, and the browser test walks it. When the pause ends in the same moment as the lock, the lab says so and still calls it luck: the lock's end comes first.
82. **A write with too few answers stays on the machines that got it.** The lab said "Nobody can change the note" and showed 17:00 everywhere. The page says the opposite in Half-Done Writes: the app shows an error, the value stays, and the error means "unknown". The machines that are on now show 18:00, a reader can get it, and the topic is in the lab's list of sources.
83. **The start page never leaves one card alone in its row.** Three stand in a row. If one is left over, the last four stand two by two, and if two are left over, they share the last row: 4 is 2 + 2, 5 is 3 + 2, 7 is 3 + 2 + 2, and 10 is 3 + 3 + 2 + 2. With two in a row, a last odd card takes the whole row. A wide card shows its finished pages in two columns. It's tried with 4, 5, 7 and 10 cards at 1,440, 1,024 and 390 px, with copies made in the browser only. Rejected: two in a row at every width, which makes ten areas five screens long, and a row of four, which is too narrow for the three numbers.
84. **A long name of an area gives way in the top bar.** "Distributed Systems" pushed the button for light and dark 15 px out of a 320 px screen, on every page of the area. The search field shrinks first, the bar is tighter below 390 px, and below 360 px the name ends in three dots. Longer names will come, and they're cut the same way instead of making the page scroll sideways.

## Labs of Networking

85. **"Ask your way to a number" is the lab at the top of Networking.** Everybody has asked for an address, and one telephone number is enough to find anybody. The reader makes each call, and an office can be called only if its number is in the notebook or was just heard. The clock moves only with a call or a new guest, so the evening is that of the page: ten o'clock after three calls, a note until midnight, a move at eleven. The fourth guest comes ten minutes after the note has ended, whenever that is, so nobody gets stuck. The guests after Tobiah are made up.
86. **The last part of that lab changes sides.** The reader is the register and has two controls: when the line gets shorter, and how short. The lab shows the two notes that live longest, the one from just before the change and the one from just before the move. Solved is one minute, because "good for a minute" is the short line of the page's own scene. The price stands next to it: up to 120 calls from one busy hostel. Rejected: a crowd of hostels with random guests. It hides which note is the last one.
87. **"One car is missing" shows all 420 packets as six rows, one for each picture.** So one sees at a glance whether the other five rows go on. The calculation is that of the page's `step2.py`, and tests compare both of its tables and all eight lines of `slowrun.py`. The numbers of the other two designs stay hidden until the reader has looked at them, because the question is better than the answer. A loss among the first 17 packets makes fewer pictures late in the end, or none, and the lab says why.
88. **The third step of that lab has two kinds of answers**: one of the last packets, and six or more in a row. Both count, and the last sentence is another one for each.
89. **"Keep the stone busy" runs the page's own programs.** `Line`, Carmen and Esteban are written again line by line. Tests compare them with the table of the mill, with the morning of the scene (24 under way after a minute, basket lost at 1:12, 51 to 26 at 1:56), and with the output of `step4.py` on the home line.
90. **With whole baskets Esteban leaves about five waiting, and the lab says so.** The page's drawing shows an empty chute with him. That's true for a computer's small packets, 41 ms on a line of 40, but not for its own program with 20 baskets. Rejected: a gentler rule only for the lab, because then the lab and the page would run different programs.
91. **That lab has a slider for the time and no film.** Half an hour is calculated at once, so one can go back to the moment of the loss. Two buttons lead to the first lost basket and to the news of it. A small basket "tipped now" stands for the word of a call: it waits behind everything that's on the way.
92. **"Which label wins?" uses the 32 lamps of real addresses**, not Gunnar's five digits. The scene with digits stands on the page itself, and the lamps show why /26 beats /20: one can count them. The wall is the table of the page's router A, and the first four letters are the addresses of `step1.py`. The other two lie just inside and just outside of the /20. A box shows on request where a label differs, for readers who don't want to compare lamps.
93. **The stranger in that lab is a real one**: Pakistan Telecom and YouTube on February 24, 2008, with the times of the page. The five visitors are made up and marked. YouTube's two answers, the same /24 and two /25, can both be tried, and only the second one solves the lab, as on that day.
94. **No lab "Open the packet" yet.** "Take a message apart" has the same form, and the four above needed the time for their tests.

## Small things after the fifth area

95. **"New" stands in the menus too**, not only on the start page. It moves with the field `fresh`.
96. **Chapters and labs on an overview follow the rule of the start page** (decision 83): no card is alone in its row. There are at most three in a row now.
97. **On a phone all five machines of "Choose a leader" fit above the message bar.** Name and state share a line, and a machine is 102 px high.
98. **A topic in the search names its page and its area.** With five areas, "Slow Start" could be anywhere.
99. **On a phone a table cell with more than 70 characters is at least 12 letters wide.** Before, the columns with numbers left it one word per line. Of 2,314 tables, 696 had a cell of nine lines or more in a column under 130 px, and 339 have one now. The table of the first second in Congestion Control is about half as high. The price: more tables have to be swiped sideways, and the line above them says so. Rejected: turning each row into a card, because then nobody can compare two rows.
100. **An address in the text never breaks in the middle.** The build marks code that looks like an IP or MAC address. The longest one, IPv6 written in full, fits on a phone.
101. **The player also reads the second kind of slow motion.** BGP & Autonomous Systems has a drawing with one group for each step and dots with SVG's own animation. It was shown as a picture that runs by itself, without steps and captions. Its times come from its keyframes.
102. **"Common Misconceptions" also makes questions**, whatever the head of its table says. HTTP/2 had none.
103. **Three older pages still move while they load, and HTTP/2 does too** (0.058 at 1,440 px on a slow line). It's the case of decision 64: one line breaks differently until Open Sans is there. All stay below 0.1, and the reasons against the known repairs still hold.

## Review of the fifth area

104. **The plan for the move says why one minute is the end, and which time is the latest.** At nine o'clock with a line of one minute the lab said "You could change it a little later", and ten minutes later the plan failed. Now it says that nine is the latest time that works, because a note from just before nine is good until just before eleven. Earlier than nine it says that a later change brings fewer calls. One minute counts as solved because it's the shortest line the register has, and the page's scene says that with it a move is known almost at once. The price stands in the same sentence: up to 120 calls from one busy hostel.
105. **The sentence about Esteban's five waiting baskets stands only when Esteban decides.** It stood under the lab from the start, before the reader had met him. It now names what the reader sees (the bell after about 20 seconds, not 10) and says what the two numbers of the home line are: 41 ms on average, 40 ms at best. Decision 90 still holds.
106. **Six baskets by hand count, and the lab says that five is the number.** The task asks for an almost empty chute, so one waiting basket is enough. Before, the lab said "That's the number" for six and then calculated five.
107. **The hole without a label has a sentence of its own.** For a letter that a label fits, the lab said "no label fits, but a longer label fits too", which reads as the opposite.
108. **The story of February 24, 2008 uses the page's names and ends where the page ends.** The times are marked as UTC, the provider is called Pakistan Telecom, and the last sentence says that the day ended at 21:01, when its own provider took the label down. "Everything is back" became "On this wall everything is back", because on that day the two /25 reached only the networks that accept them.
109. **A wide table has a shadow at its right edge until the reader has reached the end.** The line above the table says "Swipe sideways", but in the middle of a long table it's out of sight. The shadow belongs to the frame, lies under the text, and goes away at the last column. Rejected: a line that stays at the top of the screen, because it would cover a row on a phone.
110. **The search loads the names of the pages first.** `search-pages.json` has the pages without their topics, 28 KB compressed. The whole list has 312 KB. On a line of 400 kbit/s the first results came after 6.9 s; now pages come after 1.7 s, the note says "The topics are still loading", and the whole list is there after 7.4 s. The price is 28 KB more for each first search and half a second on such a line. Rejected: one file for each area, because a search goes through all areas. Rejected: leaving out the answers of the topics, because the results show them and search in them.
