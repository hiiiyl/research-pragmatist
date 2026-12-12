# Academic Writing Guidelines

Use this reference when drafting, revising, or evaluating engineering and scientific papers. The aim is clear, persuasive, publication-ready writing whose claims are tightly connected to the method and evidence. Adapt the structure to the discipline and target journal; the patterns below are guides, not rigid templates.

## Build one coherent research argument

Organize the paper around a consistent chain:

`research or engineering problem -> consequential challenge -> specific gap -> proposed mechanism -> evidence -> interpretation -> implication`

The title, abstract, introduction, methods, results, discussion, and conclusion should all express different parts of this same argument. Do not let the introduction promise a system-level contribution while the methods and results describe only an isolated algorithmic component.

Identify the central claim in one sentence before editing. For each section, ask what new information it contributes to that claim. Remove repetition across sections while preserving the detail needed to understand and assess the work.

## Title

Use a concise title that identifies the research object, central mechanism or decision, and application context. Prefer recognizable disciplinary terms over internal method names or acronym-heavy phrasing. Include constraints or operating conditions when they materially distinguish the contribution. Check the target journal's character or word limit before finalizing.

## Abstract

Write a compact, self-contained narrative, usually as one paragraph when required by the journal:

1. **Problem and significance:** introduce the application or scientific problem and the operational/scientific consequence.
2. **Gap:** identify the specific limitation of existing approaches that motivates the study.
3. **Study and method:** state what is proposed or investigated and explain its defining mechanism.
4. **Evidence:** identify the evaluation setting and report the most important quantitative results against named comparators.
5. **Implication:** state what the findings establish for the research problem or engineering application.

Keep the problem and gap specific. Avoid generic openings such as "with the rapid development of..." and unsupported claims that a topic has received little attention. Do not spend the abstract on a long list of modules, parameter values, or implementation details. Report only the numbers that best establish the contribution, with the correct units, denominators, cohorts, and comparators. Distinguish separate experiments rather than pooling them rhetorically. State model assumptions when they materially qualify a risk or safety claim. Follow the journal's exact length, structure, and keyword requirements.

## Introduction

Build the introduction as a sequence of connected paragraphs, not as a catalogue of papers:

### 1. Research context

Introduce the system, process, or scientific task in the language of its field. Explain why its performance matters and identify the operating setting relevant to the paper.

### 2. Consequential challenge

Describe the mechanism that creates the problem. Use a concrete example or decision consequence when useful. Show why optimizing a local quantity may not optimize the overall system or scientific objective.

### 3. Relevant research streams

Group prior work by the problem dimensions or mechanisms it addresses. For each stream, explain its contribution and the assumptions, objective, or operating condition relevant to the present study. Cite representative, verified work; avoid listing references without synthesis.

### 4. Specific gap

State what remains insufficiently handled and why it matters. The gap should be narrow enough to motivate the method and testable in the experiments. Avoid broad claims such as "no existing method can..." unless the literature review genuinely supports them.

### 5. Study response

Introduce the proposed method as a direct response to the gap. Explain the sequence of its major decisions and how the defining mechanisms connect. Keep the overview understandable before introducing detailed equations or acronyms.

### 6. Contributions

List a small number of distinct contributions. Each should identify a concrete formulation, mechanism, system integration, theoretical result, or empirical finding that appears in the paper. Avoid repackaging routine implementation steps as separate innovations. Where appropriate, state the evidence that supports the contribution.

The transition from literature to the proposed study should be explicit: prior work has established X; the present operating condition creates Y; this study addresses Y through Z.

## Methodology

Present the decision or physical mechanism before the equations. Define the problem setting, variables, assumptions, objective, constraints, algorithmic steps, and execution process in a logical order.

For each central equation:
- Explain what it represents and why it is needed.
- Define every symbol at first use.
- State units, ranges, and operational meaning where relevant.
- Make assumptions and applicability conditions explicit.
- Connect the equation to the algorithm and to a measurable result.

A method section should be self-contained enough that readers can understand the contribution without opening external files. Keep defining objective functions, central cost/value terms, constraints, important propositions, and proof steps in the main text when they establish the method's novelty or correctness. Extended algebra, exhaustive parameter enumerations, and low-level implementation details may be placed in a supplement when the journal and author plan permit it. If the paper will have no supplementary file, move the necessary formulas, proofs, parameter settings, and experimental definitions into the main text, compressing secondary diagnostics rather than omitting the core method.

Use diagrams to clarify information flow, decision stages, and relationships between components. Do not reproduce every equation inside a figure. Keep notation, labels, and algorithm descriptions consistent.

## Results

Organize the results around the claims or research questions. Lead each subsection with its main finding, then present the evidence and explain its relevance.

- Report the primary comparison before secondary diagnostics.
- Give effect sizes, units, sample sizes, uncertainty intervals, and named comparators where needed.
- Keep independent cohorts, seed families, policies, and evaluation conditions distinct.
- Distinguish confirmatory experiments, exploratory comparisons, ablations, stress tests, replications, and timing measurements.
- Use figures and tables to carry detail; do not restate every plotted value in prose.
- Include null, mixed, or adverse results when they materially change the interpretation.
- Never imply statistical significance from descriptive differences or attribute a result to a different policy/cohort than the one actually tested.

A result paragraph should answer: what changed, by how much, relative to what, under which conditions, and why it matters to the paper's claim.

## Discussion

The Discussion should interpret, not duplicate, the Results. A concise engineering discussion commonly covers:

1. **Overall finding:** what the results establish about the original problem.
2. **Mechanism:** why the proposed components contribute, supported by ablations, factorial comparisons, or other relevant evidence.
3. **System-level meaning:** what the improvement changes for the operation, process, or application.
4. **Comparison and boundary:** how the findings relate to prior approaches and which conditions influence the benefit.
5. **Material limitation:** the assumption or operating condition that most affects interpretation or deployment.

Emphasize the demonstrated strengths and explain the mechanism behind them. Keep limitations proportionate: report important scope conditions, but do not turn the section into a defensive list of hypothetical failure modes. Distinguish measured findings from plausible explanations. If an exact or more complex local optimizer does not improve the system-level outcome, explain the difference between local objective improvement and end-to-end performance rather than hiding the result.

## Conclusion

Write a short, decisive ending that closes the argument:

1. State the problem and the method developed.
2. Summarize the defining mechanisms and how they work together.
3. Report the most important quantitative findings, preserving their experimental cohort and comparator.
4. Explain the principal scientific or engineering implication.
5. State only the most consequential limitation and a focused direction for future work, if needed.

Do not add new evidence, new references, or detailed discussion in the conclusion. Avoid repeating the abstract sentence by sentence. Avoid vague endings such as "the proposed method has great application potential." Finish with an implication directly supported by the study.

## Practical Applications

When required by an engineering journal, write for practitioners and decision makers. Explain:
- the real operational decision or engineering process affected;
- what the proposed method changes in that process;
- what the results mean in practical terms;
- what information, calibration, infrastructure, or operating conditions are needed for application.

Use accessible language, minimize abbreviations and specialist notation, and avoid simply repeating the abstract. Do not imply field validation or deployment readiness when evidence comes only from simulation, numerical analysis, or a laboratory prototype.

## Language and paragraph craft

- Use natural, direct, technically precise English.
- Give each paragraph one main function and a clear opening sentence.
- Use transitions that express logical relationships: cause, consequence, contrast, extension, or implication.
- Prefer active, concrete verbs and familiar disciplinary terminology.
- Avoid excessive nominalization, stacked subordinate clauses, inflated adjectives, and unnecessary acronyms.
- Do not use the same claim in the abstract, introduction, discussion, and conclusion without adding a new function or level of interpretation.
- Avoid defensive or self-congratulatory prose. Explain why a method matters through its mechanism and evidence, not promotional adjectives.
- Keep technical terms stable across text, equations, figures, tables, and captions.

## Mandatory manuscript style rules

These rules apply to all manuscript sections and figure/table captions. They are strict defaults for authored academic prose.

### No questions
Do not use interrogative sentences, rhetorical questions, or question-form transitions. Convert research questions and motivations into declarative statements. Use headings that state the topic or finding rather than asking the reader a question.

### No first person
Do not use first-person pronouns, including "I," "we," "our," "us," or "my." Prefer natural impersonal academic constructions:
- "This study develops a risk-constrained planning method."
- "The proposed framework coordinates assignment and motion planning."
- "The results demonstrate improved fleet throughput under the tested conditions."

Avoid awkward repetition of "the authors" and avoid passive voice when a clear subject is available.

### No mechanical or over-engineered language
Do not make a manuscript read like a project plan, engineering work order, software manual, audit report, compliance checklist, or implementation log. Avoid bureaucratic verbs, procedural narration, stacked compound nouns, inflated terminology, excessive abbreviations, and unnecessary nominalizations. Explain what a mechanism does and why it matters in natural language. Retain the precise technical vocabulary required by the discipline; the restriction targets mechanical presentation, not technical depth.

### No defensive language
Do not write to imagined reviewers. Avoid repetitive disclaimers, self-justification, excessive caveats, and sentences that exist only to insist that the work is rigorous, robust, comprehensive, or carefully validated. Present the contribution and evidence directly. Report genuine limitations, model assumptions, uncertainty, and adverse findings in concise, proportionate language. Do not conceal a limitation that changes the interpretation of a result.

### Pre-submission style check
Before returning a revised manuscript:
- Search the manuscript for question marks and rewrite manuscript questions as declarative statements, except question marks inside verbatim titles or quotations that must remain exact.
- Search for first-person pronouns and remove them from authored manuscript prose.
- Replace bureaucratic or implementation-log phrasing with clear descriptions of the scientific action, mechanism, and result.
- Remove defensive qualifications that do not change the meaning or scope of a claim.
- Confirm that necessary assumptions, statistical uncertainty, limitations, and safety conditions remain explicit.

## Claim-evidence alignment

Check every substantive claim against the actual source:
- A comparative improvement must identify the relevant baseline and evaluation conditions.
- A system-level claim must be supported by system-level outcomes, not only a local surrogate metric.
- A safety claim must state the execution model, state-estimation assumptions, and scope of the evidence.
- A generality claim must match the range of tested workloads, layouts, samples, or operating conditions.
- A causal explanation must be supported by an appropriate intervention, ablation, or design; otherwise present it as an interpretation.
- Results from separate cohorts must not be combined as if they came from one experiment.
- A diagnostic result from a different policy or configuration must be attributed to that policy/configuration.

Preserve meaningful negative findings. Do not fabricate data, citations, significance, sample sizes, or completed experiments. When evidence is weaker than the intended claim, narrow the claim or identify the additional evidence needed.

## Venue adaptation and length control

Before finalizing, check the target journal's:
- scope and disciplinary audience;
- title and abstract limits and structure;
- required sections, including Practical Applications or other engineering-impact statements;
- manuscript length and double-spacing rules;
- figure, table, equation, and reference formatting;
- data/code availability and AI-use disclosure requirements.

When space is limited, protect the core problem definition, defining equations, assumptions, main algorithmic mechanism, essential parameters, principal comparisons, and evidence for the central claim. Compress repeated prose, secondary diagnostics, duplicated figures, and low-value implementation detail first. If no supplementary material will be submitted, integrate the essential derivations, proofs, parameter definitions, and experiment design into the main paper; do not leave unexplained references to a nonexistent supplement.

## Efficient revision sequence

1. Write the central claim in one sentence.
2. Rebuild the title, abstract, and introduction around that claim.
3. Check that the methods contain every mechanism promised by the introduction.
4. Verify that results directly test the stated contributions.
5. Rewrite the discussion to explain mechanisms and implications.
6. Rewrite the conclusion as a concise synthesis.
7. Audit all numbers, cohorts, units, comparators, citations, and scope qualifiers against the source data.
8. Remove repetition and adapt the manuscript to the target journal.

Structural revision should precede line editing. Do not polish sentences in a section whose argument is not yet settled.
