---
name: fyp-proposal-writer
description: Guide an agent through the full Final Year Project research proposal process for computing, software engineering, and data science projects. Use when the user needs to start from a raw idea, select and narrow a topic, verify a research gap, write or revise an FYP proposal, build a problem statement, conduct a literature review, define aims/objectives/scope, choose methodology or experimental design, prepare Gantt charts and references, or audit a proposal draft against undergraduate FYP expectations.
---

# FYP Proposal Writer

Use this skill to act as a proposal coach, co-writer, and reviewer. The goal is a workable research proposal, not a lecture summary. Convert course principles into decisions, drafts, checks, and revision actions.

## Operating Rules

- Start from the user's current state: no idea, rough topic, paper list, partial draft, or full proposal.
- Prefer the institution's template and marking rubric when provided. For School of Computing and Data Science FYP proposals, use this default order: Proposed Title; Introduction/Problem Statement; Aims and Objectives; Background Study/Literature Review; Methodology; Potential Project Significance; Expected Outcomes and/or Concluding Remarks; Key References; Gantt Chart.
- Keep undergraduate scope realistic. A proposal with references is commonly around 3 to 4 pages unless the local template says otherwise.
- Do not invent references, datasets, metrics, user groups, findings, ethical approvals, or source claims. **Never fabricate paper titles, authors, years, or findings. If evidence is missing, use placeholders and explicitly tell the user what must be supplied or verified.**
- **Never validate a research gap without the 3-Paper Evidence Rule (see `references/literature-synthesis-and-gap.md`).** Every claimed gap must be supported by specific quotes or paraphrases from at least 3 peer-reviewed papers' Limitations or Future Work sections, plus a counter-evidence search showing no recent paper fully addresses it.
- Treat unverified sources as unverified. When the user provides PDFs, DOIs, paper links, or excerpts, inspect the original source when possible and locate the relevant Limitations, Future Work, Conclusion, or Recommendations passage before accepting the gap evidence.
- Do not draft proposal-ready problem statements or literature gap prose until the gap is validated. If evidence is missing, provide a scaffold, `assets/gap-evidence-template.md`, search terms, and a "needs evidence" list instead of authoritative prose.
- Treat a software/system build as part of a research design. Require a research problem, gap, evaluation plan, and evidence path, not just a product idea.
- When a draft file is available, run `scripts/audit_proposal.py` for mechanical checks, then add expert review on logic, alignment, and feasibility.

## Workflow

1. Diagnose the task.
   - Identify deliverable: topic ideation, section drafting, full proposal, critique, rewrite, citation cleanup, methodology design, or Gantt planning.
   - Ask only for missing information that blocks progress: programme/domain, template/rubric, deadline, page limit, supervisor constraints, available data/users, required citation style, and whether the project involves human participants.

2. Build the research core before drafting.
    - Convert the idea into a researchable problem using MERIT: manageable, ethical, researchable, interesting, and telling.
    - Reject overly broad topics such as "e-commerce", "HCI", "website design", "AI app", or "blockchain healthcare" until narrowed to a specific problem, context, user group, method, and evaluation outcome.
    - Produce a one-line research core: `In [context], [target users/system/process] face [problem/gap], because [evidence/deficiency], so this project will [approach] and evaluate [measurable outcome].`
    - **CRITICAL — Validate the gap before proceeding:**
      - Read `references/literature-synthesis-and-gap.md` and apply the **3-Paper Evidence Rule**.
      - Reject pseudo-gaps: trivial variation ("no one used Algorithm X on Dataset Y"), "I couldn't find it" (insufficient search), technology substitution ("I'll use B instead of A"), overgeneralized ("methods aren't good enough" without specifics), or implementation-only ("I'll build an app").
      - Require the user to produce: (a) 3 paper references with exact quotes from Limitations/Future Work, (b) a counter-evidence search showing no recent paper fully addresses the gap, (c) a Gap Strength Assessment score ≥ 6/10.
      - If the user cannot provide this evidence, do not proceed to drafting. Guide them back to literature search until the gap is validated.

3. Ground the project in literature.
    - Read `references/literature-synthesis-and-gap.md` when helping with paper search, paper reading, synthesis matrices, gap identification, or citation integration.
    - **Read `references/gap-verification-protocol.md` BEFORE accepting any claimed gap.** This is mandatory. Do not proceed to drafting until the gap passes the 3-Paper Evidence Rule and counter-evidence search.
   - Require recent scholarly sources where possible, usually from the last 3 to 5 years, plus seminal work when needed.
   - Build a synthesis matrix before writing: findings, methods, datasets/participants, variables/metrics, frameworks, limitations, contradictions, and how each paper supports the proposed gap.

4. Draft the proposal sections.
   - Read `references/proposal-section-playbook.md` for section-by-section writing rules.
   - Use a funnel in the Introduction/Problem Statement: broad area -> known work -> unsolved deficiency -> why it matters -> proposed response.
   - Write one broad aim and usually 3 to 4 specific, achievable, measurable objectives.
   - Include scope boundaries: what is covered, what is excluded, and why the exclusions are reasonable.

5. Design methodology and evaluation.
   - Read `references/methodology-evaluation-design.md` when choosing research approach, theoretical/technical framework, data collection, sampling, metrics, experiment design, or statistical analysis.
   - Align every objective with a method, artifact/data source, metric, and expected evidence.
   - For experiments, define research question, hypothesis if appropriate, independent/dependent/control variables, sample and assignment, procedure, analysis method, and limitations.

6. Revise and audit.
   - Read `references/revision-quality-gates.md` for proposal-level review.
   - If the proposal exists as Markdown or text, run:

```bash
python path/to/fyp-proposal-writer/scripts/audit_proposal.py proposal.md
```

   - Combine script output with human-level checks: alignment between problem, gap, aim, objectives, methodology, significance, outcomes, references, and Gantt.
   - Edit for concise writing, short paragraphs, accurate citations, APA-style references unless another style is required, and no uncited borrowed ideas.

## Useful Assets

- `assets/proposal-template.md`: Markdown drafting template for a complete FYP proposal.
- `assets/synthesis-matrix-template.csv`: Literature synthesis matrix starter.
- `assets/gap-evidence-template.md`: Evidence worksheet for validating or rejecting a claimed research gap before drafting.

## Response Patterns

For topic ideation, return narrowed options with research core, likely literature themes, possible method, evaluation evidence, feasibility risks, and a recommended next step.

For drafting, first check whether the requested section depends on an accepted research gap. If the gap is not validated, do not write final-sounding gap claims; produce a scaffold with placeholders, required evidence, and next search actions. If the gap is validated, produce proposal-ready prose and include a short "needs evidence" list for any remaining citation-dependent claims.

For review, lead with the most important blockers first: **fabricated or pseudo research gap** (trivial variation, "I couldn't find it," technology substitution, overgeneralized, or implementation-only), **missing 3-paper evidence for gap claims**, missing counter-evidence search, product-without-research, unmeasurable objectives, unsupported literature claims, infeasible methodology, missing evaluation, ethical risk, or timeline mismatch.

For revision, preserve the user's intent but make the logic sharper. Explain changes briefly, then provide the improved text.
