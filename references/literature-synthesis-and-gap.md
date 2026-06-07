# Literature Synthesis and Gap Workflow

Use this reference when helping the user find, read, organise, or write literature for an FYP proposal.

For final acceptance or rejection of a claimed gap, use `gap-verification-protocol.md` as the authority. Use `assets/gap-evidence-template.md` to collect the evidence chain, source checks, counter-evidence search, score, and final verdict before drafting final gap prose.

## Search Strategy

1. Start from the narrowed research core.
2. Break it into keyword groups:
   - Problem/domain terms.
   - Target user, dataset, process, or context.
   - Method, technology, theory, algorithm, framework, or architecture.
   - Outcome or metric terms.
3. Combine keywords with search operators:
   - `AND` to require both concepts.
   - `OR` for synonyms.
   - Quotation marks for exact phrases.
   - "cited by" and reference chaining for important papers.
4. Collect 5 to 10 strong articles early, then expand if the topic demands it.

Preferred source types:
- Peer-reviewed journal and conference papers.
- Trusted scholarly databases such as IEEE Xplore, SpringerLink, ScienceDirect, Wiley, Taylor and Francis, ACM Digital Library, Scopus, or Web of Science.
- Books for broad understanding, not as the main literature review evidence.
- Web pages only when author/organisation and date are clear and the source is appropriate.

Source caution:
- Verify papers from weak or questionable venues before relying on them.
- Be careful with sources from Hindawi, Frontiers, MDPI, EuroJournals, Academic Journals, Common Ground Publishing, and African World Press. Do not automatically reject every paper, but require stronger verification through Scopus, Web of Science, venue reputation, citations, and content quality.
- Do not cite anonymous or undated web pages for research claims.
- Do not trust citation details or limitation claims from memory, summaries, or user paraphrases. When a PDF, DOI, paper link, or excerpt is available, inspect the original source and record the exact section used as evidence. If the original cannot be checked, mark the evidence as unverified and do not validate the gap.

## Reading Procedure

Use scanning, skimming, then reflective reading.

Scan for:
- Research problem.
- Research questions or aim.
- Methodology.
- Dataset, sample, participants, or setting.
- Variables, metrics, instruments, and evaluation.
- Findings.
- Limitations, future work, contradictions, and recommendations.

Skim:
- Abstract, introduction, conclusion, limitation/future work, and methods.
- Tables and figures that compare approaches or report results.

Reflectively read selected papers:
- What did the study really do that is different?
- Are assumptions realistic?
- Are data, sample, and metrics suitable?
- What strengths and weaknesses matter for the user's project?
- Does the paper agree, disagree, complement, or extend other work?

## Synthesis Matrix

Create or request a matrix before writing the literature review. Use `assets/synthesis-matrix-template.csv` when useful.

Recommended columns:
- Citation.
- Year.
- Context/domain.
- Problem addressed.
- Theory/framework/model.
- Method/algorithm/system.
- Dataset/sample/participants.
- Variables or metrics.
- Key findings.
- Limitations/future work.
- Connection to proposed project.
- Gap signal.

How to use it:
- Group papers by theme, method, theory, or chronology.
- Identify connections: agreed academic opinions.
- Identify contradictions: differing results, methods, or interpretations.
- Identify gaps: missing context, weak evaluation, small samples, untested variables, limited datasets, scalability limits, usability gaps, fairness/privacy issues, latency/performance bottlenecks, or lack of local evidence.

## Gap Identification

A useful FYP gap is specific, feasible, and connected to evidence.

### Gap Types

- Evidence gap: little empirical testing in the target context.
- Method gap: current methods are not compared, optimised, or adapted.
- Evaluation gap: prior work lacks usability, accuracy, latency, throughput, robustness, error, or user outcome evaluation.
- Dataset/sample gap: limited datasets, small samples, missing population, or no local context.
- System gap: existing systems solve one part but leave integration, scalability, reliability, privacy, or accessibility unresolved.
- Theory/framework gap: a framework has not been applied or compared in the chosen context.
- Contradiction gap: prior studies report inconsistent findings.

### The 5 Types of PSEUDO-GAPS (Gap Hallucinations)

These are the most common ways students invent gaps that supervisors immediately reject:

1. **The Trivial Variation Gap**: "No one has applied [Algorithm X] to [Dataset Y]"
   - ❌ This is usually NOT a gap unless you can explain WHY applying X to Y is non-trivial
   - ✅ Valid only if: Different domain characteristics fundamentally change the problem (e.g., medical images have different noise patterns than natural images)
   - **Test**: If you can explain the gap in one sentence and it sounds like "just swap X for Y," it's probably trivial

2. **The "I Couldn't Find It" Gap**: "There is no research on [topic]"
   - ❌ This means you didn't search properly, not that no research exists
   - ✅ Valid only if: After exhaustive search (IEEE, ACM, ScienceDirect, Scopus, Google Scholar first 5 pages), you can document your search query, date, and results
   - **Test**: Can you show your search history? If not, this gap is suspicious

3. **The Technology Substitution Gap**: "Existing systems use Technology A; I will use Technology B"
   - ❌ Swapping technologies is not research unless B solves a specific limitation of A
   - ✅ Valid only if: You prove A has a specific limitation (with evidence) that B uniquely addresses
   - **Test**: If your entire argument is "B is newer/better," this is not a research gap

4. **The Overgeneralized Gap**: "Existing methods are not accurate enough"
   - ❌ Too vague. What is "accurate enough"? For what specific scenario?
   - ✅ Valid only if: You define specific accuracy thresholds and demonstrate where current methods systematically fail (e.g., "Current methods achieve 72% F1-score on imbalanced datasets, but 85% is needed for clinical deployment")
   - **Test**: Can you cite a specific paper and quote its exact accuracy? If not, it's overgeneralized

5. **The Implementation Gap**: "No one has implemented this as an Android app"
   - ❌ Implementation alone is not research unless the implementation environment introduces novel constraints
   - ✅ Valid only if: The implementation reveals new challenges not addressed by theory (e.g., "Real-time processing on mobile requires latency <50ms, but existing algorithms require 200ms on desktop GPUs")
   - **Test**: Would a reviewer say "so what?" If yes, it's not a gap

### The 3-Paper Evidence Rule (Mandatory)

For every gap you claim, you MUST provide evidence from at least 3 peer-reviewed papers:

**Evidence Chain Template:**
```
[GAP CLAIM]: [Specific, precise statement of what is missing]
    ↓
[Paper 1 - Author, Year]: In the Limitations/Future Work section, states: 
    "[direct quote or precise paraphrase]"
    → This proves: [explain how this supports the gap]
    ↓
[Paper 2 - Author, Year]: Reports [finding] but notes:
    "[direct quote or precise paraphrase]"
    → This proves: [explain the limitation or unresolved issue]
    ↓
[Paper 3 - Author, Year]: Recommends:
    "[direct quote or precise paraphrase]"
    → This proves: [future direction aligns with your gap]
    ↓
[CONCLUSION]: The gap [your gap] is real because [synthesis of evidence]
```

**Acceptable Evidence Sources (in order of strength):**
1. **Strong**: Direct quote from paper's "Limitations" or "Future Work" section
2. **Strong**: Contradictory results between two papers (Paper A achieves X, Paper B achieves Y, both in same context — contradiction needs resolution)
3. **Medium**: Paper explicitly states "further research is needed on [specific sub-topic]"
4. **Medium**: Paper reports a limitation that directly maps to your gap
5. **Weak**: Paper mentions a general limitation that could relate to your gap (needs extra justification)

**Unacceptable Evidence:**
- "I think there is a gap"
- "It seems like no one has done this"
- "This is an interesting area"
- "The technology is new, so there must be gaps"
- Any claim without a specific paper reference

### Counter-Evidence Search (Mandatory)

Before finalizing a gap, you MUST search for evidence that the gap has ALREADY been addressed:

**Procedure:**
1. Search for your exact gap keywords plus recent years from the last 3 to 5 years up to the current year.
2. Check top 10 results from: Google Scholar, IEEE Xplore, ACM Digital Library
3. If you find a paper that addresses your exact gap:
   - **Option A**: Your gap is already filled. Find a deeper sub-problem.
   - **Option B**: The paper partially addresses it. Your gap is now "[specific aspect] remains unresolved despite [recent paper]"
   - **Option C**: The paper has limitations that create a new gap
4. Document your counter-evidence search: date, queries, results, conclusion

**Why this matters:** Nothing destroys credibility faster than a supervisor saying "Have you read [recent paper]? It solves exactly what you claim is a gap."

### Gap Strength Assessment

Score each gap 0-10 on these criteria. Minimum threshold to proceed: 6/10 overall.

| Criterion | Weak (0-3) | Moderate (4-6) | Strong (7-10) |
|-----------|-----------|----------------|---------------|
| **Evidence** | Assumed, no direct quotes | 1-2 papers mention it | 3+ papers explicitly state it |
| **Recency** | Only old papers (>5 years) | Mix of old and recent | Recent papers (last 3 years) identify it |
| **Specificity** | Vague ("not good enough") | Somewhat specific | Precisely defined (metric, scenario, failure mode) |
| **Actionability** | Unclear how to address it | Partially addressable | Clear research path with defined method |
| **Significance** | Minor improvement | Moderate contribution | Major theoretical or practical advance |
| **Feasibility** | Requires impossible resources | Doable with effort | Achievable within FYP timeline |

**Red Flags — Auto-Reject by Supervisors:**
- The gap can be addressed by simply tuning hyperparameters
- The gap exists because the student didn't read enough papers
- The gap is "implementing existing theory in a new context" without theoretical novelty
- The gap statement uses words like "seems," "appears," "I think" instead of "evidence shows"
- The gap is contradicted by a paper the student "missed"
- The gap is really just "I want to use a different technology"

### Avoid Weak Gaps

- "No one has built this exact app" without explaining why the absence matters.
- "Technology X is popular" without a problem.
- "There are many limitations" without naming one limitation and evidence.
- "More research is needed" without scope, method, and outcome.
- "I will combine A and B" without explaining why the combination solves a specific gap.
- "Existing methods are not good" without defining "good" and providing evidence.
- "This has not been studied in Malaysia" unless you can prove the local context creates a genuinely different problem.

## Literature Review Writing

Write synthesis, not a list.

Recommended paragraph pattern:
1. Topic sentence naming the theme or debate.
2. Evidence from two or more studies.
3. Compare methods, metrics, contexts, or findings.
4. Explain limitation, contradiction, or unresolved issue.
5. Link back to the user's proposed project.

Citation integration:
- Cite every borrowed idea, finding, method, or definition.
- Use direct quotations rarely; paraphrase with citation.
- APA in-text basics: `Author (Year)` or `(Author, Year)`.
- For multiple authors, use the required APA format for the edition/style the institution expects; when unsure, verify.

Quality checks:
- The literature review is directed at the project topic.
- It avoids textbook background and broad concept explanation.
- It shows critical reading, not only summary.
- It has a "golden thread" leading to the problem statement and methodology.
- Every accepted gap claim has a completed evidence worksheet or equivalent evidence chain, counter-evidence search log, and verification status.
