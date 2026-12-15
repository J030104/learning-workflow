# Learning Workflow

Start with a topic, a page, or “continue where we stopped.” Get the big picture, work through the part that matters, and try explaining it back. Your course keeps the roadmap and the evidence for next time.

[Set up Codex or Claude Code](docs/setup.md) · [See a sample roadmap](core/records/example.md) · [Read the entry skill](SKILL.md)

## How a session works

<a href="docs/workflow-zh.png">繁體中文流程圖</a> · <a href="docs/workflow.svg">English SVG</a> · <a href="docs/workflow-zh.svg">中文 SVG</a>

<img src="docs/workflow.png" width="100%" alt="Orient introduces a topic. Explore works through an example. Explain-to-learn can switch to a simpler explanation, diagram, demo or narrated video. Check listens for reasoning. Records saves or resumes. Math, programming, engineering and Atlas join on demand.">

You can enter at any step. A pause stops the lesson. Ask for a hint, take over the explanation or skip a check. The assistant updates the course record at meaningful points.

## Try it

After [setup](docs/setup.md), start with a topic or paste a course link. Open a private course folder if you want progress saved across chats.

**Codex** · `$learning-workflow Why do larger groups count more in an average?`

**Claude Code** · `/learning-workflow Why do larger groups count more in an average?`

> **Tutor** — Each person gets one vote. Imagine two people averaging 4 and three averaging 9. The two groups contribute 8 and 27 points. That's 35 points across five people, so the mean is 7.
>
> **You** — Let me explain. If I average 4 and 9 directly, I give both groups the same weight.
>
> **Tutor** — Exactly. What happens to the overall mean if the smaller group doubles in size and keeps its average?

At this point the record can credit your explanation. The new prediction stays open until you answer.

| Say this | What happens |
| --- | --- |
| “Give me the map in a minute.” | See the relationships, your current spot and one suggested next step. |
| “先看這張圖，等我說下一頁。” | Follow the labels and arrows. Side questions keep your place. |
| “Show every line through page 14.” | Follow the original notation through the endpoint without repeated check-ins. |
| “還是有點抽象，可以畫給我看嗎？” | Use the same example in a diagram, then pick up at the step that was unclear. |
| “我先講，卡住再提示。” | Take the floor. Get a hint when you need one. |
| “Show my gaps. Move this branch first.” | Inspect and reorder your plan while keeping the evidence intact. |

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
