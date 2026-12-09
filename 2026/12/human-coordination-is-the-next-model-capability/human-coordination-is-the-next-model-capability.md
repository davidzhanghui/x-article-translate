# Human coordination is the next model capability

- **Author:** Anish Acharya (@illscience)
- **Published:** 2026-12-07T15:50:27.000Z
- **Source:** https://x.com/illscience/status/2129966778709418122

![Cover](./images/cover.jpg)

---
**The bear case for 2027**

If I were to steelman the bear case for AI growth in 2027, it would be that so much of the revenue today is in coding and coding-adjacent domains, and we have very little evidence for how soon models will diffuse into other job functions. The recent Situational Awareness LP letter notes that coding uses account for ~$90B in annualized revenue, eclipsing other applied domains.

[I’ve shared my theory](https://x.com/illscience/status/2112208169976164544) for why this is. Coding is one of the few jobs where team productivity roughly approximates the sum of individual productivity, so gains at the individual engineer level translate fairly directly into gains for the organization. In sales, individual rep productivity is a function of a much larger system (territory design, lead allocation, comp plans, etc.). A 10x improvement in individual productivity might just mean more time for the gym while team productivity stays the same. For many job functions outside of coding, **the entire department is the atomic unit of diffusion.**

**Models should drive their own diffusion**

[@leopoldasch](https://x.com/leopoldasch) takes the other side of this in his SALP letter. His argument is that much of what we call diffusion friction is a model capability gap. The models just aren’t useful enough yet in departments outside of engineering. And as they improve, they’ll increasingly be able to do the human work associated with adoption, including interviewing employees, documenting workflows and integrating with the systems a company already uses. The strong form of this idea is that **models should drive their own diffusion.**

Diffusion to domains outside of coding may be the most important topic of 2027 as it will dictate how rapidly companies, the economy and society can capture the benefits of this miraculous new technology. Even the low end of [Dario’s 10–20% GDP growth scenario](https://x.com/DarioAmodei/status/2015833046327402527) implies rapid adoption across much of the economy.

My view is that we overestimate the number of problems that are [intelligence bound vs human coordination bound](https://x.com/illscience/status/2056079341331546561). In [*Machines of Loving Grace*](https://x.com/DarioAmodei/status/1844830404064288934), Dario includes “constraints from humans” among the factors “that are complementary to intelligence and that become limiting factors when intelligence is very high.” A model can have the intelligence to do productive work in finance, but realizing that value is gated by a complex human coordination problem. **But what if human coordination were itself a model capability we could hill climb?**

**Human coordination is the next capability horizon**

What I’m arguing for here is **agents driving internal change management** after the CEO has decided they want the change. Convincing the CEO to use AI in the first place feels like a more complex problem and one we mercifully don’t have to solve in most cases. What’s left is a lighter and more maddening form of internal sales and marketing, familiar to anyone who’s tried to get their colleagues to do something they’ve all agreed is a good idea.

As models cross the intelligence threshold for most human work, the attributes that determine how well they do a particular job will look more like the ones we consider when we hire people. The [OCEAN framework](https://en.wikipedia.org/wiki/Big_Five_personality_traits) is a useful way to think about this. [Design rewards openness, accounting rewards conscientiousness and probably a little neuroticism](https://x.com/illscience/status/2110082977351021039), and anyone who’s worked with a great product person knows the value of being open to new ideas and still managing to ship on Friday. In change management, too much agreeableness can look a lot like ruinous empathy and an agent that accommodates every objection to a reorg is likely to leave the org looking pretty familiar.

Persuasiveness seems like one of the most important attributes for an agent driving change management, yet we probably do very little to train for it explicitly. I’d bet we go further and [deliberately attenuate it in post-training](https://x.com/illscience/status/1919842777342607668), on safety grounds I’m skeptical of. I’d be curious to see an ablation study before concluding that persuasiveness is a capability gap. Either way, it’s a good example of a quality we may be selecting against in horizontal models that’s necessary for successful change management.

The other piece is test-time compute and the ability to pursue a goal over months or years with a lot of false-positive and false-negative rewards along the way. If you’ve ever tried to ship something at Big Tech (or worse, BigCo), you understand how stakeholder alignment in a vetocracy can converge on the complexity of Navier–Stokes. You can get six months of wonderfully encouraging feedback on something that’s never going to ship. An agent operating on those horizons needs some awareness of its own container. As it learns how the company operates, it should be able to modify its harness, decide what belongs in memory, revisit its assumptions and adjust its risk appetite.

You could imagine deploying a model in an enterprise the same way you put nanobots down on a planet and they terraform. The agents would phone people, set up meetings, request access to documents and systems, and ultimately be responsible for their own integration. Once change management becomes a model problem, you could imagine exponential progress as the transition becomes maximally parallelized by a tireless and very motivated swarm.

**Three kinds of diffusion problems**

**1. Intelligence-bound problems.** The easiest case for diffusion is [work in a verifiable domain](https://x.com/illscience/status/2125264135399370786), even when the work itself is intellectually demanding. For well-specified work in these domains we’re asymptoting toward solving nearly all of it on the order of quarters. Meanwhile those capabilities are paying extraordinary dividends in much more pedestrian day-to-day work, which is one reason there’s still so much growth left in coding.

**2. Human coordination problems.** The defining attribute of a reorg is that everyone who expects to benefit supports it and everyone who perceives it to be to their detriment resists. A model might quite reasonably conclude that sales and customer success should share an agent, only to discover it’s just reopened a three-year-old argument about who gets credit for renewals. The history of that argument is probably worth more to the integration agent than anything in the CRM. A surprising amount of what it takes to make a reorg work is tacit knowledge, and models will have to get very good at figuring out who has it and convincing sometimes reluctant and manipulative humans to share it.

The complication with department-level adoption is that each department that reorganizes changes the incentives for the departments around it. Enterprise diffusion starts to look like a series of interdependent reorgs. Some of those constraints will come from outside the company too. In a relationship sale the buyer may be perfectly happy to [pay a human premium](https://x.com/illscience/status/2127191150008422873), however much more efficient the new org looks from the inside.

**3. Entropy-bound problems.** You could solve the entire human coordination problem and still have a company beautifully reorganized around the wrong idea. As Marc says, the CEO has to know the right idea when they hear it and bet the company on it. This is a maddening but ultimately correct observation because there is no process for success. You just have to [Know What To Do](https://x.com/illscience/status/1435683354653835264), and be right.

Much of scientific research, finding product-market fit and creating new genres of music seem to demand what I’d call *productive entropy*. This is where [swarms](https://x.com/illscience/status/2122367199625290028) get particularly interesting. [Differences in specialization, risk appetite and patience](https://x.com/illscience/status/2126874968558637233) can lead a team of agents to explore ideas that even a brilliant frontier model would have passed over. More on this separately.

**What this means for 2027**

I’m skeptical that every enterprise function needs its own round of domain-specific hill climbing. [Code is already upstream](https://x.com/illscience/status/2041976828026614012) of a bunch of non-intuitive domains, including video and creative media, and it’s hard for me to believe that today’s SOTA models lack the general intelligence to do productive work in sales, legal or finance. However, if humans have to do all the human coordination, near-term progress in applied AI will be highly attenuated by the rate at which companies can reorganize themselves.

[The inversion](https://x.com/illscience/status/2090462366962250189) is one of the most important ideas in AI. We go from the model being a tool we call to the human being a tool the model calls as it pursues our long-horizon objectives. In the enterprise case you could give an agent the objective of reorganizing sales around what the models can now do, and a month later it’s phoning you because sales and customer success still can’t agree on who gets credit for renewals. You may be the only person at the company who can change the comp plan, which is a pretty good reason for the model to call you.

The maximalist view that I’ve come around to is that human coordination is a model capability and the most important hill climb for applied AI in 2027. We’ve already crossed the intelligence threshold for most of the work that matters in an enterprise. Whether models can drive their own diffusion into new environments will increasingly depend on qualities of the “model mind” that are orthogonal to intelligence. Persuasiveness, conscientiousness, openness, appetite for risk. These are the kinds of attributes we’d traditionally look for in an executive or a builder.

What’s tremendous to consider is that if models can learn to drive their own diffusion the way they learned to code, progress in economic diffusion could be just as nonlinear. GPT-7 or Fable 6 could arrive in 2027 ready to deploy itself inside millions of companies all at once. And if you think of how many important problems in society are human coordination bound, including things like building more housing supply, the implications of improved model capability in this direction are profound.

Either way, I'm grateful to the team at Situational Awareness for writing their letter and helping me develop my thinking on what the model maximalist version of economic diffusion might look like. Here's to an amazing 2027! 🥂
