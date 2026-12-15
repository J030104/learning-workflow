# Learning Workflow

Start with a topic, a page, or “continue where we stopped.” Get the big picture, work through the part that matters, and try explaining it back. Your course keeps the roadmap and the evidence for next time.

[Set up Codex or Claude Code](docs/setup.md) · [See a sample roadmap](core/records/example.md) · [Read the entry skill](SKILL.md)

## How a session works

```mermaid
flowchart TD
    A["Choose a topic or resume"] --> B["See the big picture"]
    B --> C["Explore one idea or example"]
    C --> D["Explain it in your words"]
    D --> E{"What needs work?"}
    E -->|One missing link| C
    E -->|Ready| F["Try a new case or move on"]
    C -. Skip the check .-> F
    F --> G["Save the next starting point"]
    G -. Next session .-> A
    H["Course materials and history"] -. Guide .-> B
    G -. Update .-> I["Course roadmap and progress"]
```

You choose the pace. Interrupt, take over, ask for the full solution or stop at any time. The assistant handles course records quietly as you go.

## Try it

Open your course folder after [setup](docs/setup.md). A single sentence is enough.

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
| Optional methods | [Math](subjects/math/SKILL.md) · [Programming](subjects/programming/SKILL.md) · [Engineering](subjects/engineering/SKILL.md) |
| Optional integration | [Course Learning Atlas](tools/atlas/SKILL.md) locates source material. No site build required. |

To extend it, add a focused skill folder under `subjects/` or `tools/` and link it from the entry skill with a clear trigger. Keep course data and machine-specific paths outside this repository.
