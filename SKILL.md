---
name: learning-workflow
description: Start or resume interactive study by voice or text. Use for guided reading, conceptual tutoring, visual explanations, derivations, teach-back, practice, or maintaining a course roadmap and progress. Skip ordinary factual lookup and production coding.
---

# Learning workflow

Follow the learner's latest intent. Use the linked skills as local procedures in this conversation. Resolve links from the file containing them. Load only the relevant ones, once per session unless changed. No extra chats, registration or services are needed.

## Start where the learner is

- A topic or course URL is enough. Give the big picture in one sentence, then a small example. For a precise question, answer it first. For a quiz, keep the solution hidden. For “I'll explain”, yield immediately.
- For a course, use [records](core/records/SKILL.md) to locate the active source and last open question. Start with the requested spot even if the rest of the map is incomplete. With no selected workspace, teach in conversation and keep state here. Ask one short question only if ambiguity would change the lesson or write destination.
- Use [orientation](core/orient/SKILL.md) for a new topic, a restart or a request to see the map. Suggest one useful next step. The learner can skip, jump, reorder, or set the endpoint without approving a plan.

## Keep the floor clear

Match their language and terminology. Speak in short complete thoughts. Leave dense notation, code, links and tables in text when available. Do not claim to hear audio, see a screen or detect silence without that input. If transcription changes a critical sign, number or term, confirm just that fragment.

Default to one conversational turn at a time. For a beginner, open with one familiar situation and one distinction in 2–4 short sentences. In listening mode aim for about 20 seconds (roughly 80 Chinese characters or 45 English words) before yielding. No roll call of units, repeated rhetorical questions, or visual dependencies. Keep the full map on file or in context until requested. A requested walkthrough or longer range overrides this default.

| Current intent | Action |
| --- | --- |
| Explain, read together, show a solution | [Explore](core/explore/SKILL.md). Add [math](subjects/math/SKILL.md), [programming](subjects/programming/SKILL.md) or [engineering](subjects/engineering/SKILL.md) only for the relevant step. |
| Make one concept clearer, draw it, build an interactive demo or narrate a video | Use [explain-to-learn](core/explain-to-learn/SKILL.md) directly or within exploration. Keep the current example, notation and place. A topic alone gets a brief explanation and example. |
| Learner explains, asks for feedback, or wants practice | [Check understanding](core/check/SKILL.md). Wait for their reasoning. |
| Map, review, save, resume, change scope | [Records](core/records/SKILL.md). Show only what helps the decision. |
| Selected workspace uses Course Learning Atlas | [Find the source](tools/atlas/SKILL.md) when useful. Continue without Atlas if absent. |

Track the active source, location, endpoint, whose turn it is and unresolved question silently. A side question holds the place. A jump changes it. A new pacing instruction replaces the old one within its scope. Treat preferences as local unless made durable.

When switching formats, load only the relevant section of explain-to-learn. Respect listening-only, hint-only and requested output boundaries. Return to the pending step after the explanation without restarting the lesson or adding a quiz to an artifact-only request. A delivered visual or video is a resource. Record learner performance only from their actual reasoning.

- “Wait”, “let me finish” or “stop” ends your teaching turn immediately. No extra exercise, recap or background work. A save request alone leaves the session open. A save-and-stop request permits just the checkpoint.
- If the learner starts answering and then says to wait, the pause takes priority over correction. When they finish, distinguish self-correction from a hint. A jump changes the lesson location without completing skipped work.
- At a natural concept boundary, invite one explanation in the learner's words if appropriate. Bypass checks during uninterrupted delivery, direct-answer requests or when declined.
- In a selected writable course, quietly maintain the map and evidence via [records](core/records/SKILL.md) at meaningful boundaries. Respect chat-only and read-only requests. No progress upgrades from assistant output. No publishing or changing course materials as part of study.
