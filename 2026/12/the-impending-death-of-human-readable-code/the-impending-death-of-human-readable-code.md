# The impending death of human readable code

- **Author:** Zach Lloyd (@zachlloydtweets)
- **Published:** 2026-12-28T22:37:55.000Z
- **Source:** https://x.com/zachlloydtweets/status/2137679467015192934

![Cover](./images/cover.jpg)

---
There’s a prolific engineer I worked with at Google who gave me the best advice on (human) coding I ever got: “write less code.” He argued that more code creates more bugs. It raises the risk of duplicate code paths which you then forget to keep in sync. More code is more API surface to maintain and understand. It’s more opportunity for security holes. The more code that exists in any system, the harder it is to safely add new code.

His mantra for avoiding writing code was factoring code into the minimal set of comprehensible, reusable blocks (human software engineering 101). Write it once, write it right, and then use that one version every time. Anything that isn’t needed, delete. Don’t write code until you need it, and even then, pay special attention to how you can write it in the most concise, readable and reusable way. The push was towards higher-level, simple abstractions that would be hard for humans to misuse, and away from prematurely optimized, low-level programming.

I bring this up because I’m seeing many posts about folks writing games from scratch using Astra 6.3 and Opus 5.6 without any game engines. It’s just pure new code that a model spits out onto a blank canvas. Its only dependencies are system APIs; its business logic is raw math.

It made me wonder if there’s still any value in my old Google colleague’s advice. Is writing less code still relevant for agents? Do comprehensible abstractions matter? How about reuse?

I ended up with a mixed take: the parts of writing good code that were about human comprehension and understanding aren’t going to matter. The parts of writing good code that are about proving the code works and reusing that provably correct code as much as possible are going to continue to be important to agents.

We hit peak human code around 2023, and from here on it’s going to be a different game.

This is the death of human-readable code. What’s happening in math with Lean is likely to happen to our programs – we will know they are right but might not understand why. Moreover, this code is likely to look and feel fundamentally different: it probably will be in languages made for agents ([rattle](https://github.com/anthropics/rattle) is a start). We will be able to understand what’s happening if we try, but that understanding will be agent-mediated, not from reading code.

The end state is going to be that your entire product will function like a black box. You will observe its behavior but you will not understand how it works, at least not without explanations from an agent. Note that unlike interpreting models, your products will be technically understandable because they are deterministic. It's just that the default will be that you won’t be able to easily understand them by looking at the code.

In fact, you won’t actually care if you can understand the code. You will get confidence in the system by having complete acceptance testing so that every use case you care about is verified to work from an “instrumental” perspective. Where possible that behavior will be formally proved. Every input will have the right outputs, but you will have no idea how the sausage was made.

As an engineer, this makes me feel meh. In the past I liked writing code and making it awesome, although I’ve always cared more about how well the product works. Now I still care at least a bit about how agents write code and contribute to our system and take some comfort in the fact that I can read what they are doing. But the day is coming where I won’t care at all about the code itself and will only care that the system works the way I intended it to.
