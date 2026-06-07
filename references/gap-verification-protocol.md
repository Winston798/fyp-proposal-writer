# Gap Verification Protocol

## Purpose

This document provides a rigorous, step-by-step protocol for verifying that a claimed research gap is REAL, DEFENSIBLE, and ACADEMICALLY SOUND — not a hallucinated or superficial gap that will be rejected by supervisors.

All example citations in this document are illustrative. Do not cite them, copy their numbers, or treat them as real evidence unless they are independently verified from original sources.

**Use this when:**
- A user claims to have identified a research gap
- You need to validate a problem statement before drafting
- Reviewing a proposal draft and questioning the gap's validity
- A supervisor has rejected a gap as "not real" or "already solved"

---

## Why Gaps Get Rejected

The #1 reason FYP proposals fail at the problem statement stage is a **pseudo-gap** — a gap that appears real to the student but is immediately recognized as invalid by an experienced researcher.

Common supervisor responses to pseudo-gaps:
- "Have you read [recent paper]? It solves exactly what you claim is a gap."
- "That's not a gap, that's just using a different algorithm on the same data."
- "The limitation you describe can be fixed by tuning parameters, not by a research project."
- "'No one has done this' usually means you haven't searched enough."
- "Your 'gap' is really just 'I want to build an app.'"

---

## Source Verification Requirement

Do not accept a paper, quote, metric, limitation, or future-work claim solely because the user or an AI summary says it exists.

For every source used in the 3-Paper Evidence Rule:
1. Prefer the original PDF, DOI landing page, publisher page, or official proceedings page.
2. Record the source location used as evidence: Limitations, Future Work, Conclusion, Recommendations, Discussion, or exact page/section.
3. Use exact short quotes only when needed; otherwise use precise paraphrase with section/page notes.
4. If only a title, abstract, citation list, or secondary summary is available, mark the source as unverified.
5. If any required evidence source is unverified, do not validate the gap. Return the missing verification tasks.

Use `assets/gap-evidence-template.md` to capture these checks before writing final gap prose.

---

## The 5 Pseudo-Gap Types (With Detection Tests)

### 1. The Trivial Variation Gap
**Pattern**: "No one has applied [Algorithm X] to [Dataset Y]"

**Why it's usually wrong**: Applying an existing algorithm to a new dataset is not inherently research. The algorithm and dataset are both known; the combination may be trivial.

**Valid only if**: The target domain has fundamentally different characteristics that make the algorithm fail or require significant adaptation. For example:
- Medical images have different noise patterns than natural images
- Low-resource languages have morphological complexity that breaks standard NLP pipelines
- Edge devices have memory constraints that invalidate desktop-optimized models

**Detection Test**: Ask: "If you explain your gap in one sentence, does it sound like 'I will use X on Y'? If yes, it's probably trivial."

**Example — INVALID**: "I will apply ResNet to the MNIST dataset." (MNIST is solved; ResNet is overkill; no novel challenge.)

**Example — VALID**: "While ResNet achieves 95% accuracy on natural images, medical ultrasound images exhibit speckle noise and class imbalance that cause ResNet to drop to 68% (Smith et al., 2023). No study has systematically evaluated attention mechanisms specifically adapted for speckle-noise suppression in low-resource ultrasound datasets."

---

### 2. The "I Couldn't Find It" Gap
**Pattern**: "There is no research on [topic]"

**Why it's usually wrong**: In the age of Google Scholar, IEEE Xplore, and ACM Digital Library, "no research exists" almost always means "I didn't search properly."

**Valid only if**: The student can document an exhaustive search and prove the absence.

**Required Documentation**:
- Search queries used (exact strings)
- Databases searched (minimum: Google Scholar, IEEE Xplore, ACM Digital Library, ScienceDirect)
- Date of search
- Number of results reviewed
- Why the top 20 results do NOT address the gap

**Detection Test**: Ask: "Can you show me your search history? If not, this gap is suspicious."

**Example — INVALID**: "There is no research on chatbots for mental health." (False. There are hundreds of papers.)

**Example — VALID**: "After searching IEEE Xplore, ACM, and PubMed using queries ['chatbot' AND 'mental health' AND 'adolescent' AND 'low-resource language'] and ['conversational agent' AND 'youth' AND 'non-English'] (searched 2024-03-15), no peer-reviewed study was found that evaluates chatbot efficacy for adolescent depression screening in Malay-speaking populations, though adult English-speaking studies exist (Jones, 2023; Patel, 2022)."

---

### 3. The Technology Substitution Gap
**Pattern**: "Existing systems use Technology A; I will use Technology B"

**Why it's usually wrong**: Using a newer technology is not research. Research requires explaining WHY the substitution matters and what specific limitation it addresses.

**Valid only if**: Technology B has a specific capability that directly solves a documented limitation of A.

**Detection Test**: Ask: "Is your entire argument 'B is newer/better'? If yes, this is not a research gap."

**Example — INVALID**: "Existing systems use SVM; I will use Random Forest." (So what? Both are standard classifiers.)

**Example — VALID**: "SVM-based intrusion detection systems (Kim, 2022; Lee, 2021) struggle with high-dimensional network traffic features, requiring dimensionality reduction that loses temporal patterns. Random Forest handles high-dimensional data natively and provides feature importance scores, which may eliminate the need for separate feature selection while preserving temporal structures (Chen, 2023). However, no study has compared end-to-end Random Forest pipelines against SVM+PCA baselines for real-time intrusion detection on IoT networks."

---

### 4. The Overgeneralized Gap
**Pattern**: "Existing methods are not accurate enough" / "Current solutions are not good" / "There are many limitations"

**Why it's usually wrong**: Vague criticisms are unscientific and indefensible. "Not good enough" without metrics is meaningless.

**Valid only if**: The gap defines specific metrics, thresholds, and failure modes with evidence.

**Detection Test**: Ask: "Can you cite a specific paper and quote its exact accuracy? Can you define 'good enough' with a number? If not, it's overgeneralized."

**Example — INVALID**: "Existing object detection methods are not accurate enough for autonomous vehicles." (What accuracy? What methods? What vehicle scenarios?)

**Example — VALID**: "YOLOv8 achieves 91.2% mAP on COCO (Redmon, 2023), but drops to 64.3% on the Foggy Cityscapes dataset (Johnson, 2024), failing to meet the 85% threshold required for pedestrian safety in adverse weather (ISO 26262, 2022). Johnson (2024) explicitly notes that 'degradation under fog and rain remains the primary barrier to real-world deployment' (p. 8), but no study has evaluated hybrid sensor fusion (camera + LiDAR) combined with domain adaptation for foggy urban environments."

---

### 5. The Implementation Gap
**Pattern**: "No one has implemented this as an [Android app / web system / dashboard]"

**Why it's usually wrong**: Building a system is an engineering task, not research. Unless the implementation environment introduces novel constraints, this is not a valid gap.

**Valid only if**: The implementation reveals new challenges not addressed by existing theory or algorithms.

**Detection Test**: Ask: "Would a reviewer say 'so what?' If yes, it's not a gap."

**Example — INVALID**: "I will build a web-based dashboard for COVID-19 data visualization." (Many dashboards exist; building another is not research.)

**Example — VALID**: "Real-time federated learning for mobile health monitoring requires edge devices to train models locally and share only gradients, but existing frameworks (McMahan, 2022) assume stable Wi-Fi and device charging. In low-resource settings with intermittent 3G connectivity and battery constraints, no implementation exists that adapts gradient compression and asynchronous aggregation to maintain model convergence (Chen, 2023 identifies this as 'an open systems challenge')."

---

## The 3-Paper Evidence Rule (Mandatory)

For every gap, produce evidence from at least 3 peer-reviewed papers using this chain:

```
GAP CLAIM: [One precise sentence stating exactly what is missing]

EVIDENCE PAPER 1:
  Citation: [Author, Year]
  Source location: [Limitations section / Future Work / Conclusion]
  Exact quote or precise paraphrase: "..."
  → This proves: [Explain how this supports the gap]

EVIDENCE PAPER 2:
  Citation: [Author, Year]
  Source location: [Limitations section / Future Work / Contradictory finding]
  Exact quote or precise paraphrase: "..."
  → This proves: [Explain the limitation or unresolved issue]

EVIDENCE PAPER 3:
  Citation: [Author, Year]
  Source location: [Future Work / Recommendations]
  Exact quote or precise paraphrase: "..."
  → This proves: [Future direction aligns with your gap]

SYNTHESIS:
  The gap [restated] is real because [synthesize the 3 pieces of evidence].
  Together, these papers show that [specific deficiency] is acknowledged
  by multiple researchers but remains unresolved.
```

**Evidence Strength Hierarchy**:
1. **Strongest**: Direct quote from "Limitations" or "Future Work" explicitly naming your gap
2. **Strong**: Contradictory findings between papers (A reports X, B reports Y, both in same context — needs resolution)
3. **Medium**: Paper recommends "further research on [sub-topic that matches your gap]"
4. **Weak**: Paper mentions a general limitation that could relate to your gap (requires extra justification)
5. **Unacceptable**: No paper reference; personal assumption; "I think"; "it seems"

---

## Counter-Evidence Search (Mandatory)

Before finalizing any gap, you MUST prove it hasn't already been addressed.

### Procedure
1. Search your exact gap keywords plus recent years from the last 3 to 5 years up to the current year.
2. Check top 10 results from:
   - Google Scholar
   - IEEE Xplore
   - ACM Digital Library
   - ScienceDirect
3. For each result, ask: "Does this paper fully address my claimed gap?"

### Possible Outcomes
- **Gap fully addressed**: Your gap is invalid. Find a deeper sub-problem or different angle.
- **Gap partially addressed**: Refine your gap to focus on what remains unresolved.
- **Gap not addressed**: Proceed, but document your search methodology.
- **Related but different gap**: Distinguish your gap from the related work clearly.

### Documentation Template
```
Counter-Evidence Search Log
Date: [YYYY-MM-DD]
Searcher: [Name]

Query 1: [exact search string]
Database: [name]
Results checked: [number]
Top result 1: [Author, Year, Title] — Relevance: [addresses/partially addresses/does not address my gap]
Top result 2: [Author, Year, Title] — Relevance: [addresses/partially addresses/does not address my gap]
...

Conclusion: [The gap is / is not / is partially addressed by recent work]
Action: [Proceed / Refine gap / Abandon and find new gap]
```

---

## Gap Strength Assessment

Rate the gap 0-10 on each criterion. Minimum to proceed: 6/10 overall average.

| Criterion | Weak (0-3) | Moderate (4-6) | Strong (7-10) |
|-----------|-----------|----------------|---------------|
| **Evidence** | Assumed; no paper quotes | 1-2 papers mention it | 3+ papers explicitly state it |
| **Recency** | Only old papers (>5 years) | Mix of old and recent | Recent papers (last 3 years) identify it |
| **Specificity** | Vague: "not good enough" | Somewhat specific: "low accuracy" | Precise: "72% F1-score, need 85%" |
| **Actionability** | Unclear how to address | Partially addressable | Clear method and metrics defined |
| **Significance** | Minor improvement | Moderate contribution | Major theoretical/practical advance |
| **Feasibility** | Requires impossible resources | Doable with effort | Achievable within FYP timeline |

**Auto-Fail Conditions (Any one = stop and revise)**:
- [ ] Gap can be addressed by tuning hyperparameters
- [ ] Gap exists because student didn't read enough ("I couldn't find it")
- [ ] Gap is "implementing existing theory in new context" without theoretical novelty
- [ ] Gap uses vague language: "seems," "appears," "I think"
- [ ] Gap is contradicted by a recent paper the student missed
- [ ] Gap is really just "I want to use a different technology"
- [ ] No 3-paper evidence chain provided
- [ ] Counter-evidence search not conducted

---

## Evidence-Based Gap Writing Template

Use this exact structure for problem statements to avoid hallucination:

```
[CONTEXT]
In recent years, [domain] has seen significant development in [specific area].
Researchers have proposed various approaches, including [Method A] (Author, Year)
and [Method B] (Author, Year), which have achieved [specific results].

[EVIDENCE OF LIMITATION 1]
However, [Author, Year] acknowledged that [specific limitation — direct quote
or precise paraphrase from paper's Limitations section]. This is further
supported by [Author, Year], who reported [finding] but noted that
[specific limitation].

[EVIDENCE OF LIMITATION 2]
Additionally, [Author, Year] recommended that "[direct quote from Future Work]",
yet no subsequent study has addressed this recommendation in the context of
[your specific context].

[THE GAP — PRECISELY STATED]
Therefore, [specific gap — one precise sentence] remains unresolved.
Specifically, [more detail on what exactly is missing].

[JUSTIFICATION]
Addressing this gap is important because [specific reason with evidence].
[Author, Year] demonstrated that [consequence of not solving the gap].
Consequently, this study aims to [brief statement of approach].
```

---

## Supervisor Audit Questions

Before submitting, ask yourself these questions that your supervisor WILL ask:

1. "Can you show me the 3 papers that prove this gap exists?" → Produce evidence chain
2. "How do you know this hasn't been done already?" → Show counter-evidence search log
3. "What exactly is the research contribution here?" → Explain theoretical or practical novelty
4. "Couldn't this be solved by just tuning parameters?" → Prove it requires new methods/designs
5. "Why does this gap matter?" → Provide evidence of impact (user needs, financial cost, safety risk)
6. "Is this feasible in one semester?" → Confirm scope matches timeline and resources
7. "Are you sure these papers actually say what you claim?" → Re-read the original papers

**If you cannot confidently answer all 7 questions, your gap is not ready.**

---

## Common Supervisor Rejections and How to Avoid Them

| Supervisor Says | What It Means | How to Avoid |
|---------------|---------------|--------------|
| "Have you read [paper]?" | Your gap is already filled | Do counter-evidence search |
| "That's just an implementation" | No research contribution | Prove novel constraints/challenges |
| "Too broad" | Gap is not specific enough | Define exact metric, scenario, failure mode |
| "So what?" | Gap lacks significance | Connect to real user need or safety impact |
| "That's not researchable" | Cannot be evaluated | Define measurable outcomes and methods |
| "That's already solved" | Technology substitution without novelty | Prove B solves a specific limitation of A |

---

## Final Checklist Before Declaring a Gap "Valid"

- [ ] I have identified 3+ peer-reviewed papers that explicitly mention this gap
- [ ] I can produce direct quotes or precise paraphrases from each paper's Limitations or Future Work section
- [ ] I have conducted a counter-evidence search covering the last 3 to 5 years up to the current year and no paper fully addresses the gap
- [ ] I have checked the original source or marked any unavailable source as unverified
- [ ] The gap is specific (metric, scenario, failure mode — not vague)
- [ ] The gap is more than "using different technology" or "applying to new dataset"
- [ ] The gap requires genuine research, not just implementation or parameter tuning
- [ ] I can explain why the gap matters (user need, safety, cost, efficiency)
- [ ] The gap is feasible within my FYP timeline and resources
- [ ] My Gap Strength Assessment score is ≥ 6/10
- [ ] I can answer all 7 Supervisor Audit Questions confidently
- [ ] I have NOT invented, hallucinated, or assumed any paper references or findings

**Only when ALL items are checked is the gap validated and ready for the proposal.**
