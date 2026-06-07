#!/usr/bin/env python3
"""Heuristic audit for FYP proposal drafts in Markdown or plain text."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Iterable


SECTION_PATTERNS = {
    "title": r"(proposed\s+title|^#\s+.+)",
    "introduction_problem": r"(introduction|problem\s+statement)",
    "aim_objectives": r"(aims?\s+and\s+objectives|objectives)",
    "literature": r"(background\s+study|literature\s+review|related\s+work)",
    "methodology": r"(methodology|research\s+design|method)",
    "significance": r"(significance|contribution|importance)",
    "outcomes": r"(expected\s+outcomes?|concluding\s+remarks?|deliverables)",
    "references": r"(references|bibliography)",
    "gantt": r"(gantt|timeline|work\s+schedule|project\s+schedule)",
}

GAP_TERMS = [
    "gap",
    "however",
    "although",
    "limited",
    "limitation",
    "unresolved",
    "unclear",
    "insufficient",
    "contradict",
    "future work",
    "remains",
    "not been",
    "lack",
    "no research",
    "no study",
    "no one has",
    "not enough",
]

PLACEHOLDER_RE = re.compile(
    r"\[(?:citation needed|source needed|verify|todo|tbd|author,?\s*year|paper\s*\d+|quote needed)[^\]]*\]"
    r"|Author\s*,\s*Year"
    r"|Author\s+et\s+al\.\s*\(Year\)",
    re.IGNORECASE,
)

PSEUDO_GAP_PATTERNS = [
    (
        "high",
        "High-risk 'I could not find it' gap wording detected.",
        re.compile(r"\b(?:there\s+(?:is|are)\s+)?(no|little|limited)\s+(research|study|studies|paper|papers|work)\s+(exists?|on|about|has|have)\b", re.IGNORECASE),
        "This can be valid only with documented search queries, databases, dates, and reviewed results.",
    ),
    (
        "high",
        "Possible trivial variation gap detected.",
        re.compile(r"\b(no\s+(one|study|paper|research)\s+has\s+)?(applied|used|tested)\s+[\w\-/+ ]+\s+(to|on)\s+[\w\-/+ ]+\b", re.IGNORECASE),
        "Check whether this is merely applying Algorithm X to Dataset/Context Y without a non-trivial domain reason.",
    ),
    (
        "high",
        "Possible technology substitution gap detected.",
        re.compile(r"\b(existing|current|previous)\s+[\w\-/+ ]+\s+use[s]?\s+[\w\-/+ ]+\s*(?:but|however|whereas|while)\s+(this|the)\s+(study|project|research)\s+(will|uses?|proposes?)\s+[\w\-/+ ]+\b", re.IGNORECASE),
        "Replacing Technology A with Technology B is not a research gap unless B addresses a documented limitation of A.",
    ),
    (
        "medium",
        "Possible implementation-only gap detected.",
        re.compile(r"\b(no\s+(one|study|paper|research)\s+has\s+)?(built|developed|implemented|created)\s+(a|an|the)?\s*(app|application|website|web\s+system|dashboard|mobile\s+app|system)\b", re.IGNORECASE),
        "Building an app or system is not enough; require a research problem, novel constraint, and evaluation evidence.",
    ),
    (
        "medium",
        "Possible overgeneralized gap detected.",
        re.compile(r"\b(not\s+(accurate|good|effective|efficient)\s+enough|many\s+limitations|poor\s+performance|low\s+accuracy)\b", re.IGNORECASE),
        "Require specific metrics, threshold, scenario, and source evidence.",
    ),
]

OBJECTIVE_VERBS = [
    "identify",
    "analyse",
    "analyze",
    "construct",
    "create",
    "integrate",
    "develop",
    "design",
    "test",
    "evaluate",
    "measure",
    "validate",
    "compare",
    "implement",
]

CITATION_RE = re.compile(
    r"\([A-Z][A-Za-z'\-]+(?:\s+et\s+al\.)?(?:\s*(?:,|and|&)\s*[A-Z][A-Za-z'\-]+)*,\s*(?:19|20)\d{2}\)"
    r"|[A-Z][A-Za-z'\-]+(?:\s+et\s+al\.)?\s*\((?:19|20)\d{2}\)"
    r"|\[\d+\]"
)

YEAR_RE = re.compile(r"\b(19|20)\d{2}\b")


def normalise(text: str) -> str:
    return text.replace("\r\n", "\n").replace("\r", "\n")


def split_paragraphs(text: str) -> list[str]:
    return [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip()]


def split_sentences(text: str) -> list[str]:
    chunks = re.split(r"(?<=[.!?])\s+", re.sub(r"\s+", " ", text.strip()))
    return [c.strip() for c in chunks if c.strip()]


def count_words(text: str) -> int:
    return len(re.findall(r"\b[\w'-]+\b", text))


def find_section_presence(text: str) -> dict[str, bool]:
    lower = text.lower()
    return {
        name: bool(re.search(pattern, lower, flags=re.MULTILINE | re.IGNORECASE))
        for name, pattern in SECTION_PATTERNS.items()
    }


def extract_objective_lines(text: str) -> list[str]:
    lines = []
    in_objectives = False
    for raw in text.splitlines():
        line = raw.strip()
        low = line.lower()
        if re.search(r"aims?\s+and\s+objectives|objectives", low):
            in_objectives = True
            continue
        if in_objectives and re.match(r"^#{1,6}\s+", line):
            break
        if in_objectives and re.match(r"^(\d+[\.)]|[-*])\s+", line):
            lines.append(re.sub(r"^(\d+[\.)]|[-*])\s+", "", line).strip())
    if not lines:
        lines = re.findall(r"\bTo\s+(?:%s)\b[^.\n]*(?:\.|$)" % "|".join(OBJECTIVE_VERBS), text, re.IGNORECASE)
    return lines


def reference_section(text: str) -> str:
    match = re.search(r"(?ims)^#{1,6}\s*(key\s+references|references|bibliography)\b.*$", text)
    if not match:
        match = re.search(r"(?im)^\s*(key\s+references|references|bibliography)\s*$", text)
    return text[match.start() :] if match else ""


def issue(severity: str, message: str, detail: str | None = None) -> dict[str, str]:
    item = {"severity": severity, "message": message}
    if detail:
        item["detail"] = detail
    return item


def first_match_snippet(pattern: re.Pattern[str], text: str, max_len: int = 180) -> str | None:
    match = pattern.search(text)
    if not match:
        return None
    snippet = re.sub(r"\s+", " ", text[match.start() : match.end()]).strip()
    return snippet[:max_len]


def audit(text: str) -> dict[str, object]:
    text = normalise(text)
    lower = text.lower()
    paragraphs = split_paragraphs(text)
    sentences = split_sentences(text)
    sections = find_section_presence(text)
    objectives = extract_objective_lines(text)
    citations = CITATION_RE.findall(text)
    years = [int(m.group(0)) for m in YEAR_RE.finditer(text)]
    ref_text = reference_section(text)

    issues: list[dict[str, str]] = []

    missing = [name for name, present in sections.items() if not present]
    if missing:
        issues.append(issue("high", "Missing or hard-to-detect proposal sections.", ", ".join(missing)))

    if not any(term in lower for term in GAP_TERMS):
        issues.append(issue("high", "No clear research gap signal detected.", "Add a specific limitation, contradiction, deficiency, or unresolved issue from literature."))
    else:
        for severity, message, pattern, detail in PSEUDO_GAP_PATTERNS:
            snippet = first_match_snippet(pattern, text)
            if snippet:
                issues.append(issue(severity, message, f"{detail} Matched text: {snippet}"))

        has_three_paper_marker = bool(re.search(r"(?is)(3-paper|three-paper|paper\s*1|evidence\s+paper\s*1).{0,120}(paper\s*2|evidence\s+paper\s*2).{0,120}(paper\s*3|evidence\s+paper\s*3)", text))
        limitation_hits = len(re.findall(r"(?i)\b(limitations?|future work|recommendations?|conclusion)\b", text))
        if not has_three_paper_marker and limitation_hits < 3:
            issues.append(issue("high", "No explicit 3-paper gap evidence chain detected.", "A valid gap needs evidence from 3 peer-reviewed papers, preferably Limitations/Future Work sections."))

        if not re.search(r"(?i)\b(counter[- ]evidence|already addressed|recent papers?|search log|results checked|database)\b", text):
            issues.append(issue("high", "No counter-evidence search marker detected.", "Document recent searches showing no paper already fully addresses the claimed gap."))

        if not re.search(r"(?i)\b(original checked|doi|publisher|proceedings|pdf|source location|page\s+\d+|limitations section|future work section)\b", text):
            issues.append(issue("medium", "No original-source verification marker detected.", "If the gap depends on paper limitations or future work, record the original source location or mark it unverified."))

    placeholders = PLACEHOLDER_RE.findall(text)
    if placeholders:
        issues.append(issue("medium", "Placeholder citation or verification text detected.", f"Resolve placeholders before final submission. Detected {len(placeholders)} placeholder-like item(s)."))

    if len(objectives) < 3:
        issues.append(issue("high", "Too few measurable objectives detected.", f"Detected {len(objectives)} objective-like lines; most FYP proposals need 3 to 4."))
    elif len(objectives) > 4:
        issues.append(issue("medium", "Many objectives detected.", f"Detected {len(objectives)} objective-like lines; check feasibility and remove overlap."))

    weak_objectives = [
        obj for obj in objectives
        if not re.match(r"(?i)^to\s+(%s)\b" % "|".join(OBJECTIVE_VERBS), obj.strip())
    ]
    if weak_objectives:
        issues.append(issue("medium", "Some objectives may not start with measurable action verbs.", "; ".join(weak_objectives[:3])))

    if len(citations) < 5:
        issues.append(issue("medium", "Few in-text citations detected.", f"Detected {len(citations)} citation-like items. Literature, problem, and methodology claims need citations."))

    if ref_text and len(YEAR_RE.findall(ref_text)) < 5:
        issues.append(issue("medium", "Reference list looks short or incomplete.", "A proposal normally needs several current scholarly sources plus any seminal sources."))
    elif not ref_text:
        issues.append(issue("high", "No reference section detected.", "Add key references in APA or the required institutional style."))

    long_sentences = [s for s in sentences if count_words(s) > 35]
    if long_sentences:
        issues.append(issue("low", "Long sentences detected.", f"{len(long_sentences)} sentence(s) exceed 35 words. Shorten for readability."))

    long_paragraphs = [p for p in paragraphs if count_words(p) > 180]
    if long_paragraphs:
        issues.append(issue("low", "Long paragraphs detected.", f"{len(long_paragraphs)} paragraph(s) exceed 180 words. Split or focus them."))

    if "gantt" not in lower and "timeline" not in lower and "work schedule" not in lower:
        issues.append(issue("medium", "No Gantt chart or timeline detected.", "Include activities, dependencies, timeline, and outputs."))

    if any(term in lower for term in ["survey", "interview", "participants", "students", "users"]) and not any(
        term in lower for term in ["consent", "privacy", "confidential", "ethic"]
    ):
        issues.append(issue("medium", "Human-participant language detected without ethics/privacy language.", "Address consent, privacy, confidentiality, and approval requirements."))

    recent_years = [year for year in years if year >= 2021]
    stale_note = None
    if years and len(recent_years) < max(2, len(set(years)) // 3):
        stale_note = "Few recent years detected. Check whether most sources should be from the last 3 to 5 years."

    return {
        "word_count": count_words(text),
        "section_presence": sections,
        "objective_count": len(objectives),
        "citation_count": len(citations),
        "year_count": len(years),
        "recent_year_count_2021_plus": len(recent_years),
        "notes": [stale_note] if stale_note else [],
        "issues": issues,
    }


def format_report(result: dict[str, object]) -> str:
    lines = []
    lines.append("FYP proposal audit")
    lines.append("==================")
    lines.append(f"Word count: {result['word_count']}")
    lines.append(f"Objective-like lines: {result['objective_count']}")
    lines.append(f"In-text citation-like items: {result['citation_count']}")
    lines.append("")
    lines.append("Section presence:")
    sections = result["section_presence"]
    assert isinstance(sections, dict)
    for name, present in sections.items():
        mark = "OK" if present else "MISSING"
        lines.append(f"- {name}: {mark}")
    notes = result.get("notes") or []
    if notes:
        lines.append("")
        lines.append("Notes:")
        for note in notes:
            lines.append(f"- {note}")
    issues = result["issues"]
    assert isinstance(issues, list)
    lines.append("")
    if issues:
        lines.append("Issues:")
        for item in issues:
            assert isinstance(item, dict)
            detail = f" ({item['detail']})" if "detail" in item else ""
            lines.append(f"- [{item['severity']}] {item['message']}{detail}")
    else:
        lines.append("No major mechanical issues detected. Still perform expert review for logic, evidence, and feasibility.")
    return "\n".join(lines)


def main(argv: Iterable[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Audit an FYP proposal draft.")
    parser.add_argument("proposal", type=Path, help="Path to a Markdown or plain text proposal draft.")
    parser.add_argument("--json", action="store_true", help="Output machine-readable JSON.")
    args = parser.parse_args(list(argv) if argv is not None else None)

    if not args.proposal.exists():
        print(f"File not found: {args.proposal}", file=sys.stderr)
        return 2

    text = args.proposal.read_text(encoding="utf-8", errors="replace")
    result = audit(text)
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(format_report(result))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
