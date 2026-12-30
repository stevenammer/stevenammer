# Steven Ammer

I spent 15 years selling on the phones as an agent, a supervisor and a trainer. At Bluegreen I wrote the weekly tips, the supervisor handbook and a five-day training program from scratch. I still work the phones today.

Now I build things with AI. Agents write most of the code. I write the spec, I try to break what comes back, and I decide what ships. Turns out that's the same job I did on a sales floor: say what good looks like, watch what actually happens, and coach the gap.

I'm learning in public, so some of this is rough on purpose. If you've only got five minutes, read the [field guide to this profile](FIELD_GUIDE.md). It's the whole story in plain English.

## Start here

- **Hiring for training or enablement?** Start with [Reluctant Salesman](https://github.com/stevenammer/reluctant-salesman), the training I wrote by hand in 2017 and 2018. Then read [If I Could, Would You?](https://github.com/stevenammer/if-i-could-would-you), the newsletter where I teach AI the same way.
- **Want to see a tool?** Try the [Interview Coach](https://ammer-interview-coach-app.netlify.app/) or the [E.F.F.O.R.T. walkthrough](https://stevenammer.github.io/effort-demo/). Both run free in your browser.
- **Want proof I'll tell you when I'm wrong?** Read the research. Every experiment has its pass and fail rules written down before the run, and I publish the losses.

## Teaching

**[Reluctant Salesman](https://github.com/stevenammer/reluctant-salesman)**
I kept hearing the same calls go sideways, so I started writing tips people could try on the next one. That turned into 31 weekly tips, 32 team newsletters, a supervisor handbook and a five-day Week 4 program. All of it written before I ever touched AI.

**[If I Could, Would You?](https://github.com/stevenammer/if-i-could-would-you)**
My weekly AI newsletter and the workshop behind it. Seven issues so far, most with an interactive explainer you can actually click around in. Read the issues [on GitHub](https://github.com/stevenammer/if-i-could-would-you/tree/main/issues) or [on LinkedIn](https://www.linkedin.com/newsletters/if-i-could-would-you%3F-7521263683642056705/).

- [Make somebody a present](https://if-i-could-issue-7.netlify.app/) with Issue 7, or [revisit the first six issues](https://if-i-could-issue-7.netlify.app/learn/).
- [Play the security adventure](https://stevenammer.github.io/if-i-could-would-you/) from Issue 6.
- [Download the Bright Beginnings Three Little Pigs book and read-aloud](https://github.com/stevenammer/if-i-could-would-you/releases/tag/bright-beginnings-three-little-pigs) I made for my wife's preschool project.

## Tools

**[Interview Coach](https://github.com/stevenammer/interview-coach)**
Practice interviews with AI feedback that only uses facts you've confirmed about yourself. The sample workspace is my own practice, drafts and gaps included. Free to use, MIT licensed.

**[E.F.F.O.R.T.](https://github.com/stevenammer/effort-demo)**
A thought-capture app for brains like mine. It never loses your original and never turns a thought into a chore unless you say so. [Try the walkthrough](https://stevenammer.github.io/effort-demo/) or read the [case study](https://github.com/stevenammer/effort-demo/blob/main/docs/CASE_STUDY.md) on how I break my own specs.

**[See it. Spec it. Send it.](https://github.com/stevenammer/see-spec-send)**
A free, open-source way for the people at a company to fix the problems everybody already knows about. AI does the building. The people who do the work decide if it helped, and the people who wrote or approved the idea don't get a vote. [Watch the demo refuse to let anyone cheat](https://stevenammer.github.io/see-spec-send/).

## Research, published win or lose

**[Everything I've tested, in one list](research/README.md).** 65 small experiments: what I asked, what happened, how far to trust it, and what would make it worth trying again. If you use an AI assistant, point it at [the version made for it](research/index.json).

- **[Local agents experiment](https://github.com/stevenammer/local-agents-experiment):** can free and local models write the code so the expensive model only has to think? Early screening numbers, and so far the most useful finding is that my own ruler was broken.
- **[Routing model surgery](https://github.com/stevenammer/routing-model-surgery):** can you edit one spot inside a small AI model to change whether it sends a request to the cloud? I trained it until it got 512 of 512 right, and the edit still flipped 0 of 512.
- **[Voice agent reserve study](https://github.com/stevenammer/voice-agent-reserve-study):** does keeping one speech worker free make a voice AI answer faster on a cheap laptop? It cut worker collisions from 91% to 18%, and callers didn't wait one bit less.
- **[A call without AI](https://github.com/stevenammer/call-without-ai):** how much of a phone sales call can run on plain rules, with no AI thinking while the caller waits? It got better at answering people, by about a third of what I first counted. It isn't ready for a real caller yet.

## Archive

**[Before the Vibes](https://github.com/stevenammer/before-the-vibes)**
My C assignments from 2013 and 2014, bugs and all, with an honest review of what they do and don't show. The finished word search is still missing.

The matching [project and training-document covers](assets/featured/README.md) have editable sources and ready-to-use images.

## How I work

- I don't write most of the code. Agents do. My job is to say what done looks like, test it hard, and decide what's safe to ship.
- I write the pass line before I run the test. Then I publish whatever happens.
- I'd rather show you the rough version and tell you what's wrong with it than polish it until nobody can check it.

## Not here

My employer's work, anyone else's data, and anything I haven't checked.
