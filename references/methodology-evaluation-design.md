# Methodology and Evaluation Design

Use this reference when the user needs a research design, methodology section, evaluation plan, experiment, or methods critique.

## Choose the Research Approach

Applied vs basic:
- Applied research develops techniques, products, procedures, or solutions for an immediate practical problem.
- Basic research develops knowledge, theory, or predictions.
- Most computing FYP projects are applied research with an artefact, model, framework, system, or evaluation.

Inductive vs deductive:
- Use inductive reasoning when little literature exists and the project explores patterns or generates concepts.
- Use deductive reasoning when starting from theory, assumptions, hypotheses, or a known framework to test.

Primary vs secondary:
- Primary research collects new data through survey, interview, observation, experiment, logs, benchmark, or user study.
- Secondary research uses existing datasets, published data, reports, repositories, or document review.

Quantitative, qualitative, mixed:
- Quantitative: measure variables, frequencies, averages, correlations, performance, accuracy, latency, throughput, or hypothesis tests.
- Qualitative: understand experiences, perceptions, behaviours, needs, usability issues, or under-researched phenomena.
- Mixed methods: use when either quantitative or qualitative evidence alone cannot answer the research question.

## Use of Frameworks

Theoretical framework:
- A theory, model, or concept structure directly applied to the research problem.
- It clarifies concepts, expected relationships, research questions, hypotheses, interpretation, and methodology.
- Choose one that directly aligns with the research question and is supported in the literature.

Conceptual framework:
- A diagram or description of relationships among independent variables, dependent variables, constructs, system components, or mechanisms.
- It should show how the project is expected to work and how outcomes will be measured.

Technical framework:
- Use for software engineering or data science projects where an engineering paradigm or architecture supplies the foundation.
- Examples: microservices architecture, publish-subscribe architecture, information theory for feature selection, SLAM for navigation, CNN/RNN architectures for audio classification.

Agent check:
- Ask: what frameworks, models, techniques, or theories have prior researchers used?
- Ask: how did those researchers apply the framework in design, system behaviour, variables, or evaluation?
- Require the user's framework to affect methodology or metrics, not merely appear as decoration.

## Quantitative Research Designs

Descriptive:
- Purpose: describe the current status of variables.
- Use for "what is happening" questions.
- Does not explain why or prove cause.

Correlational:
- Purpose: determine relationship between two or more variables.
- Does not establish causation.
- Use when variables are measured but not manipulated.

Causal-comparative / quasi-experimental:
- Purpose: compare naturally formed or pre-existing groups to infer possible cause-effect relationships.
- Independent variable is identified but not manipulated.
- No random assignment, so selection bias must be acknowledged.

Experimental:
- Purpose: establish cause-effect relationship.
- Manipulate independent variable.
- Measure dependent variable.
- Control extraneous variables.
- Use random assignment where possible.

Comparison:
- Correlational: no manipulation, no random assignment, one group, relationship focus.
- Causal-comparative: no manipulation, no random assignment, two or more groups, difference focus.
- Experimental: manipulation and random assignment, cause-effect focus.

## Data Collection Options

Sampling:
- Probability sampling uses random selection: simple random, systematic random, stratified random.
- Purposive sampling selects participants/data records using defined criteria relevant to the study.
- Distinguish sampling from assignment: sampling decides who enters the study; assignment decides which condition/group they enter.

Methods:
- Survey/questionnaire: close-ended questions, rating scales, checklists, demographic/context information.
- Structured interview: fixed questions and order, can yield numerical data.
- Observation: systematic recording of actions, counts, events, or behaviours.
- Document review: public records, personal documents, physical evidence, logs, datasets, reports, or repository records.
- Experiment/benchmark: controlled tasks, standardised environments, automated logging, predefined metrics.

Ethics:
- If people or animals are involved, check whether ethical approval is required.
- Address informed consent, privacy, confidentiality, potential harm, data access, and storage.

## Experimental Design Procedure

Use this sequence for experimental projects:

1. Define research question or problem.
2. Formulate hypotheses when appropriate.
3. Identify independent variables, dependent variables, control variables, and experimental conditions.
4. Decide sample size and sampling method.
5. Assign participants or subjects to conditions using random or systematic assignment where feasible.
6. Prepare the environment, task, instructions, instruments, scripts, and logging.
7. Conduct the experiment and collect data consistently across conditions.
8. Analyse data using suitable tests or metrics.
9. Interpret results with significance, effect size, patterns, limitations, and implications.
10. Communicate findings and recommendations.

Small-sample caution:
- Large-sample parametric tests may be invalid with small samples or non-normal data.
- Consider normality checks such as Shapiro-Wilk for continuous outcomes.
- Use non-parametric alternatives such as Mann-Whitney U when assumptions are violated for two independent groups.
- Use Fisher's Exact test for small binary pass/fail outcomes when appropriate.

## Computing Project Evaluation Patterns

For software/system projects:
- Baseline: current system, manual process, monolithic architecture, standard search, existing algorithm, or unoptimised model.
- Intervention: proposed architecture, feature, model, algorithm, interface, or workflow.
- Metrics: accuracy, precision, recall, F1, AUC, confusion matrix, latency, throughput, resource consumption, completion time, error rate, usability score, user satisfaction, task success.
- Procedure: implement baseline and proposed design under identical tasks/data where possible.
- Analysis: compare results, test assumptions, discuss trade-offs and limitations.

For machine learning/data science projects:
- Dataset source and eligibility.
- Cleaning and preprocessing.
- Feature extraction/engineering.
- Train/validation/test split or cross-validation.
- Baseline model.
- Proposed model or optimisation.
- Hyperparameters and tuning plan.
- Metrics and confusion/error analysis.
- Overfitting controls: early stopping, regularisation, augmentation, transfer learning, or validation monitoring where relevant.

For user-facing systems:
- Target users and selection criteria.
- Task scenarios.
- Usability instruments or survey items.
- Pilot testing.
- Consent and privacy.
- Quantitative outcomes plus qualitative feedback if useful.

## Objective-to-Method Alignment Table

Create a table with these columns:
- Objective.
- Activity/method.
- Data/source.
- Tool/instrument.
- Metric/analysis.
- Expected evidence/output.
- Risk/mitigation.

Reject objectives that cannot be mapped to evidence.
