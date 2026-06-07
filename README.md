# FYP Proposal Writer

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Skill Framework](https://img.shields.io/badge/Framework-Codex%20Skills-blue)](https://github.com/codex)

> An AI-powered skill framework for guiding Final Year Project (FYP) research proposal writing in computing, software engineering, and data science.

## Overview

**FYP Proposal Writer** is a structured skill designed to act as a proposal coach, co-writer, and reviewer. It transforms the FYP proposal writing process from an overwhelming task into a systematic, evidence-based workflow.

Whether you're starting from a raw idea, refining a topic, conducting literature reviews, or polishing your final draft, this skill provides:

- **Structured workflows** for every stage of proposal development
- **Evidence-based validation** protocols (3-Paper Evidence Rule)
- **Academic rigor** without sacrificing undergraduate feasibility
- **Automated auditing** tools for mechanical checks

## Features

### Core Capabilities

- **Topic Ideation & Narrowing**: Convert broad interests into researchable problems using the MERIT framework (Manageable, Ethical, Researchable, Interesting, Telling)
- **Literature Synthesis**: Build evidence matrices and validate research gaps with peer-reviewed sources
- **Proposal Drafting**: Section-by-section guidance following standard academic templates
- **Methodology Design**: Align objectives with methods, metrics, and evaluation plans
- **Quality Assurance**: Automated auditing plus expert-level review checklists

### Built-in Safeguards

- **Anti-fabrication Protocol**: Never invents references, datasets, or findings
- **3-Paper Evidence Rule**: Every claimed research gap requires evidence from ≥3 peer-reviewed papers
- **Gap Verification**: Structured validation before any drafting begins
- **Scope Realism**: Keeps proposals achievable within undergraduate constraints

## Repository Structure

```
fyp-proposal-writer/
├── SKILL.md                           # Main skill definition and workflow
├── agents/
│   └── openai.yaml                    # Agent configuration
├── assets/
│   ├── gap-evidence-template.md       # Research gap validation worksheet
│   ├── proposal-template.md           # Markdown proposal drafting template
│   └── synthesis-matrix-template.csv  # Literature synthesis matrix
├── references/
│   ├── gap-verification-protocol.md   # Gap validation rules and criteria
│   ├── literature-synthesis-and-gap.md # Literature review methodology
│   ├── methodology-evaluation-design.md # Research design guidelines
│   ├── proposal-section-playbook.md   # Section-by-section writing guide
│   └── revision-quality-gates.md    # Review and revision checklists
└── scripts/
    └── audit_proposal.py              # Automated proposal auditing tool
```

## Tech Stack

| Component | Technology | Purpose |
|-----------|------------|---------|
| Skill Framework | Codex Skills | AI agent orchestration |
| Agent Config | YAML | LLM behavior specification |
| Templates | Markdown | Human-readable document templates |
| Data | CSV | Structured literature matrices |
| Automation | Python 3.8+ | Proposal auditing and validation |

## Installation

### Prerequisites

- Python 3.8 or higher
- Git

### Setup

1. Clone the repository:
```bash
git clone https://github.com/Winston798/fyp-proposal-writer.git
cd fyp-proposal-writer
```

2. (Optional) Set up Python environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. The skill is ready to use. Integrate it with your Codex-compatible AI agent framework.

## Usage

### Quick Start

1. **Topic Exploration**: Start with your rough idea. The skill will help narrow it using the MERIT criteria.

2. **Gap Validation**: Before writing, use `assets/gap-evidence-template.md` to collect evidence from at least 3 papers.

3. **Literature Synthesis**: Fill out `assets/synthesis-matrix-template.csv` to organize your sources.

4. **Drafting**: Follow `references/proposal-section-playbook.md` for section-by-section guidance.

5. **Auditing**: Run the automated checker:
```bash
python scripts/audit_proposal.py your_proposal.md
```

6. **Review**: Use `references/revision-quality-gates.md` for final quality checks.

### Workflow Stages

| Stage | Key Document | Action |
|-------|-------------|--------|
| 1. Diagnose | `SKILL.md` §Diagnose | Define deliverable and constraints |
| 2. Research Core | `references/literature-synthesis-and-gap.md` | Validate gap with 3-paper evidence |
| 3. Ground | `references/gap-verification-protocol.md` | Confirm gap strength ≥ 6/10 |
| 4. Draft | `references/proposal-section-playbook.md` | Write sections with funnel structure |
| 5. Methodology | `references/methodology-evaluation-design.md` | Design experiments and metrics |
| 6. Audit | `scripts/audit_proposal.py` + `references/revision-quality-gates.md` | Mechanical + expert review |

## Methodology

This skill follows a **research-first, evidence-driven** approach:

1. **No Drafting Without Evidence**: Problem statements and gap claims require validated evidence
2. **Structured Synthesis**: Literature is organized into matrices before prose writing
3. **Alignment Checks**: Every objective links to a method, metric, and evidence source
4. **Iterative Refinement**: Multiple quality gates before finalization

## Contributing

We welcome contributions! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

### Areas for Contribution

- Additional methodology templates for specialized domains
- Enhanced audit scripts with automated citation checking
- Translations for non-English academic contexts
- Integration with reference managers (Zotero, Mendeley, etc.)

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- Built for undergraduate computing and data science students worldwide
- Inspired by rigorous academic writing pedagogy and evidence-based research methods
- Designed with feedback from FYP supervisors and students

---

**Disclaimer**: This tool provides guidance and structure for academic writing. Users are responsible for ensuring their work complies with their institution's academic integrity policies.
