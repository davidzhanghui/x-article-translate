# How OpenAI Skydive Works Internally: The Architecture Behind Real-Time AI Computer Use

- **Author:** Siddharth (@Siddukharche)
- **Published:** 2026-12-19T17:42:37.000Z
- **Source:** https://x.com/Siddukharche/status/2134343660238225901

---
How OpenAI Skydive Works Internally: The Architecture Behind Real-Time AI Computer Use

An engineering deep dive into real-time multimodal inference, continuous desktop video and audio-token streaming, computer-use execution, benchmark latency gains, and real-time safety systems introduced in December 2026.

**OpenAI Skydive** is a real-time computer-use interface introduced in December 2026.

The interesting part isn't just that Skydive can control your computer. It's how OpenAI redesigned the entire computer-use architecture to make an AI agent see, understand, and interact with a desktop continuously instead of relying on the traditional screenshot → reasoning → action → screenshot loop.

## 1. What exactly is Skydive?

Traditional AI assistants primarily work with text. Computer-use agents go one step further: they interact with graphical user interfaces (GUIs).

*“Open Photoshop, find my latest project, remove the background, and export the image.”*

A traditional chatbot might explain how to do this. A computer-use agent can actually perform the task.

Skydive takes this concept further by combining six capabilities, powered by advancements in the GPT-6 model family:

01Real-time visual perception

02Multimodal AI inference

03Streaming audio processing

04Computer interaction

05Real-time action execution

06Safety monitoring

## 2. The internal architecture of Skydive

At a high level, the architecture can be understood through six interconnected components.

User Input

01

Voice instructions + Text instructions

Accepts natural spoken requests or written prompts describing multi-step tasks across desktop apps.

Real-Time Multimodal Streaming

02

Live desktop video + Audio token stream

Replaces repeated screenshot polling with continuous visual frames and live audio tokens streamed straight into inference.

GPT-6 Model Family

03

Visual understanding + Instruction interpretation + Decision making

Continuously interprets the live interface alongside user intent to choose the next UI action or pause for clarity.

Computer Control Layer

04

Mouse movement + Clicking + Keyboard input + Navigation

Translates model decisions into OS-level pointer moves, clicks, typing, scrolling, and application navigation.

Real-Time Safety Layer

05

Action monitoring + Blocking + User confirmation

Inspects proposed actions before execution, pauses consequential operations for review, and yields immediately to human input.

Desktop Application

06

Actions executed + Results observed + User feedback

Target software updates live while the model keeps observing the resulting state without waiting for a separate screenshot turn.

Conceptual architecture based on OpenAI's published description, not an official internal implementation diagram.

## 3. Real-time multimodal streaming: The biggest architectural change

This is arguably the most interesting engineering decision behind Skydive. Earlier computer-use agents repeatedly captured screenshots, asked the model to interpret each static frame, emitted an action, and captured another screenshot to verify the result.

Traditional computer-use loop

1. Capture a screenshot.
2. Send the screenshot to the AI model.
3. Model understands the screen.
4. Model generates a mouse or keyboard action.
5. Execute the action.
6. Capture another screenshot to verify the result.

Every screenshot creates another observation cycle and repeated latency overhead.

Skydive's real-time approach

Continuous desktop video stream

The model continuously receives visual information about the desktop, including while actions are executing.

Streaming audio tokens

Spoken instructions are streamed directly into the model instead of waiting for a complete voice recording.

Real-time interaction

The model can understand changes on the screen while computer actions are happening.

## 4. How does the AI understand what is happening on the screen?

Imagine opening a browser with multiple tabs, menus, buttons, and forms. Unlike a text-only LLM, a multimodal model processes visual information alongside language instructions to answer five questions continuously:

1. Which application is currently open?
2. What elements are visible?
3. Where is the required button?
4. What changed after the previous action?
5. What should happen next?

For example, when asked *“Open the latest report and download it,”* the system must interpret the instruction, understand the current visual interface, identify the relevant report, and interact with the correct controls.

**Important engineering distinction:** OpenAI has disclosed continuous video and audio-token streaming, but hasn't publicly documented every internal visual encoder, UI element detection algorithm, or action-selection implementation. Those details shouldn't be confused with confirmed architecture.

## 5. Computer control layer: Turning decisions into actions

Understanding a screen is only half the problem. The execution layer translates model decisions into operating-system actions:

Mouse movement

Mouse clicks

Keyboard input

Scrolling

Application navigation

Interface interaction

Conceptual flow · “Open Google Sheets and create a new spreadsheet”

1. Understand the requested task.
2. Observe the current desktop.
3. Identify the browser or spreadsheet application.
4. Navigate to the relevant interface.
5. Execute the required interactions.
6. Observe the resulting screen.

Because Skydive observes the screen while actions execute, it avoids waiting for a separate screenshot cycle. The exact internal action protocol and operating-system integration details have not been fully published.

## 6. Real-time safety: How does Skydive prevent dangerous actions?

An incorrect text response is one thing. An incorrect action that sends an email or permanently deletes a file is another. OpenAI redesigned its safety stack to operate in real time:

- Monitoring actions before execution.
- Blocking unsafe responses or actions.
- Prioritizing human input over agent input.
- Allowing users to interrupt execution.
- Pausing for review before certain consequential actions.

Before sending a message or permanently deleting files, Skydive pauses for user review. Users can also regain control immediately by moving their mouse or using the emergency stop controls.

## 7. Why is Skydive significantly faster?

The biggest improvement comes from changing how the model receives information—eliminating repeated turn-taking overhead for both vision and audio.

- **Repeated screenshots**: Skydive: Continuous video
- **Separate observation cycles**: Skydive: Continuous observation
- **Screenshot-based feedback**: Skydive: Real-time visual feedback
- **Audio processed through conventional turn-taking**: Skydive: Streaming audio tokens
- **Repeated interaction overhead**: Skydive: Optimized real-time interaction

Previous Computer Use

11 min

OSWorld 2.1 evaluation

Skydive

2 min

5×+ faster task completion

Model Response Time

17× Default · 26× Fastest

Reported tier comparison

OpenAI reports similar accuracy to its previous computer-use approach. Results are benchmark-specific, not a guarantee for every application or task.

## 8. Privacy and data handling

A system continuously observing your desktop needs strong privacy controls. OpenAI states that **images, video, and microphone audio from the Skydive app are not stored or retained.**

If safety checks flag a concern, OpenAI may retain:

- The transcript of what was said or prompted.
- A text-based summary of screen content.
- A record of the agent's actions.

This distinction matters because real-time visual processing and long-term storage are two different things.

## 9. Limitations and engineering challenges

Challenge 01

Application latency

A slow website or application can delay the entire workflow.

Challenge 02

Visual ambiguity

Different applications may have similar buttons, menus, and interface elements.

Challenge 03

Action reliability

A correct visual interpretation does not guarantee a correct interaction.

Challenge 04

Safety

Real-time action monitoring is essential when agents can interact with sensitive applications.

Challenge 05

Human supervision

Users still need the ability to interrupt, correct, and approve consequential actions.

OpenAI acknowledges that application response times and software-imposed interaction limits can restrict execution speed.

## 10. What AI engineers should learn from Skydive

- **Multimodal AI**: What Skydive demonstrates: Combining visual and audio inputs
- **Streaming inference**: What Skydive demonstrates: Processing inputs continuously
- **Computer-use agents**: What Skydive demonstrates: Turning model decisions into UI actions
- **Low-latency architecture**: What Skydive demonstrates: Reducing observation and interaction overhead
- **Human-in-the-loop**: What Skydive demonstrates: Allowing users to interrupt and review
- **AI safety**: What Skydive demonstrates: Monitoring actions before execution
- **Real-time systems**: What Skydive demonstrates: Coordinating perception and execution

Building an AI agent isn't just about selecting a powerful LLM. It requires engineering the entire system around the model: input streaming, perception, inference, execution, feedback, and safety.

## Final thoughts & Further reading

Skydive represents an important shift in how we think about AI agents. We are moving from AI systems that tell us what to do toward AI systems that can actually perform tasks inside the software we already use.

The interesting innovation isn't simply giving an LLM access to a mouse and keyboard. It's redesigning the interaction architecture so the model can continuously perceive, reason, act, and adapt in real time.

The future of AI agents isn't just better answers. It's better execution.

Further reading

- [1.OpenAI: Meet Skydive – Official engineering explanation·openai.com](https://openai.com/index/meet-skydive/)
- [2.Reuters: What is OpenAI's Skydive?·reuters.com](https://www.reuters.com/technology/what-is-openais-skydive-how-does-it-let-chatgpt-run-your-computer-2026-12-15/)
- [3.OpenAI: Skydive architecture and safety details·openai.com](https://openai.com/index/meet-skydive/?type=AI)

Note: This article distinguishes publicly disclosed engineering details from conceptual architectural explanations. OpenAI has not released the complete proprietary implementation.
