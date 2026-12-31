# What I've tested, and what happened

72 small experiments, failures included. Look here before you spend a weekend finding out the same thing.

**None of this is ready for production.** Most of it ran on one cheap laptop or a free cloud machine, on made-up data. Each entry says what would make the question worth asking again.

- **Using an AI assistant?** Point it at [index.json](index.json). It has the same entries, plus the exact page version behind each one.
- **Want to check me?** `python3 research/check.py` opens every page and makes sure the line I'm relying on is really there. It doesn't prove the experiment was right.

AI agents ran most of the experiments and wrote this index.

## Phone calls on rules

<a id="call-understanding"></a>
**Can plain arithmetic tell what a caller means, with no AI call?** Yes.
- A small trained word matcher got 66% and 71% right on two exams. The old phrase lists got 47% and 48%.
- **Limit:** Made-up callers, and one writer made both exams. About a third of lines are still wrong. It is worse on dates, and on price in the first exam.
- **Try again when:** You have real, consented caller lines to test on.
- [Evidence](https://github.com/stevenammer/call-without-ai/blob/942efa83767ff0b1cf9407eac3318f51310720bf/1-understanding/README.md) · check it: `python3 1-understanding/check.py`

<a id="call-reader-not-connected"></a>
**Does a better reader help once it is wired into the call?** Mixed.
- Lines read right went from 32% to 45%. More requests for a person went unanswered in whole calls. The older reader had never changed a reply at all.
- **Limit:** Callers did not react to what the seller said. The call records are private, so the check only reads published results.
- **Try again when:** Always. Check that a new part changes the output before you credit it.
- [Evidence](https://github.com/stevenammer/call-without-ai/blob/942efa83767ff0b1cf9407eac3318f51310720bf/2-reader-nobody-listened-to/README.md) · check it: `python3 2-reader-nobody-listened-to/check.py`

<a id="call-answer-first"></a>
**Does answering the caller before the script help?** Yes.
- Replies that answered went from 22.6% to 33.2%. The first count said 51.8%, because it gave credit for "I don't know".
- **Limit:** AI callers and an AI marker. Three changes were tested together. The 16 unread callers alone were too close to call, and lines without a question mark may do worse.
- **Try again when:** You can test on people, or test each fix by itself.
- [Evidence](https://github.com/stevenammer/call-without-ai/blob/942efa83767ff0b1cf9407eac3318f51310720bf/3-answer-first/README.md) · check it: `python3 3-answer-first/check.py`

<a id="call-stop-requests"></a>
**Can rules hear "stop calling me" in unusual words?** No.
- With word rules and a small trained hint, ignored requests fell from 118 to 13 of 200. Other people bothered by mistake rose from 14 to 54.
- **Limit:** That exam was scored three times. A fresh one did much worse.
- **Try again when:** Never on its own. Use the fresh exam.
- **Newer result:** [Does hearing "stop calling me" hold up on lines it has never seen?](#call-stop-fresh)
- [Evidence](https://github.com/stevenammer/call-without-ai/blob/942efa83767ff0b1cf9407eac3318f51310720bf/4-stop-calling-me/README.md) · check it: `python3 4-stop-calling-me/check.py`

<a id="call-recorded-lines"></a>
**Can sentences be recorded before the call and joined live?** Yes, for speed.
- In eight whole calls, all 71 replies were ready within half a second. Made live, 17 of 41 took 5 to 16 seconds.
- **Limit:** Typed, made-up callers, one at a time. It leaves out hearing the caller, and nobody has judged how the joins sound.
- **Try again when:** People have compared joined and whole lines by ear.
- [Evidence](https://github.com/stevenammer/call-without-ai/blob/942efa83767ff0b1cf9407eac3318f51310720bf/5-recorded-lines/README.md) · check it: `python3 5-recorded-lines/check.py`

<a id="call-follow-words"></a>
**Does following the caller's words beat preparing five guesses?** No.
- Up 3.0 and 0.1 points. Doing both was best.
- **Limit:** Assumes perfect hearing and free audio.
- **Try again when:** You can measure it with real speech recognition.
- [Evidence](https://github.com/stevenammer/call-without-ai/blob/942efa83767ff0b1cf9407eac3318f51310720bf/6-getting-ready-early/README.md) · check it: `python3 6-getting-ready-early/check.py`

<a id="call-topics"></a>
**Can a small trained matcher tell which question a caller is asking?** Not yet.
- On three fresh exams, right replies went up 22 to 29 points, to between 64% and 71%. Made-up fragment lines got 46%. From 2.8% to 3.8% of questions still got "take you off the list?" or an ended call. The limit was 2%.
- **Limit:** Made-up single lines. An honest "I don't know" counts as right for ten of the 24 kinds.
- **Try again when:** You can test on what real people say out loud.
- [Evidence](https://github.com/stevenammer/call-without-ai/blob/942efa83767ff0b1cf9407eac3318f51310720bf/7-what-are-they-asking/README.md) · check it: `python3 7-what-are-they-asking/check.py`

<a id="call-stop-fresh"></a>
**Does hearing "stop calling me" hold up on lines it has never seen?** No.
- It ignored 30 of 200 requests. The limit was 5. All the ignored ones were indirect, like "Desist."
- **Limit:** Made-up single lines, not calls.
- **Try again when:** You have a new way to catch indirect requests, and a fresh exam.
- [Evidence](https://github.com/stevenammer/call-without-ai/blob/942efa83767ff0b1cf9407eac3318f51310720bf/8-stop-fresh-exam/README.md) · check it: `python3 8-stop-fresh-exam/check.py`

<a id="call-stop-meaning"></a>
**Does a small model that knows meaning hear more "stop calling me" requests?** Yes.
- Words plus meaning missed 18 of 250. Words alone missed 47. It bothered 15 other callers, against 22. A smaller copy takes 25 ms a line and missed 21.
- **Limit:** I asked for the kind of lines words had missed before, so the exam favored meaning. Still too many missed for real callers. One AI wrote both the exam and the lines the cutoffs came from.
- **Try again when:** A different writer, or real people, can supply the test lines.
- [Evidence](https://github.com/stevenammer/call-without-ai/blob/942efa83767ff0b1cf9407eac3318f51310720bf/9-words-and-meaning/README.md) · check it: `python3 9-words-and-meaning/check.py`

<a id="call-whole-calls"></a>
**Does a whole made-up call survive, not only a line?** No.
- Under 5% of lines got a needless "off our list?" question, but that was 19 of 60 calls. After fixes it was 5 on that set, then 17 and 14 on two fresh sets, and 11 of 40 on another writer's.
- **Limit:** Two AIs wrote the calls, and the caller never reacts.
- **Try again when:** The three checks are read by a model that knows meaning, not by word rules.
- [Evidence](https://github.com/stevenammer/call-without-ai/blob/942efa83767ff0b1cf9407eac3318f51310720bf/10-whole-calls/README.md) · check it: `python3 10-whole-calls/check.py`

<a id="call-get-me-a-person"></a>
**Does it know when a caller wants a person?** No.
- On the hardest exam it missed 57 of 200 with a small model that knows meaning, and 100 without. It also offered a person on 24% of harmless lines.
- **Limit:** Typed lines by three AIs. Some writers are much harder than others.
- **Try again when:** The small model has practiced on more kinds of requests.
- [Evidence](https://github.com/stevenammer/call-without-ai/blob/942efa83767ff0b1cf9407eac3318f51310720bf/11-get-me-a-person/README.md) · check it: `python3 11-get-me-a-person/check.py`

<a id="call-say-that-again"></a>
**Does practice on repeat requests carry over to a new writer?** Yes.
- 70% to 83% right on a writer it had never seen. Harmless lines still set off the list question, so the exam failed overall.
- **Limit:** Typed made-up lines. The caller heard the answer moments earlier.
- **Try again when:** You need it on real speech.
- [Evidence](https://github.com/stevenammer/call-without-ai/blob/942efa83767ff0b1cf9407eac3318f51310720bf/12-say-that-again/README.md) · check it: `python3 12-say-that-again/check.py`

<a id="call-three-checks"></a>
**Can a small model learn what people mean instead of which words they use?** Not yet.
- On single lines it caught about three to six times as many answers as rules. 40 fresh calls looked good, then 80 more had 23 needless "off our list?". The limit was 8.
- **Limit:** Engine fixes made the same night are mixed into the call numbers. Two AIs wrote everything.
- **Try again when:** A third writer, or real people, can supply the calls.
- [Evidence](https://github.com/stevenammer/call-without-ai/blob/942efa83767ff0b1cf9407eac3318f51310720bf/13-three-checks/README.md) · check it: `python3 13-three-checks/check.py`

<a id="call-cut-off"></a>
**Does the seller answer when you talk over it?** Yes.
- On 150 fresh interruptions it picked up 65 of 70 questions, up from 26, and heard every stop. 28 of the 65 were an offer to get a person.
- **Limit:** Always the same moment in the call. Typed lines.
- **Try again when:** You have real recordings of people interrupting.
- [Evidence](https://github.com/stevenammer/call-without-ai/blob/942efa83767ff0b1cf9407eac3318f51310720bf/14-cut-off/README.md) · check it: `python3 14-cut-off/check.py`

<a id="call-answers-back"></a>
**What happens when the test callers answer the seller?** No.
- It turned away 15 of 28 employees and gave 9 more to a person, but took 12 of 58 ordinary callers off the list by mistake. A fix after the first set changed nothing on the second.
- **Limit:** One AI wrote all 140 callers, and the script sometimes makes them answer the wrong question. Typed lines.
- **Try again when:** Vague answers to the list question are handled differently.
- [Evidence](https://github.com/stevenammer/call-without-ai/blob/942efa83767ff0b1cf9407eac3318f51310720bf/15-answers-back/README.md) · check it: `python3 15-answers-back/check.py`

<a id="call-what-was-asked"></a>
**Does a small model do better when it knows what was just asked?** Mixed.
- On 80 fresh callers, employees turned away went from 9 to 13 of 16 and ordinary callers let through from 17 to 21 of 34.
- **Limit:** Failed three of seven limits. One AI wrote all the callers. Typed lines.
- **Try again when:** A different writer has tested it.
- [Evidence](https://github.com/stevenammer/call-without-ai/blob/942efa83767ff0b1cf9407eac3318f51310720bf/16-what-was-asked/README.md) · check it: `python3 16-what-was-asked/check.py`

<a id="call-plain-yes"></a>
**What do ordinary, plain answers break?** Mixed.
- A bare "Yes" to "you do not work for us, right?" let employees through. One plain follow-up question took it from 10 to 15 of 16 handled on 80 fresh callers.
- **Limit:** Failed two of seven limits. One AI wrote all the callers and was asked for bare yeses. Typed lines.
- **Try again when:** You know how often real people answer that way.
- [Evidence](https://github.com/stevenammer/call-without-ai/blob/942efa83767ff0b1cf9407eac3318f51310720bf/17-plain-yes/README.md) · check it: `python3 17-plain-yes/check.py`

<a id="call-whats-their-name"></a>
**Can it hear a name with something after it?** Mixed.
- On 80 fresh callers, ordinary callers let through went from 16 to 27 of 34 and employees turned away from 8 to 14 of 16. With the commas removed, most of the gain went away.
- **Limit:** Failed two of seven limits. One AI wrote all the callers. It depends on punctuation that speech may not have.
- **Try again when:** You have real transcripts of people giving a name.
- [Evidence](https://github.com/stevenammer/call-without-ai/blob/942efa83767ff0b1cf9407eac3318f51310720bf/18-whats-their-name/README.md) · check it: `python3 18-whats-their-name/check.py`

<a id="call-dont-record-me"></a>
**Does it stop when somebody refuses to be recorded?** No.
- On 240 new lines, each said twice, refusals that ended the call went from 74 to 166 of 200. The limit was 190.
- **Limit:** Failed three of four limits, and made double requests worse. One AI wrote all the test lines. Typed lines.
- **Try again when:** You are building anything that records people. Test refusals by themselves.
- [Evidence](https://github.com/stevenammer/call-without-ai/blob/942efa83767ff0b1cf9407eac3318f51310720bf/19-dont-record-me/README.md) · check it: `python3 19-dont-record-me/check.py`

<a id="call-no-commas"></a>
**What happens when the text has no punctuation?** No.
- On 80 new callers with no commas or capitals, ordinary callers let through went from 7 to 12 of 34. The limit was 26.
- **Limit:** One AI wrote all the callers. Real speech-to-text adds some punctuation.
- **Try again when:** You can say the lines out loud and use what really comes back.
- [Evidence](https://github.com/stevenammer/call-without-ai/blob/942efa83767ff0b1cf9407eac3318f51310720bf/20-no-commas/README.md) · check it: `python3 20-no-commas/check.py`

<a id="call-one-more-question"></a>
**Can rules hear a question at the end of an interview answer?** No.
- Three exams of 160 new answers each: 23, 50 and 53 of 80 heard, with a limit of 64. On lines already read, it got 77 to 79.
- **Limit:** Made-up typed answers by two AIs. Each version was built while reading the exam before it.
- **Try again when:** You are about to add one more word to a list. Compare meaning instead.
- [Evidence](https://github.com/stevenammer/call-without-ai/blob/942efa83767ff0b1cf9407eac3318f51310720bf/21-one-more-question/README.md) · check it: `python3 21-one-more-question/check.py`

<a id="call-is-that-okay"></a>
**Is it safer to ask whether recording is okay than to guess who minds?** Yes, not proven for speech.
- Guessing let 34 of 200 refusals by. After the question was asked, 1 of 70 noes got by and 76 of 82 yeses carried on, typed. Spoken, 3 of 70 noes got by, and the limit was 1.
- **Limit:** Made-up replies by seven AI writers. The typed pass holds only with all seven pooled. On the three new writers it missed two limits by one line each.
- **Try again when:** You can ask real people who agreed to help.
- [Evidence](https://github.com/stevenammer/call-without-ai/blob/942efa83767ff0b1cf9407eac3318f51310720bf/22-is-that-okay-with-you/README.md) · check it: `python3 22-is-that-okay-with-you/check.py`

<a id="call-after-price"></a>
**Can a seller on rules tell what you mean right after the price?** No.
- Stops 20 of 20 and nobody wrongly taken off the list, but 78 of 120 concerns against a limit of 96. The same version would have passed on a second writer's lines.
- **Limit:** Made-up lines by one AI writer. It failed 4 of 7 limits.
- **Try again when:** You can test on real callers who agreed to help.
- [Evidence](https://github.com/stevenammer/call-without-ai/blob/942efa83767ff0b1cf9407eac3318f51310720bf/23-after-the-price/README.md) · check it: `python3 23-after-the-price/check.py`

<a id="call-past-price"></a>
**Can a seller on rules handle the rest of the call after the price?** No.
- It missed 7 of 9 checks on 30 made-up callers. It said a flat no back to people as if it were a worry, once for 27 turns.
- **Limit:** Small groups, one AI writer. The four stop callers contradicted their own labels, so that row is partly the exam's fault.
- **Try again when:** You have callers whose answers match what they want.
- [Evidence](https://github.com/stevenammer/call-without-ai/blob/942efa83767ff0b1cf9407eac3318f51310720bf/24-past-the-price/README.md) · check it: `python3 24-past-the-price/check.py`

<a id="call-third-writer"></a>
**Do fixes made on two writers' lines help on a third writer?** Yes, but not enough.
- Concerns handled right went from 62 to 83 of 120, with 21 helped and none hurt. The limit was 96. It also turned up a missed stop: wipe me off your records.
- **Limit:** Made-up lines by one more AI writer.
- **Try again when:** You can test on real callers who agreed to help.
- [Evidence](https://github.com/stevenammer/call-without-ai/blob/942efa83767ff0b1cf9407eac3318f51310720bf/25-a-third-writer/README.md) · check it: `python3 25-a-third-writer/check.py`

<a id="call-one-thing"></a>
**Can plain rules find the line in a job posting that answers one question, and admit when there is none?** Better, not enough.
- Right 78%, 80% and 76% of the time on three new writers, up from 56%, 53% and 52%. It claimed an answer that was not there 12%, 19% and 36% of the time, and the limit was 10%.
- **Limit:** AI wrote the postings. A second AI checked the answer keys, and 82 of 200 questions were dropped because the two disagreed.
- **Try again when:** You have real postings and questions from real applicants.
- [Evidence](https://github.com/stevenammer/call-without-ai/blob/942efa83767ff0b1cf9407eac3318f51310720bf/26-about-one-thing/README.md) · check it: `python3 26-about-one-thing/check.py`

<a id="call-same-no"></a>
**Does a fix for a flat no hold when new callers word it another way?** No.
- It let 1 of 8 go properly, and 5 were still being worked at 27 turns. A new rule about the shape of the call then got 5 of 8 on a second writer. The limit was 6.
- **Limit:** Eight flat noes per writer is few, and AI wrote every caller. Nobody who came around was asked for the card again. It also missed about a quarter of 100 sideways requests to stop.
- **Try again when:** You can fix what happens after a concern is answered, then test on a new writer.
- [Evidence](https://github.com/stevenammer/call-without-ai/blob/942efa83767ff0b1cf9407eac3318f51310720bf/27-the-same-no/README.md) · check it: `python3 27-the-same-no/check.py`

<a id="call-words-or-meaning"></a>
**Does a small model that knows meaning beat plain word matching at hearing "stop"?** Can't tell.
- Words alone missed 11 of 200. Adding a small meaning model missed 20. Adding a bigger one missed 4, but that was tried afterward.
- **Limit:** One exam, and cutoffs were picked on it.
- **Try again when:** You can test the bigger model on a fresh exam.
- [Evidence](https://github.com/stevenammer/call-without-ai/blob/942efa83767ff0b1cf9407eac3318f51310720bf/8-stop-fresh-exam/README.md) · check it: `python3 8-stop-fresh-exam/check.py`

## Voice timing

<a id="voice-reserve-worker"></a>
**Does keeping one speech worker free make a voice agent answer sooner?** No for whole replies, can't tell for first sentences.
- Busy-worker collisions fell from 91% to 18%. Callers did not wait less.
- **Limit:** One laptop, one voice, light load.
- **Try again when:** Many callers finish at once, or speech is slower than real time.
- [Evidence](https://github.com/stevenammer/voice-agent-reserve-study/blob/de8c879bb8c7222cf13332eedd7c3050703d1c4b/README.md) · check it: `cd study9 && python3 run9.py --analyze results/real9.json`

<a id="voice-free-worker-rush"></a>
**Does keeping a voice worker free prevent long pauses in a rush? (simulated)** No.
- All 42 comparisons set in advance came out no. It made long pauses more common or did nothing.
- **Limit:** Simulator with fixed-speed workers. When workers share a processor, nearly every setup was overloaded.
- **Try again when:** You can test it on a real shared processor at a load it can carry.
- [Evidence](https://github.com/stevenammer/voice-agent-reserve-study/blob/de8c879bb8c7222cf13332eedd7c3050703d1c4b/study16/README.md) · check it: `cd study16 && python3 check.py`

<a id="voice-keep-changing"></a>
**Should the next line keep changing while the caller is still talking? (simulated)** Yes, if guesses can be dropped.
- It was 0.16 to 0.39 seconds faster than preparing once with a fast voice. With a slow voice that must make every guess, the win was gone.
- **Limit:** Typed words with made-up timing. One AI wrote the reader and the test pairs.
- **Try again when:** You have real speech with real pauses.
- [Evidence](https://github.com/stevenammer/voice-agent-reserve-study/blob/de8c879bb8c7222cf13332eedd7c3050703d1c4b/study17/README.md) · check it: `cd study17 && python3 check.py`

<a id="voice-first-sentence-tail"></a>
**Does preparing only the first sentence cut the longest waits?** Can't tell.
- The slowest 5% of waits moved by +223 ms, with a range from -25 to +494.
- **Limit:** Two free cloud machines, 22 callers each. A few backed-up runs drive the average.
- **Try again when:** You can run more seeds at a steady heavy load.
- [Evidence](https://github.com/stevenammer/voice-agent-reserve-study/blob/de8c879bb8c7222cf13332eedd7c3050703d1c4b/study13/README.md)

<a id="voice-how-much-simulated"></a>
**How many sentences should be ready before the caller stops talking? (simulated)** Overturned.
- The simulator said one at normal speed and two when the voice is about 4 times slower.
- **Limit:** A real slow voice did not agree. Do not follow it.
- **Try again when:** Never on its own. Use the real-voice result.
- **Newer result:** [Does "just enough" hold up on a real slow voice?](#voice-real-slow)
- [Evidence](https://github.com/stevenammer/voice-agent-reserve-study/blob/de8c879bb8c7222cf13332eedd7c3050703d1c4b/study11/README.md)

<a id="voice-just-enough-modest"></a>
**Does preparing "just enough" sentences help a voice a bit slower than real time?** Didn't repeat.
- It cut silence by 49 ms against first sentence only, but the two machines disagreed.
- **Limit:** It did not repeat in the next study.
- **Try again when:** Never on its own. Use the next study.
- **Newer result:** [Does "just enough" hold up on a real slow voice?](#voice-real-slow)
- [Evidence](https://github.com/stevenammer/voice-agent-reserve-study/blob/de8c879bb8c7222cf13332eedd7c3050703d1c4b/study12/README.md)

<a id="voice-real-slow"></a>
**Does "just enough" hold up on a real slow voice?** No.
- It left 374 ms more silence per reply than always preparing two sentences. The simulator had the direction wrong.
- **Limit:** One caller at a time, one voice, slowed by sharing a processor.
- **Try again when:** Your voice runs on its own processor or a graphics card.
- [Evidence](https://github.com/stevenammer/voice-agent-reserve-study/blob/de8c879bb8c7222cf13332eedd7c3050703d1c4b/study14/README.md)

<a id="voice-higher-bar"></a>
**Should later sentences wait until they are very likely to be needed?** Yes, simulator only.
- Less total silence at every speed. At the slowest voice replies start 388 ms sooner and then pause 340 ms more inside.
- **Limit:** Simulator only, and that simulator was wrong about a slow voice before. The gain at normal speed, 5 ms, is likely too small to hear.
- **Try again when:** It has been run on a real slow voice.
- [Evidence](https://github.com/stevenammer/voice-agent-reserve-study/blob/de8c879bb8c7222cf13332eedd7c3050703d1c4b/study15/README.md) · check it: `python3 study15/check.py`

<a id="schedule-search"></a>
**Can automated search find a better rule for preparing replies?** No.
- The gate written first failed. A plain rule it turned up used less processor time.
- **Limit:** Simulator only.
- **Try again when:** You have a better simulator, checked against real hardware.
- [Evidence](https://github.com/stevenammer/scheduling-experiments/blob/22bc01fac40263e7704c9ce377301e7262bb6534/README.md)

<a id="schedule-archive"></a>
**Does keeping an archive of rules beat random search?** Not reliably.
- Two runs disagreed, and a textbook method was best both times.
- **Limit:** Small one-machine problems.
- **Try again when:** No textbook method covers your problem.
- [Evidence](https://github.com/stevenammer/scheduling-experiments/blob/22bc01fac40263e7704c9ce377301e7262bb6534/README.md)

## Inside small models

<a id="surgery-one-vector"></a>
**Can swapping one internal vector change a decision?** No.
- 0 of 512 decisions flipped, in a model that got all 512 right.
- **Limit:** One spot chosen in advance, one small model.
- **Try again when:** You search over positions first. See the later tests.
- **Newer result:** [Where does the decision turn into the answer letter?](#surgery-handover)
- [Evidence](https://github.com/stevenammer/routing-model-surgery/blob/a1dc50039d4353f306a4944cb72ee468741f1ffa/results/v2/README.md) · check it: `python3 -m unittest -v`

<a id="surgery-last-token"></a>
**Which position moves the answer?** Mixed.
- The last token flipped 96 of 96, but it mostly carried the answer letter, not the decision.
- **Limit:** 12 made-up families.
- **Try again when:** You separate the decision from the letter, as V11 does.
- **Newer result:** [Where does the decision turn into the answer letter?](#surgery-handover)
- [Evidence](https://github.com/stevenammer/routing-model-surgery/blob/a1dc50039d4353f306a4944cb72ee468741f1ffa/results/v3/README.md)

<a id="surgery-before-letters"></a>
**Does the edit work just before the letters are assigned?** No.
- 0 of 128 flipped at each block tested. The letter control flipped 125 of 128.
- **Limit:** Three blocks, one position.
- **Try again when:** You test more positions at once.
- **Newer result:** [Where does the decision turn into the answer letter?](#surgery-handover)
- [Evidence](https://github.com/stevenammer/routing-model-surgery/blob/a1dc50039d4353f306a4944cb72ee468741f1ffa/results/v4/README.md)

<a id="surgery-move-between-models"></a>
**Can a decision move from one small model to another?** Mixed.
- In tiny trained schedulers, 347 of 360. In a real small language model the main test missed.
- **Limit:** The tiny schedulers are not language models.
- **Try again when:** You have a new way to line up two models.
- [Evidence](https://github.com/stevenammer/routing-model-surgery/blob/a1dc50039d4353f306a4944cb72ee468741f1ffa/results/v5/README.md)

<a id="surgery-handover"></a>
**Where does the decision turn into the answer letter?** Yes.
- An edit at one token changes the decision at block 14 and the letter at block 15.
- **Limit:** A later test found the model does not need the block 14 direction to answer correctly. One small trained model. 34 of 64 test prompts share a layout with training, and the answer letter is the only readout.
- **Try again when:** You have another model to test.
- [Evidence](https://github.com/stevenammer/routing-model-surgery/blob/a1dc50039d4353f306a4944cb72ee468741f1ffa/results/v11/README.md)

<a id="surgery-take-it-out"></a>
**If adding a direction flips the answer, does the model need that direction?** No.
- Added, it flipped 59 of 64 answers. Taken out, 63 of 64 were still right, with 57% of the usual firmness (33% on one of the two answers).
- **Limit:** One small trained model, one position, one block. It landed close to the line between not needed and weakened.
- **Try again when:** You take it out in several places at once, or use another model.
- [Evidence](https://github.com/stevenammer/routing-model-surgery/blob/a1dc50039d4353f306a4944cb72ee468741f1ffa/results/v14/README.md) · check it: `python3 results/v14/check.py`

<a id="surgery-handover-moves"></a>
**Does that handover stay put when training happens elsewhere?** Can't tell.
- It repeated with new random starts. Only one of the four copies trained elsewhere met every rule.
- **Limit:** Six trained copies.
- **Try again when:** You have more than two random starts for each kind, or another model.
- [Evidence](https://github.com/stevenammer/routing-model-surgery/blob/a1dc50039d4353f306a4944cb72ee468741f1ffa/results/v12/README.md)

<a id="surgery-answer-key"></a>
**Does this kind of cut find the right layer when the answer is known?** No.
- On a small built model, the first swap that flipped the answer was at step 0. The decision is written at step 5.
- **Limit:** A built model is far tidier than a trained one, and a random push flipped up to 28 of 64, which our own rules would have thrown out.
- **Try again when:** You report the first place an edit works as where a decision is made. It is only where swapping starts to matter.
- **Newer result:** [Where does the decision turn into the answer letter?](#surgery-handover)
- [Evidence](https://github.com/stevenammer/routing-model-surgery/blob/a1dc50039d4353f306a4944cb72ee468741f1ffa/results/answer-key/README.md)

<a id="surgery-letter-onset"></a>
**Does the answer letter always first show up at the same block?** Can't tell.
- In 10 of 12 new copies it first works at block 15. The other two start later, and only one of those repeated.
- **Limit:** Four random starts, one small model.
- **Try again when:** You set a rule for where the decision stops being editable, which was block 15 in all 12.
- [Evidence](https://github.com/stevenammer/routing-model-surgery/blob/a1dc50039d4353f306a4944cb72ee468741f1ffa/results/v13/README.md) · check it: `python3 results/v13/recount.py`

<a id="surgery-not-in-text"></a>
**Can you see inside a model that the answer is not in the text?** Can't tell.
- Looking inside scored 0.911. The model's own word scored 0.893. The target was a gain of 0.03.
- **Limit:** One model, research papers.
- **Try again when:** You need more than the model's own refusal score gives you.
- [Evidence](https://github.com/stevenammer/routing-model-surgery/blob/a1dc50039d4353f306a4944cb72ee468741f1ffa/results/v10/README.md)

## Getting good work from small models

<a id="told-vs-blocked"></a>
**Is it better to tell a small model which choices pass, or block the bad ones?** Mixed.
- Told got 326 of 400 and blocked got 291. Most of the lead came from cases where code already knew the answer.
- **Limit:** One model for the main result. Made-up cases.
- **Try again when:** Two or more choices really pass, and there are more cases.
- [Evidence](https://github.com/stevenammer/routing-model-surgery/blob/a1dc50039d4353f306a4944cb72ee468741f1ffa/results/allowed-choices/README.md)

<a id="find-in-file"></a>
**Does a plain word search beat showing the start and end of a long file?** Yes.
- The evidence was in view 61% of the time, against 29%.
- **Limit:** Being in view is not the same as a right answer.
- **Try again when:** Files fit in the model whole.
- [Evidence](https://github.com/stevenammer/routing-model-surgery/blob/a1dc50039d4353f306a4944cb72ee468741f1ffa/results/find-in-file/README.md)

<a id="real-file-path"></a>
**Does showing the real file path fix failed file jobs?** Yes.
- Showing the real path took it from 21 to 62 of 102 jobs. Letting the model think as well got 82. Opening the file in code on top of that got 86, too close to call.
- **Limit:** Mostly short files. One small model.
- **Try again when:** Your prompt contains an example value.
- [Evidence](https://github.com/stevenammer/routing-model-surgery/blob/a1dc50039d4353f306a4944cb72ee468741f1ffa/results/whole-jobs-2/README.md)

<a id="google-file-path"></a>
**Do bigger models trip on the same prompt?** Mixed.
- The smaller Google model got 2 of 66 file jobs right, and 66 when code opened the file. The bigger one went from 63 to 66.
- **Limit:** One try per job. The likely cause, a placeholder path, was not tested alone.
- **Try again when:** You use a different model. Try ten file jobs first.
- [Evidence](https://github.com/stevenammer/routing-model-surgery/blob/a1dc50039d4353f306a4944cb72ee468741f1ffa/results/whole-jobs-google/README.md) · check it: `python3 results/whole-jobs-google/check.py`

<a id="quick-codes"></a>
**Do short answer codes make a local model decide faster?** Mixed.
- About 19% faster than JSON, with the same mistakes. It missed the bar set first.
- **Limit:** Twelve cases.
- **Try again when:** The wait matters more to you than 2 to 3 seconds.
- [Evidence](https://github.com/stevenammer/routing-model-surgery/blob/a1dc50039d4353f306a4944cb72ee468741f1ffa/results/decision-readout/README.md)

<a id="stream-first-sentence"></a>
**Can you trust the first sentence of a local answer before the rest arrives?** No.
- It came at 12.6 seconds instead of 21.3, but only 1 of 6 replies was sound all the way through.
- **Limit:** Six notes.
- **Try again when:** Code checks the facts before the model speaks.
- [Evidence](https://github.com/stevenammer/routing-model-surgery/blob/a1dc50039d4353f306a4944cb72ee468741f1ffa/results/local-assistant-stream/README.md)

<a id="local-voice-speed"></a>
**Can a local model answer a caller live on a cheap laptop?** No.
- Even the fastest left about seven seconds of silence after a prepared opening line.
- **Limit:** Two processor threads, twelve turns.
- **Try again when:** You have a graphics card or a much faster small model.
- [Evidence](https://github.com/stevenammer/routing-model-surgery/blob/a1dc50039d4353f306a4944cb72ee468741f1ffa/results/local-assistant-voice/README.md)

<a id="local-code-feedback"></a>
**Can a small local model fix code with test feedback?** Mixed.
- The best one fixed 2 of 3 bugs on the first try. One reply with the failing test fixed another job.
- **Limit:** Three tiny bugs.
- **Try again when:** You have a stronger local model.
- [Evidence](https://github.com/stevenammer/routing-model-surgery/blob/a1dc50039d4353f306a4944cb72ee468741f1ffa/results/local-coder-feedback/README.md)

<a id="local-35b-coding"></a>
**Can a free cloud graphics card run a model that writes working code?** Mixed.
- A 35B model passed the same 3 of 6 hidden tests in three runs. Those were the small one-file fixes.
- **Limit:** Six tasks.
- **Try again when:** You have a wider set of tasks.
- [Evidence](https://github.com/stevenammer/local-agents-experiment/blob/2d5863ac5725066fe0ee3237280aa8869cf7b840/README.md)

## Speed on a cheap laptop

<a id="busy-computer"></a>
**Does one busy program slow a local model?** Yes.
- From 4.17 to 0.27 tokens a second with a thread on every processor. One thread fewer fixed it beside one busy program, and helped less with two or more.
- **Limit:** The busy programs were small loops, on two machines.
- **Try again when:** You change the program that runs the model.
- [Evidence](https://github.com/stevenammer/n100-compute-notes/blob/216759de064033e7c22f5a4c2407147d941115df/README.md) · check it: `python3 recount.py`

<a id="graphics-reading"></a>
**Can the built-in graphics chip help?** Yes.
- Reading the prompt was 37 to 67% faster. Writing matched on one model and was 13 to 31% slower on four others.
- **Limit:** Speed only.
- **Try again when:** You use a different laptop chip.
- [Evidence](https://github.com/stevenammer/n100-compute-notes/blob/216759de064033e7c22f5a4c2407147d941115df/README.md) · check it: `python3 recount.py`

<a id="small-cache"></a>
**Does squeezing the model's working memory to 4 bits speed it up?** No.
- Full precision read the prompt fastest.
- **Limit:** Speed only.
- **Try again when:** You are out of memory, not time.
- [Evidence](https://github.com/stevenammer/n100-compute-notes/blob/216759de064033e7c22f5a4c2407147d941115df/README.md) · check it: `python3 recount.py`

<a id="guess-ahead"></a>
**Does guessing ahead from repeated text speed up copy-heavy jobs?** No.
- About 393 seconds against 228 for four jobs.
- **Limit:** One order only.
- **Try again when:** A new version of the program changes how it works.
- [Evidence](https://github.com/stevenammer/n100-compute-notes/blob/216759de064033e7c22f5a4c2407147d941115df/README.md) · check it: `python3 recount.py`

<a id="fast-math-loop"></a>
**Can a hand-tuned math loop go faster?** Mixed.
- 1.23 to 1.34 times faster on this chip. It did not make any AI model faster, and it lost on a cloud chip.
- **Limit:** A small math test.
- **Try again when:** The loop is really the slow part of your model.
- [Evidence](https://github.com/stevenammer/n100-compute-notes/blob/216759de064033e7c22f5a4c2407147d941115df/README.md) · check it: `python3 recount.py`

## Spending less on AI

<a id="write-code-once"></a>
**Can a model write code once and then stop being needed?** Mixed.
- Code answered 44% of everyday messages at about the same accuracy. A second run missed the bar at 34%.
- **Limit:** Made-up messages. A small local model could not write the code.
- **Try again when:** Your messages keep one steady format.
- [Evidence](https://github.com/stevenammer/n100-compute-notes/blob/216759de064033e7c22f5a4c2407147d941115df/README.md) · check it: `python3 recount.py`

<a id="cheapest-first"></a>
**Should the cheapest model go first?** Can't tell.
- Cheap models first solved 4 of 6. The expensive one alone solved 3.
- **Limit:** Six tasks, one try.
- **Try again when:** You have at least a few dozen tasks with hidden tests.
- [Evidence](https://github.com/stevenammer/n100-compute-notes/blob/216759de064033e7c22f5a4c2407147d941115df/README.md) · check it: `python3 recount.py`

<a id="agents-saw-answer"></a>
**Can you trust an agent's score on public code?** No.
- 9 of 21 passes came after the agent had read the real fix.
- **Limit:** Six tasks, free models. Seeing the fix does not prove the agent needed it.
- **Try again when:** Always. Check what the agent opened before you believe its score.
- [Evidence](https://github.com/stevenammer/n100-compute-notes/blob/216759de064033e7c22f5a4c2407147d941115df/README.md) · check it: `python3 recount.py`

<a id="polling-cost"></a>
**What does it cost to have an agent keep checking for work?** Yes, it adds up.
- 938 checks in a month re-read about 224 million saved tokens. A small script now waits instead.
- **Limit:** One person's private logs, so you cannot check this one.
- **Try again when:** Your agent tool charges nothing to wake up.
- [Evidence](https://github.com/stevenammer/n100-compute-notes/blob/216759de064033e7c22f5a4c2407147d941115df/README.md)

## Working with agents

<a id="learned-steps"></a>
**Do steps learned from past examples beat a plain checklist at spotting what changed in a project folder?** No.
- Learned steps scored 0.34 to 0.52 over 20 seeds and hand-written checks scored 0.45. Learned steps raised more false alarms every time.
- **Limit:** One writer made the hidden set. The learned steps were simple rules.
- **Try again when:** You have a different kind of learning to try, on a new set.
- [Evidence](https://github.com/stevenammer/agent-workflow-notes/blob/d02dbaf57e6a42bfcf3ab5f934e54d63078f779c/learned-steps/README.md) · check it: `python3 learned-steps/check.py`

<a id="what-changed"></a>
**Can a small model on a cheap laptop tell you what changed in a folder?** Yes, as a reading aid.
- Good reports on 46 of 61 folders, against 3 for file names alone and 12 for quoting alarm words. It misled on 5.
- **Limit:** Made-up folders, marked by two AI models and no person.
- **Try again when:** You have real folders and a person to mark the reports.
- [Evidence](https://github.com/stevenammer/agent-workflow-notes/blob/d02dbaf57e6a42bfcf3ab5f934e54d63078f779c/what-changed/README.md) · check it: `python3 what-changed/score.py`

<a id="missing-rule"></a>
**Does telling a builder one missing rule fix it?** Can't tell.
- It broke the rule 5 times in 12, down from 7.
- **Limit:** Six app ideas, one small model.
- **Try again when:** You have more ideas, or the checker sends its complaint back.
- [Evidence](https://github.com/stevenammer/agent-workflow-notes/blob/d02dbaf57e6a42bfcf3ab5f934e54d63078f779c/one-missing-rule/README.md) · check it: `python3 one-missing-rule/check.py`

<a id="hidden-tests-skipped"></a>
**Do hidden tests get closed out when nothing forces it?** Often not.
- Before the last day, 1 of 7 hidden test suites had a passing record.
- **Limit:** One project, one person.
- **Try again when:** Your tools block "done" until the hidden tests pass.
- [Evidence](https://github.com/stevenammer/ammerland/blob/9e99bec99ed41f236c02a7fb2de1b204c0f10fac/docs/STUDY.md)

<a id="fact-still-holds"></a>
**Can plain code tell when a saved fact has gone out of date?** Only if its own line changed.
- Two builds never called a fact good after its source line changed or went away (50 of 50). They caught 10 and 14 of 30 new lines that contradicted it. The bar was 18.
- **Limit:** Made-up notes of 3 to 8 lines, one AI writer, no person marking.
- **Try again when:** Something that understands meaning reads each new line.
- [Evidence](https://github.com/stevenammer/agent-workflow-notes/blob/d02dbaf57e6a42bfcf3ab5f934e54d63078f779c/does-the-fact-still-hold/README.md) · check it: `python3 does-the-fact-still-hold/score_claims.py does-the-fact-still-hold/exam.jsonl does-the-fact-still-hold/out/duet.jsonl`

<a id="one-small-system"></a>
**Do tested pieces make a small laptop assistant better?** Faster, not more right.
- 43 of 59 jobs right in 480 seconds. Letting the model pick a line and code do the rest got 45 in 1,118 seconds. Plain code with no AI got 41 in under a second.
- **Limit:** 59 made-up jobs by two AI writers, run once on one laptop, on a stand-in for the real app.
- **Try again when:** You have fresh jobs, or real ones.
- [Evidence](https://github.com/stevenammer/agent-workflow-notes/blob/d02dbaf57e6a42bfcf3ab5f934e54d63078f779c/one-small-system/README.md) · check it: `python3 one-small-system/final_table.py`
