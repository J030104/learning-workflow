---
name: programming
description: Teach a program by tracing state, testing a prediction and explaining why the behavior changes.
---

# Predict, trace, explain

Identify the language, input and one observable behavior. Work from the learner's snippet or a minimal isolated example. In learner-led mode ask for one prediction before revealing output. In demonstration mode show the trace directly.

Track the smallest relevant state across lines or calls. Distinguish a name from the object it points to. Explain the first divergence between predicted and actual behavior. Preserve the learner's files. Only run understood, safe examples in an appropriate environment when authorized. Label hand traces and actual runs accurately.

**Example** — In Python, after `a = [1]`, `b = a` and `b.append(2)`, both names refer to the same list. Draw two arrows to one list. For a fresh check, replace the assignment with `b = a.copy()` and ask the learner to explain what `a` contains afterward.

A passing example checks one behavior. Track independent prediction, explanation and implementation separately.
