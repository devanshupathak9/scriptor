# Class Script Authoring Pipeline
## Scriptor
An system that takes a short, structured brief from an instructor and drafts a teaching-ready class script  one the instructor can read, lightly edit, and approve, rather than write from scratch. The instructor stays in control and signs off on the final version; the system does the heavy lifting of the first (and second, and third) draft.

### **The Problem**
---

Build a pipeline that converts a structured instructor brief into a teaching-ready class script.

The generated script should be as close as possible to what a strong human instructor would have written themselves. A reviewing instructor should feel like they are editing a capable colleague's draft, not cleaning up a generic LLM dump.

### **Inputs (the instructor brief)**
---

The instructor provides the following. Treat this as input contract and define a clear schema for it.

1. *Overall topic of the class* — the subject of the session (e.g. "Indexing in PostgreSQL").
2. *Agenda* — the ordered list of things to be covered in the session.
3. *Beginner vs Advanced split* — the composition of the audience (e.g. 70% beginner / 30% advanced). This should shape depth, pacing, vocabulary, and how much foundational material is assumed.
4. *Duration* — total class length (e.g. 90 minutes). The script must realistically fit this budget.
5. *Content vs Code ratio* — how the session should be split between conceptual explanation and hands-on/live code (e.g. 60% content / 40% code). This drives structure and pacing.
6. *Topics already covered (optional)* — prior sessions or concepts the audience already knows. The script should treat these as assumed knowledge, avoid re-teaching them, and ideally make callbacks to them rather than re-deriving them.


### **Expected Output**
---

A class script that an instructor could teach from. You own the exact format, but a strong script generally includes:
1. An opening / hook and a one-line framing of what the session delivers.
2. Per-agenda-item segments, each with the talking points / narrative the instructor will deliver, the depth calibrated to the beginner/advanced split, code walkthroughs or live-coding steps where the content/code ratio calls for them, and worked examples or analogies.
3. Comprehension checkpoints — questions or quick exercises at sensible moments.
4. Transitions between segments so the session flows rather than reading as disconnected sections.
5. Time allocation per segment that sums to the requested duration.
6. A closing / recap and a pointer to what comes next.

Make the output structured enough that an instructor can review and regenerate parts of it independently.

### **Core Requirements**
---

Your pipeline must satisfy the following:

1. Faithfulness to the brief. The script covers every agenda item, fits the duration, respects the content/code ratio, and matches the audience level. None of these should be aspirational — they should be observable in the output and, ideally, checkable.
2. Level adaptivity. The same topic at 80% beginner should read meaningfully differently from the same topic at 80% advanced — in the explanations chosen, the assumed background, the pace, and the depth of the code. Demonstrate this difference.

3. Pedagogical soundness. Concepts should be introduced before they are used, build on each other, and be reinforced. The script should teach, not just enumerate facts.

4. Human-in-the-loop sign-off (required). A human instructor reviews and approves the final script before it is ever used. Design for this rather than treating it as an afterthought:

5. Make the draft easy to review — clear structure, and ideally a short rationale for non-obvious choices (why this depth, why this example) so the reviewer can trust or challenge it.
---
