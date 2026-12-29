# What I've tested, and what happened

41 small experiments, failures included. Look here before you spend a weekend finding out the same thing.

**None of this is ready for production.** Most of it ran on one cheap laptop or a free cloud machine, on made-up data. Each entry says what would make the question worth asking again.

- **Using an AI assistant?** Point it at [index.json](index.json). It has the same entries, plus the exact page version behind each one.
- **Want to check me?** `python3 research/check.py` opens every page and makes sure the line I'm relying on is really there. It doesn't prove the experiment was right.

AI agents ran most of the experiments and wrote this index.

## Phone calls on rules

<a id="call-understanding"></a>
**Can plain arithmetic tell what a caller means, with no AI call?** Yes.
- A small trained word matcher got 66% and 71% right on two exams. The old phrase lists got 47% and 48%.
- **Limit:** Made-up callers. About a third of lines are still wrong, and it is worse on dates.
- **Try again when:** You have real, consented caller lines to test on.
- [Evidence](https://github.com/stevenammer/call-without-ai/blob/3004ed17e7d1a0da452667452a351854b70808e3/1-understanding/README.md) · check it: `python3 1-understanding/check.py`

<a id="call-reader-not-connected"></a>
**Does a better reader help once it is wired into the call?** Mixed.
- Lines read right went from 32% to 45%. More requests for a person went unanswered in whole calls. The older reader had never changed a reply at all.
- **Limit:** Callers did not react to what the seller said.
- **Try again when:** Always. Check that a new part changes the output before you credit it.
- [Evidence](https://github.com/stevenammer/call-without-ai/blob/3004ed17e7d1a0da452667452a351854b70808e3/2-reader-nobody-listened-to/README.md) · check it: `python3 2-reader-nobody-listened-to/check.py`

<a id="call-answer-first"></a>
**Does answering the caller before the script help?** Yes.
- Replies that answered went from 22.6% to 33.2%. The first count said 51.8%, because it gave credit for "I don't know".
- **Limit:** AI callers and an AI marker. Several fixes changed together. The 16 unread callers alone were too close to call.
- **Try again when:** You can test on people, or test each fix by itself.
- [Evidence](https://github.com/stevenammer/call-without-ai/blob/3004ed17e7d1a0da452667452a351854b70808e3/3-answer-first/README.md) · check it: `python3 3-answer-first/check.py`

<a id="call-stop-requests"></a>
**Can rules hear "stop calling me" in unusual words?** No.
- Missed requests fell from 118 to 13 of 200, but 54 of 200 other people were bothered by mistake.
- **Limit:** Not good enough for real calls. That exam was scored three times, so it is used up.
- **Try again when:** A fresh sealed exam is scored.
- [Evidence](https://github.com/stevenammer/call-without-ai/blob/3004ed17e7d1a0da452667452a351854b70808e3/4-stop-calling-me/README.md) · check it: `python3 4-stop-calling-me/check.py`

<a id="call-recorded-lines"></a>
**Can every line be recorded before the call and joined live?** Yes.
- Joining took 0 to 1 ms. Making a reply live took about 3 seconds in the middle case.
- **Limit:** This is the joining step only, not the whole wait. Nobody has judged how it sounds.
- **Try again when:** People have compared joined and whole lines by ear.
- [Evidence](https://github.com/stevenammer/call-without-ai/blob/3004ed17e7d1a0da452667452a351854b70808e3/5-recorded-lines/README.md) · check it: `python3 5-recorded-lines/check.py`

<a id="call-follow-words"></a>
**Does following the caller's words beat preparing five guesses?** No.
- Up 3.0 and 0.1 points. Doing both was best.
- **Limit:** Assumes perfect hearing and free audio.
- **Try again when:** You can measure it with real speech recognition.
- [Evidence](https://github.com/stevenammer/call-without-ai/blob/3004ed17e7d1a0da452667452a351854b70808e3/6-getting-ready-early/README.md) · check it: `python3 6-getting-ready-early/check.py`

## Voice timing

<a id="voice-reserve-worker"></a>
**Does keeping one speech worker free make a voice agent answer sooner?** No.
- Busy-worker collisions fell from 91% to 18%. Callers did not wait less.
- **Limit:** One laptop, one voice, light load.
- **Try again when:** Many callers finish at once, or speech is slower than real time.
- [Evidence](https://github.com/stevenammer/voice-agent-reserve-study/blob/867d63707804f8d2fc83e13847ac07bf3ae96561/README.md) · check it: `cd study9 && python3 run9.py --analyze results/real9.json`

<a id="voice-first-sentence-tail"></a>
**Does preparing only the first sentence cut the longest waits?** Can't tell.
- The slowest 5% of waits moved by +223 ms, with a range from -25 to +494.
- **Limit:** Two free cloud machines, 22 callers each. A few backed-up runs drive the average.
- **Try again when:** You can run more seeds at a steady heavy load.
- [Evidence](https://github.com/stevenammer/voice-agent-reserve-study/blob/867d63707804f8d2fc83e13847ac07bf3ae96561/study13/README.md)

<a id="voice-how-much-simulated"></a>
**How many sentences should be ready before the caller stops talking? (simulated)** Overturned.
- The simulator said one at normal speed and two when the voice is about 4 times slower.
- **Limit:** A real slow voice did not agree. Do not follow it.
- **Try again when:** Never on its own. Use the real-voice result.
- **Newer result:** [Does "just enough" hold up on a real slow voice?](#voice-real-slow)
- [Evidence](https://github.com/stevenammer/voice-agent-reserve-study/blob/867d63707804f8d2fc83e13847ac07bf3ae96561/study11/README.md)

<a id="voice-just-enough-modest"></a>
**Does preparing "just enough" sentences help a voice a bit slower than real time?** Overturned.
- It cut silence by 49 ms against first sentence only, but the two machines disagreed.
- **Limit:** It did not repeat in the next study.
- **Try again when:** Never on its own. Use the next study.
- **Newer result:** [Does "just enough" hold up on a real slow voice?](#voice-real-slow)
- [Evidence](https://github.com/stevenammer/voice-agent-reserve-study/blob/867d63707804f8d2fc83e13847ac07bf3ae96561/study12/README.md)

<a id="voice-real-slow"></a>
**Does "just enough" hold up on a real slow voice?** No.
- It left 374 ms more silence per reply than always preparing two sentences. The simulator had the direction wrong.
- **Limit:** One caller at a time, one voice, slowed by sharing a processor.
- **Try again when:** Your voice runs on its own processor or a graphics card.
- [Evidence](https://github.com/stevenammer/voice-agent-reserve-study/blob/867d63707804f8d2fc83e13847ac07bf3ae96561/study14/README.md)

<a id="voice-higher-bar"></a>
**Should later sentences wait until they are very likely to be needed?** Yes, simulator only.
- Less total silence at every speed. At the slowest voice replies start 383 ms sooner and then pause 339 ms more inside.
- **Limit:** Simulator only, and that simulator was wrong about a slow voice before.
- **Try again when:** It has been run on a real slow voice.
- [Evidence](https://github.com/stevenammer/voice-agent-reserve-study/blob/867d63707804f8d2fc83e13847ac07bf3ae96561/study15/README.md) · check it: `python3 study15/check.py`

<a id="schedule-search"></a>
**Can automated search find a better rule for preparing replies?** No.
- The gate written first failed. A plain rule it turned up used less processor time.
- **Limit:** Simulator only.
- **Try again when:** You have a better simulator, checked against real hardware.
- [Evidence](https://github.com/stevenammer/scheduling-experiments/blob/22bc01fac40263e7704c9ce377301e7262bb6534/README.md)

<a id="schedule-archive"></a>
**Does keeping an archive of rules beat random search?** No.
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
- [Evidence](https://github.com/stevenammer/routing-model-surgery/blob/a40b6d918be16ff6706af4a67098c2ec5bb31b36/results/v2/README.md) · check it: `python3 -m unittest -v`

<a id="surgery-last-token"></a>
**Which position moves the answer?** Mixed.
- The last token flipped 96 of 96, but it mostly carried the answer letter, not the decision.
- **Limit:** 12 made-up families.
- **Try again when:** You separate the decision from the letter, as V11 does.
- **Newer result:** [Where does the decision turn into the answer letter?](#surgery-handover)
- [Evidence](https://github.com/stevenammer/routing-model-surgery/blob/a40b6d918be16ff6706af4a67098c2ec5bb31b36/results/v3/README.md)

<a id="surgery-before-letters"></a>
**Does the edit work just before the letters are assigned?** No.
- 0 of 128 flipped at each block tested. The letter control flipped 125 of 128.
- **Limit:** Three blocks, one position.
- **Try again when:** You test more positions at once.
- **Newer result:** [Where does the decision turn into the answer letter?](#surgery-handover)
- [Evidence](https://github.com/stevenammer/routing-model-surgery/blob/a40b6d918be16ff6706af4a67098c2ec5bb31b36/results/v4/README.md)

<a id="surgery-move-between-models"></a>
**Can a decision move from one small model to another?** Mixed.
- In tiny trained schedulers, 347 of 360. In a real small language model the main test missed.
- **Limit:** The tiny schedulers are not language models.
- **Try again when:** You have a new way to line up two models.
- [Evidence](https://github.com/stevenammer/routing-model-surgery/blob/a40b6d918be16ff6706af4a67098c2ec5bb31b36/results/v5/README.md)

<a id="surgery-handover"></a>
**Where does the decision turn into the answer letter?** Yes.
- One token holds the decision at block 14 and the letter at block 15.
- **Limit:** One small trained model.
- **Try again when:** You have another model to test.
- [Evidence](https://github.com/stevenammer/routing-model-surgery/blob/a40b6d918be16ff6706af4a67098c2ec5bb31b36/results/v11/README.md)

<a id="surgery-handover-moves"></a>
**Does that handover stay put when training happens elsewhere?** Can't tell.
- It repeated with new random starts. Only one of the four copies trained elsewhere met every rule.
- **Limit:** Six trained copies.
- **Try again when:** The follow-up test, V13, has a published result.
- [Evidence](https://github.com/stevenammer/routing-model-surgery/blob/a40b6d918be16ff6706af4a67098c2ec5bb31b36/results/v12/README.md)

<a id="surgery-not-in-text"></a>
**Can you see inside a model that the answer is not in the text?** Can't tell.
- Looking inside scored 0.911. The model's own word scored 0.893. The target was a gain of 0.03.
- **Limit:** One model, research papers.
- **Try again when:** You need more than the model's own refusal score gives you.
- [Evidence](https://github.com/stevenammer/routing-model-surgery/blob/a40b6d918be16ff6706af4a67098c2ec5bb31b36/results/v10/README.md)

## Getting good work from small models

<a id="told-vs-blocked"></a>
**Is it better to tell a small model which choices pass, or block the bad ones?** Mixed.
- Told got 326 of 400 and blocked got 291. Most of the lead came from cases where code already knew the answer.
- **Limit:** One model for the main result. Made-up cases.
- **Try again when:** Two or more choices really pass, and there are more cases.
- [Evidence](https://github.com/stevenammer/routing-model-surgery/blob/a40b6d918be16ff6706af4a67098c2ec5bb31b36/results/allowed-choices/README.md)

<a id="find-in-file"></a>
**Does a plain word search beat showing the start and end of a long file?** Yes.
- The evidence was in view 61% of the time, against 29%.
- **Limit:** Being in view is not the same as a right answer.
- **Try again when:** Files fit in the model whole.
- [Evidence](https://github.com/stevenammer/routing-model-surgery/blob/a40b6d918be16ff6706af4a67098c2ec5bb31b36/results/find-in-file/README.md)

<a id="real-file-path"></a>
**Does showing the real file path fix failed file jobs?** Yes.
- With thinking on, it went from 21 to 82 of 102 jobs. Opening the file in code as well got 86, too close to call.
- **Limit:** Mostly short files. One small model.
- **Try again when:** Your prompts have no example values in them.
- [Evidence](https://github.com/stevenammer/routing-model-surgery/blob/a40b6d918be16ff6706af4a67098c2ec5bb31b36/README.md)

<a id="google-file-path"></a>
**Do bigger models trip on the same prompt?** Mixed.
- The smaller Google model got 2 of 66 file jobs right, and 66 when code opened the file. The bigger one went from 63 to 66.
- **Limit:** One try per job. The likely cause, a placeholder path, was not tested alone.
- **Try again when:** You use a different model. Try ten file jobs first.
- [Evidence](https://github.com/stevenammer/routing-model-surgery/blob/a40b6d918be16ff6706af4a67098c2ec5bb31b36/results/whole-jobs-google/README.md) · check it: `python3 results/whole-jobs-google/check.py`

<a id="quick-codes"></a>
**Do short answer codes make a local model decide faster?** Mixed.
- About 19% faster than JSON, with the same mistakes. It missed the bar set first.
- **Limit:** Twelve cases.
- **Try again when:** The wait matters more to you than 2 to 3 seconds.
- [Evidence](https://github.com/stevenammer/routing-model-surgery/blob/a40b6d918be16ff6706af4a67098c2ec5bb31b36/results/decision-readout/README.md)

<a id="stream-first-sentence"></a>
**Can you trust the first sentence of a local answer before the rest arrives?** No.
- It came at 12.6 seconds instead of 21.3, but only 1 of 6 replies was sound all the way through.
- **Limit:** Six notes.
- **Try again when:** Code checks the facts before the model speaks.
- [Evidence](https://github.com/stevenammer/routing-model-surgery/blob/a40b6d918be16ff6706af4a67098c2ec5bb31b36/results/local-assistant-stream/README.md)

<a id="local-voice-speed"></a>
**Can a local model answer a caller live on a cheap laptop?** No.
- Even the fastest left about seven seconds of silence after a prepared opening line.
- **Limit:** Two processor threads, twelve turns.
- **Try again when:** You have a graphics card or a much faster small model.
- [Evidence](https://github.com/stevenammer/routing-model-surgery/blob/a40b6d918be16ff6706af4a67098c2ec5bb31b36/results/local-assistant-voice/README.md)

<a id="local-code-feedback"></a>
**Can a small local model fix code with test feedback?** Mixed.
- The best one fixed 2 of 3 bugs on the first try. One reply with the failing test fixed another job.
- **Limit:** Three tiny bugs.
- **Try again when:** You have a stronger local model.
- [Evidence](https://github.com/stevenammer/routing-model-surgery/blob/a40b6d918be16ff6706af4a67098c2ec5bb31b36/results/local-coder-feedback/README.md)

<a id="local-35b-coding"></a>
**Can a free cloud graphics card run a model that writes working code?** Mixed.
- A 35B model passed the same 3 of 6 hidden tests in three runs. Those were the small one-file fixes.
- **Limit:** Six tasks.
- **Try again when:** You have a wider set of tasks.
- [Evidence](https://github.com/stevenammer/local-agents-experiment/blob/2d5863ac5725066fe0ee3237280aa8869cf7b840/README.md)

## Speed on a cheap laptop

<a id="busy-computer"></a>
**Does one busy program slow a local model?** Yes.
- From 4.17 to 0.27 tokens a second with a thread on every processor. One thread fewer fixed it.
- **Limit:** A few programs and two machines.
- **Try again when:** You change the program that runs the model.
- [Evidence](https://github.com/stevenammer/n100-compute-notes/blob/216759de064033e7c22f5a4c2407147d941115df/README.md) · check it: `python3 recount.py`

<a id="graphics-reading"></a>
**Can the built-in graphics chip help?** Yes.
- Reading the prompt was 37 to 67% faster, and writing was no slower.
- **Limit:** One model, speed only.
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
- **Limit:** Six tasks, free models.
- **Try again when:** Always. Check what the agent opened before you believe its score.
- [Evidence](https://github.com/stevenammer/n100-compute-notes/blob/216759de064033e7c22f5a4c2407147d941115df/README.md) · check it: `python3 recount.py`

<a id="polling-cost"></a>
**What does it cost to have an agent keep checking for work?** Yes, it adds up.
- 938 checks in a month re-read about 224 million saved tokens. A small script now waits instead.
- **Limit:** One person's private logs, so you cannot check this one.
- **Try again when:** Your agent tool charges nothing to wake up.
- [Evidence](https://github.com/stevenammer/n100-compute-notes/blob/216759de064033e7c22f5a4c2407147d941115df/README.md)

## Working with agents

<a id="missing-rule"></a>
**Does telling a builder one missing rule fix it?** Can't tell.
- It broke the rule 5 times in 12, down from 7.
- **Limit:** Six app ideas, one small model.
- **Try again when:** You have more ideas, or the checker sends its complaint back.
- [Evidence](https://github.com/stevenammer/agent-workflow-notes/blob/218d41ff7e4d11602dfa14b769f2cf4369ae18bb/one-missing-rule/README.md) · check it: `python3 one-missing-rule/check.py`

<a id="hidden-tests-skipped"></a>
**Do hidden tests get run when nothing forces it?** No.
- Before the last day, 1 of 7 hidden test suites had a passing record.
- **Limit:** One project, one person.
- **Try again when:** Your tools block "done" until the hidden tests pass.
- [Evidence](https://github.com/stevenammer/ammerland/blob/9e99bec99ed41f236c02a7fb2de1b204c0f10fac/docs/STUDY.md)
