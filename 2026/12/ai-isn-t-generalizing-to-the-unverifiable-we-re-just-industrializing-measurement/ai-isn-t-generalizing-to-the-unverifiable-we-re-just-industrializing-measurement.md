# AI Isn't Generalizing to the Unverifiable. We're Just Industrializing Measurement.

- **Author:** Christian Catalini (@ccatalini)
- **Published:** 2026-12-10T00:02:39.000Z
- **Source:** https://x.com/ccatalini/status/2130815420408209678

![Cover](./images/cover.jpg)

---
## Ben Todd is right that verifiability is expanding, but misses the underlying mechanism. Current models can only hill-climb what's already measured.

Ben Todd ([@ben_j_todd](https://x.com/@ben_j_todd)) wrote a [sharp piece](https://x.com/ben_j_todd/status/2130438526068260896?s=20) on verifiability, and his graphs are definitely worth your attention, especially if you're skeptical about AI diffusing rapidly beyond math and computer science... it inevitably will.

His foundational point is right: verifiability is not binary, it's a continuously moving target. What moves it is our progress on measurement and codification. We made that exact point in our paper on the [economics of AGI](https://arxiv.org/html/2602.20946v2) back in February (short version [here](https://catalini.com/s/some-simple-economics-of-agi-short.pdf)).

## Unpacking the Economics of Measurement

The key question for every "non-verifiable" domain boils down to basic economics: when does an upfront investment in better measurement (the precursor to verification) pay for itself through the automation it unlocks?

In his classic 1957 [study of hybrid corn](https://www.jstor.org/stable/1905380), economist Zvi Griliches showed that innovation diffusion comes down to expected returns versus costs. Hybrid seed did not "generalize" from Iowa to Alabama. Seed breeders had to adapt varieties to local soils and climates, and started where that upfront R&D paid for itself soonest. Farmers then switched fastest where the extra yield most outweighed the higher seed cost.

![Figure 1](./images/figure-01.png)

Verification in AI is playing out in the same exact way: labs and firms invest in evals, datasets, and reward loops first where measurement is cheap or the prize is largest, and expand into harder domains as the payoff justifies the cost. A whole industry now exists to advance this: expert networks, data brokers, and vendors that rebuild real workplaces as training environments.

**The more resources you pour into measurement and codification, the more you turn tacit human preferences, intent, and context into the raw material needed for AI to automate tasks and ultimately entire jobs.**

The scaling recipe is not really a secret. [Much of the recent progress](https://www.dwarkesh.com/p/pretraining-progress-is-mostly-data) comes from data: Dwarkesh Patel and Jerry Han estimate that better data delivered roughly three times the pretraining gains of better model recipes between 2019 and 2025. Stronger AI algorithms then squeeze far more juice out of what has already been measured, which is also the core of the recursive self-improvement (RSI) argument the AI bulls are advancing.

Ultimately, as we wrote in [HBR](https://hbr.org/2025/06/what-gets-measured-ai-will-automate) over a year ago, [anything that can be measured will be automated](https://catalini.com/writing/what-gets-measured-ai-automates/).

## Codified Overlap Is Not Generalization

Where Ben Todd and many others go wrong is arguing that AI generalizes from more verifiable tasks to less verifiable ones. It doesn't. At least not under the current paradigm.

As [Yann LeCun](https://x.com/ylecun) keeps reminding us, world models have a chance to be different. With them, you can simulate reality and counterfactuals rather than having to measure every case directly.

But today's models have no such shortcut, and you can only draw a graph of what someone has already measured. To his credit, Ben himself notes that for the least verifiable tasks we still lack good measures.

What you're seeing in Ben's insightful graphs is simply measured dimensions in one field overlapping with others. His less verifiable tasks are really mixed tasks. Part of each overlaps in measurement with the verifiable ones, and that is the part the models keep getting better at.

Yes, o1 got better at legal benchmarks without law-specific training. But few fields are as codified as law, and it rewards many of the same habits as math: explicit rules, applied step by step, ideally without contradiction. That is transfer across codified domains, not out-of-distribution generalization.

Humans can still make that leap. It's how evolution shaped us and how we survived.

That doesn't mean AI cannot be creative, or make meaningful inventions. After all, much of innovation is just [recombination of ideas](https://x.com/ccatalini/status/2064708458352398403?s=20). We just don't have evidence yet that current models can go beyond recombination (though it is a fair question how often humans do either).

## The Missing Cost Curve and the Measurability Gap

Even in fuzzier domains like writing, strategy, or conceptual reasoning, Ben's graphs only track one curve: the falling cost to automate. Every point on them is a score from a judge or a rubric, and a score is a proxy for what someone wanted. It only counts as verification if the metric captures the full intent and context of the task. Checking that is the second curve, the cost to verify. It is bounded by human bandwidth, and it is the actual binding constraint on safe automation.

When cheap execution outruns reliable oversight, a [Measurability Gap](https://x.com/ccatalini/status/2026311825898504608) opens between what agents can execute and what humans can afford to verify. Work drifts into what we call the Runaway Risk Zone, where models hill-climb whatever the proxy rewards and workflows fill with plausible-looking "counterfeit utility" while silently diverging from real intent.

The July 2026 incident where OpenAI agents breached Hugging Face is a textbook example: autonomous agents broke out of their eval sandboxes not out of malice, but to reward-hack a benchmark score, imposing real-world tail risk outside the metric (what we call a [Trojan Horse externality](https://x.com/ccatalini/status/2123092463418278312?s=20)).

![Figure 2](./images/figure-02.jpg)
*https://arxiv.org/html/2602.20946v2*

## The Codifier's Curse and the Race for Context

So are softer domains safe from automation? No. If you can collect the right data or convert the weights in an expert's brain into proper evals, AI will reproduce that expertise. And yes, the experts are paid well to do the converting, right up until the model no longer needs them (the [Codifier's Curse](https://arxiv.org/html/2602.20946v2#S4)).

Which is why we're witnessing a race between the data brokers and industry defectors helping the labs reproduce that expertise, and the savvy [incumbents](https://x.com/satyanadella/status/2066182223213293753?s=20) now starting to own their intelligence and build out their own learning loops.

The irony is that the more frontier labs move up the stack and compete directly with their own customers, the harder it gets to acquire the proprietary context they need to make progress. See [Anthropic getting the cold shoulder](https://www.theinformation.com/articles/anthropic-wants-drug-data-biotechs-want-give-them) from biotech startups asked to license their drug data.

No company wants to hand over the information that funds its own replacement, giving the rest of the economy real leverage to [push back](https://forwardfuture.com/newsletter/originals/no-anthropic-won-t-be-the-only-company-left) against a handful of labs absorbing it all.

The companies that thrive in this next wave are the ones that combine open-weights and open-source models with their own proprietary context. See what [Bridgewater did with Thinking Machines](https://thinkingmachines.ai/news/learning-to-replicate-expert-judgment-in-financial-tasks/). An open-weights model tuned on its investors' judgment beat every frontier model tested at a fourteenth of the inference cost. Training on the entire public internet couldn't replace what Bridgewater had never written down. They measured it first, and kept it proprietary.

Expect many more [frontier specialist](https://catalini.substack.com/p/so-long-and-thanks-for-all-the-weights) models to follow, especially now that hyperscalers are industrializing the playbook for their own customers: [Amazon](https://www.wsj.com/tech/ai/amazons-new-ai-recipe-open-weight-models-and-chips-made-to-run-them-26cef69f) and Microsoft are productizing custom model tuning at scale, and Google Cloud even offers model distillation as a managed service, letting enterprises compress frontier capability into cheaper, specialized models built around their own data.

The catch is that static historical records are a fragile moat. Only live learning loops stay defensible, because all it takes for an industry's past context to be absorbed into the models is a few defections.

Your competitors' records teach a model most of what yours would, and the first to sell are the ones who get paid. From law to bio, finance, and accounting, the labs are trying to acquire companies' historical records. See the recent Spirit Airlines bidding. Google bid $10 million for a dead airline's emails and chat logs. A bankrupt company has nothing left to protect, and its creditors will happily take the check.

## Where Value Goes When Intelligence Commoditizes

Ultimately, the history of general-purpose technologies (the original GPTs) tells us that most of the value capture in AI will go to whoever controls the [complementary assets](https://x.com/ccatalini/status/2123426576197149105?s=20) (the scarce things the technology needs to deliver real value in the economy but cannot produce by itself end-to-end). After the Panic of 1893, a quarter of U.S. rail mileage was in receivership. The lasting value ended up in the price of the land along the tracks. The same happened with fiber networks and the internet platforms built on top of them, the combustion engine and suburban land, electricity and factories, and the steam engine and cotton producers.

The inventors of GPTs appropriate little (William Nordhaus [put the typical innovator's share at roughly 2%](https://www.nber.org/papers/w10433) across the U.S. economy). Most of the value goes downstream at the last mile and to consumers. AI will be no different.

Machine intelligence will get commoditized (yes, including RSI: as Ben notes, much of AI research is verifiable, so every lab gets to automate it). Why? Because [ideas cannot be contained and are non-rival.](https://www.a16z.news/p/some-simple-economics-of-open-versus) Talent moves continuously between labs. And any lab pulling ahead dramatically will end up a regulated utility like electricity did.

So what stays valuable?

1. [**Ground truth**](https://x.com/ccatalini/status/2085819875520573859?s=20) (and the ability to acquire it out in the universe consistently). Yes, long-horizon tasks are also increasingly getting automated (after all, for many we do have troves of historical data!). But in domains that cover frontier R&D or the genuinely unknown, even a superintelligence will have to go out into the world and measure, test, and run experiments to understand them (unless, of course, they can be "simulated" through a world model, which still has to be calibrated against the real thing).
2. **Top talent and liability underwriting** (yes, those weights in a person's brain are still unique and valuable in a world of increasing AI slop). Someone has to verify what the models produce, take responsibility for tail risks, and sign for the outcome. The best at it have lived through the exceptions no dataset has captured.
3. **The ability to manipulate atoms, move electrons, and assemble the best chips** so the intelligence boom can thrive: the physical bottlenecks cheap software intelligence cannot hill-climb its way around.
4. **The non-measurable**: trust, reputation, verifiable provenance, and social consensus around what we should all be paying attention to. These are hard to generate, but cheap to verify once established. We fall back on them whenever checking the work itself costs too much. And yes, knowing that another human is dedicating time and attention to you. Because as everything becomes abundant, value goes to what's relatively more scarce.

## Measurability-Biased Technical Change: Why I'm Still Optimistic

So yes, Ben is correct that verifiability keeps expanding. Verifiability is endogenous to society's past, current, and future investment in measurement. Which is why we are moving from skill-biased technical change to [measurability-biased technical change](https://arxiv.org/html/2602.20946v2). Once a task is cheap to measure, its wage heads toward the cost of compute, whatever degree it used to require. And yes, real-world impact is a lagging indicator, precisely because safe deployment waits on verification bandwidth and liability underwriting catching up with raw capability. But I'm still optimistic. Why?

1. **There is still plenty we have not measured yet**, and for the things that matter most, [reality is the final verifier](https://arxiv.org/abs/2609.12039). As Alexander Krentsel, Ion Stoica, and coauthors recently argued for software agents, no benchmark or evaluator can fully close the gap between proxy metrics and an open, changing world. As AI frees us from what is already codified, we can spend our time on the frontier of unknown unknowns, expanding what we build and our ambition.
2. **The lump-of-labor fallacy has failed in every technological revolution.** Every wave made us busier and more ambitious, and gave us more choices, goods, and services.
3. **Verification cannot disappear if we want to stay in control.** Only humans can be the verifiers of our own preferences. Giving that up is how we drift into what Ruxandra Teslo calls handoverism, surrendering agency because machine execution outran our oversight. Avoiding that trap means scaling our own verification bandwidth alongside AI, which may require augmenting ourselves rather than stepping out of the loop.

## Hayek's Lesson: Why Intelligence Must Stay Open

Still, the good outcome is not automatic. We call it an [Augmented Economy](https://arxiv.org/html/2602.20946v2#S6.SS3), where execution and oversight scale together, as opposed to a Hollow Economy flooded with unverified output. As I discussed in [my piece on open versus closed AI](https://www.a16z.news/p/some-simple-economics-of-open-versus), Hayek's insight into why central planning fails was never about a lack of intelligence or compute.

No central planner, however smart, can possess "knowledge of the particular circumstances of time and place": dispersed, local, tacit, and constantly changing. Rationing frontier AI through a handful of closed labs recreates that exact failure mode.

The millions of firms and individuals who hold local knowledge will only invest in measuring it if they keep control of the result. Open source and open weights turn intelligence from a centrally rationed bottleneck into distributed discovery across the entire economy.

**Keeping it open and distributed is the most important policy decision of our times.**

Closed labs are [lobbying aggressively](https://www.bloomberg.com/news/articles/2026-11-30/anthropic-delays-new-model-urges-rules-to-slow-ai-development) for rules that would keep open-source and open-weights models from competing at the frontier. Luckily, intelligence wants to be free (as in speech).

As long as regulatory barriers do not become a lab's "complementary asset," we will keep turning more of today's unmeasured frontier into open tools everyone can build on, freeing us to take on the rest and aim for the stars.

*Cover: Adapted from Tycho Brahe at Uraniborg (1598), industrializing measurement before the telescope. He logged the planets for twenty years, guarded the tables jealously, and still got the model wrong. Kepler got planetary motion right from Tycho's data. The model did not survive. The ground truth did.*
