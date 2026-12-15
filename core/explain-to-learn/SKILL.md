---
name: explain-to-learn
description: Help a learner understand a specific technical concept through a clear explanation, diagram, interactive HTML demo, or narrated explainer video. Use when the learner requests one of these formats or wants an existing explanation made easier to understand.
---

# Explain to Learn

The topic alone is enough to start. Use the learner's requested format and language, or the current course's language when it is established. With no format specified, answer in chat with a brief explanation and one concrete example. Add a small inline sketch if it explains a relationship faster. When the learner asks for a diagram, use an inline diagram if it can convey the idea clearly. Make a standalone visual when requested or when the concept needs more detail. Use an interactive demo to show changes and tradeoffs, and a narrated animation when the learner asks for video. Combine formats when each answers a distinct part of the question.

Start from the current course's learning index or the source already in context. Read the closest relevant lecture section or worked example to establish notation, assumptions, and taught scope. If the course source cannot be found quickly, give a clearly labeled general explanation. Preserve units and qualifiers, label illustrative values, and check one worked case. When the learner asks to check understanding, ask one short prediction or recall question and wait for their reasoning before marking progress.

## Clear explanation

Start with the idea the learner needs, then explain the mechanism through one concrete example. Use short sentences, direct verbs, and consistent technical terms. Define a symbol when it first matters and keep equations beside their interpretation. Borrow these clarity principles from [ASD-STE100](https://asd-ste100.org/about.html). Use the controlled English standard itself only when the task calls for it.

## Diagram

Identify what the learner should be able to trace. Use a labeled flow, comparison, plot, or annotated figure that answers that question. Use the response language for headings and figure labels while keeping standard symbols, units, and acronyms. Use Mermaid for a small, static flow when supported. Use a plot for quantitative behavior and label its axes and units. If an optional renderer fails, switch to a simpler inline diagram and continue the explanation. Check the direction and meaning of each relationship, and inspect the rendered diagram when possible.

## Interactive demo

Expose the few inputs that affect the concept and show their effects immediately. Use an in-chat visualization when available and appropriate, or create a self-contained HTML file the learner can open locally. Include the default case, a reset, and brief instructions for one informative experiment. Test the default, a meaningful change, a boundary case, and reset. Follow the user's chosen delivery surface and keep private course materials local unless sharing is authorized.

## Narrated explainer video

Choose a short sequence of scenes, each with one teaching point. Align narration with the change or highlight it describes. Use animation to show the mechanism and add readable captions, especially for symbols and course vocabulary. Use the same example and values across formats when a video accompanies an interactive demo.

When local tools are available, use an installed speech voice in the learner's language and FFmpeg to assemble the animation and narration as an MP4. On macOS, `say` can exit successfully with an empty audio file if its speech service is unavailable in the restricted shell. Check that the generated clip has positive duration before rendering. Use the normal permission flow if access is needed. If narration remains unavailable, use another authorized media workflow or deliver a clearly labeled storyboard and narration script.

Check the final file for a non-silent audio track, representative frames, and captions that match the scene and stay readable. For browser playback, use H.264 video and AAC audio when available. When asked to add the lesson to an existing private course site, use its established source and index, link the interactive and video together, and verify both in the published version.
