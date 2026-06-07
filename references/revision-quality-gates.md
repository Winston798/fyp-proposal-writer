# Revision Quality Gates

Use this reference when reviewing or revising an FYP proposal draft.

## Review Order

1. Research identity:
   - Is this a research project, not only a build?
   - Is the research problem real, important, and specific?
   - Does the proposal say what will be proposed, why it matters, and how it will proceed?

2. Alignment:
   - Title matches problem, method, and context.
   - Problem statement leads to the aim.
   - Objectives achieve the aim.
   - Methodology can execute the objectives.
   - Expected outcomes prove the objectives.
   - Gantt timeline matches the methodology.

3. Evidence:
   - Background claims are cited.
   - Literature review identifies connection, contradiction, and gap.
   - Sources are scholarly and current enough.
   - Citations and references are complete and consistent.

4. Feasibility:
   - Time, data, tools, skills, sample access, and ethics are realistic.
   - Scope says what is excluded.
   - The method does not require unavailable users, proprietary data, or unapproved collection.

5. Method quality:
   - Research approach is named and justified.
   - Framework is relevant and used.
   - Data collection and analysis are specific.
   - Evaluation metrics match the research question.
   - Experiments identify variables, conditions, sample/assignment, and analysis.

6. Writing quality:
   - Sentences are short enough to read.
   - Paragraphs are not overloaded.
   - Tone is formal but clear.
   - No vague, informal, long-winded, or unsupported claims.
   - No accidental plagiarism.

## High-Priority Blockers

Flag these first:
- **No identifiable research gap, or the gap is a pseudo-gap (trivial variation, "I couldn't find it," technology substitution, overgeneralized, implementation-only).**
- **Gap is not supported by evidence from at least 3 papers with specific quotes from Limitations/Future Work sections.**
- **Counter-evidence search not conducted — a recent paper may already address the claimed gap.**
- Topic is too broad.
- Proposal is only a system description.
- Objectives are not measurable.
- Methodology is a list of tools without rationale.
- No evaluation plan.
- Literature review is a source-by-source summary.
- Claims are uncited.
- References are weak, outdated, incomplete, or fabricated.
- **References are invented or hallucinated (NEVER invent paper titles, authors, or findings).**
- Human participant/data privacy issues are ignored.
- Gantt chart leaves no time for evaluation, writing, or revision.

## Gap Verification Audit

Before approving any problem statement, verify:

1. **Evidence Audit**:
   - Can the student produce 3 paper references that explicitly mention this gap?
   - Are the quotes/paraphrases accurate and from the papers' Limitations or Future Work sections?
   - Has the original PDF, DOI page, publisher page, or proceedings page been checked where available?
   - Are any unverified sources clearly marked as unverified instead of accepted as proof?
   - Do the 3 papers collectively build a coherent case for the gap?

2. **Counter-Evidence Audit**:
   - Has the student searched for recent papers from the last 3 to 5 years up to the current year that might address this gap?
   - Can the student explain why their gap is still valid despite any related recent work?

3. **Specificity Audit**:
   - Is the gap stated in precise terms (specific metric, specific scenario, specific failure mode)?
   - Can the gap be tested or addressed through the proposed methodology?

4. **Novelty Audit**:
   - Is the gap more than "using Technology B instead of Technology A"?
   - Does addressing the gap require genuine research, not just implementation or parameter tuning?

5. **Feasibility Audit**:
   - Can the gap be meaningfully addressed within the FYP timeline?
   - Are the required data, tools, and skills accessible?

**If any audit fails, STOP. The gap must be revised or replaced before proceeding.**

## Mechanical Audit

When the draft is Markdown or plain text, run:

```bash
python scripts/audit_proposal.py proposal.md
```

Use script findings as prompts, not final judgement. The script checks headings, citations, objective count, long sentences, long paragraphs, gap language, references, and Gantt mentions.

## Revision Moves

Problem statement:
- Add the missing gap sentence.
- Replace broad background with evidence-backed problem context.
- Add consequence and audience.

Literature review:
- Group by themes or methods.
- Add comparison language: agrees, extends, contradicts, improves, lacks, evaluates, benchmarks.
- End each subsection by linking to the proposed project.

Objectives:
- Split vague objectives into measurable actions.
- Remove objectives that cannot be completed or evaluated.
- Add a test/evaluation objective when missing.

Methodology:
- Add an alignment table from objectives to methods.
- Define dataset, sample, instruments, metrics, analysis, and tools.
- Justify method choices using literature or project constraints.

Significance:
- Tie benefits to named audiences.
- Replace inflated claims with concrete contribution.

Expected outcomes:
- State artifact plus evaluation evidence.
- Avoid promising guaranteed positive results.

References:
- Add in-text citations where ideas are borrowed.
- Convert references to APA unless another style is required.
- Verify every citation appears in the reference list and every reference is cited.
