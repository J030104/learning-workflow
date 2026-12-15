# Learning Workflow

**English** · [Traditional Chinese](README.zh-TW.md)

Study by voice or text in Codex or Claude Code. Start with a topic, a page or a course link. Get the big picture, work through one example and explain it in your own words. Next time, pick up at the step where you got stuck.

[Set up Codex or Claude Code](docs/setup.md) · [See a sample roadmap](core/records/example.md) · [Read the entry skill](SKILL.md)

## How a session works

<img src="docs/workflow.png" width="100%" alt="Orient introduces a topic. Explore works through an example. Explain-to-learn can switch to a simpler explanation, diagram, demo or narrated video. Check listens for reasoning. Records saves or resumes. Math, programming, engineering and Atlas join on demand.">

[Open the full-size diagram](docs/workflow.svg)

You can enter at any step. A pause stops the lesson. Ask for a hint, take over the explanation or skip a check. The assistant updates the course record at meaningful points.

## Try it

After [setup](docs/setup.md), start with a topic or paste a course link. Open a private course folder if you want progress saved across chats.

**Codex** · `$learning-workflow Why can’t I just average two group averages?`

**Claude Code** · `/learning-workflow Why can’t I just average two group averages?`

> **Tutor** — Each person gets one vote. Imagine two people averaging 4 and three averaging 9. The two groups contribute 8 and 27 points. That's 35 points across five people, so the mean is 7.
>
> **You** — Let me explain. If I average 4 and 9 directly, I give both groups the same weight.
>
> **Tutor** — Exactly. What happens to the overall mean if the smaller group doubles in size and keeps its average?

At this point the record can credit your explanation. The new prediction stays open until you answer.

| Say this | What happens |
| --- | --- |
| “Can you give me a one-minute overview?” | See the relationships, your current spot and one suggested next step. |
| “Walk me through this figure. Wait for me to turn the page.” | Follow the labels and arrows. Side questions keep your place. |
| “Go line by line until the end of page 14.” | Follow the original notation through the endpoint without repeated check-ins. |
| “I’m still lost. Can you draw it?” | Use the same example in a diagram, then pick up at the step that was unclear. |
| “Let me try first. Give me a hint if I get stuck.” | Take the floor. Get a hint when you need one. |
| “What haven’t I covered yet? Let’s start there.” | Inspect and reorder your plan while keeping the evidence intact. |

## What stays with the course

With a selected writable course, the assistant looks for existing notes, summaries, sources and progress. A new course gets one editable [learning/ROADMAP.md](core/records/example.md) with the current position, topic dependencies and a short evidence history. Existing courses keep their own structure. A discussion, a supported explanation and an independent solution are different observations.

Without a course, start immediately in chat. With read-only access, keep a copyable checkpoint. Updates happen during the conversation. There is no background service, microphone capture or automatic publication.

## Inside the toolkit

| Layer | Skills |
| --- | --- |
| One entry point | [Learning Workflow](SKILL.md) chooses what to load for the current turn. |
| Core | [Orientation](core/orient/SKILL.md) · [Exploration](core/explore/SKILL.md) · [Understanding checks](core/check/SKILL.md) · [Roadmap and progress](core/records/SKILL.md) |
| Change how an idea is explained | [Explain to Learn](core/explain-to-learn/SKILL.md) uses plain language, a diagram, an interactive demo or a narrated video. You can request it directly or during a lesson. |
| Optional methods | [Math](subjects/math/SKILL.md) · [Programming](subjects/programming/SKILL.md) · [Engineering](subjects/engineering/SKILL.md) |
| Optional integration | [Course Learning Atlas](tools/atlas/SKILL.md) locates source material. No site build required. |

To extend it, add a focused skill folder under `subjects/` or `tools/` and link it from the entry skill with a clear trigger. Keep course data and machine-specific paths outside this repository.

[What the three beginner simulations covered](docs/field-checks.md)
