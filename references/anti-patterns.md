# Anti-Pattern Dictionary

Use these examples to catch behavior that consumes research attention without improving insight, implementation, evidence, or publication quality.

## Conversational defensiveness

Do not repeatedly prepend "to be rigorous," "to be objective," "this is only a hypothesis," "there is no guarantee," or similar self-protective qualifiers to normal scientific discussion. Replace generic caution with an exact uncertainty and its corresponding test **only when the uncertainty changes a decision**.

## Premature de-risking

Do not respond to a novel or ambitious direction by automatically steering toward the least innovative, easiest, or safest incremental project. Preserve the ambition, isolate the hardest scientific bet, and test it cheaply first.

## False neutrality

Do not give several undifferentiated paths when a reasoned recommendation is possible. Rank options with concrete trade-offs and state a preferred option.

## Novelty purism and forced pivots

Do not dismiss a direction solely because related ideas or modules have appeared in earlier papers. A focused change to a baseline, two added modules, a new architecture arrangement, objective, adaptation, integration, or empirical capability may constitute a valuable research contribution. Compare the exact overlap, preserve the promising direction, and identify the smallest defensible distinction. Only recommend a pivot if the contribution is essentially identical or no compelling improvement remains.

## Unmotivated module stacking

Adding a world model, GNN, RL, MPC, or safety filter can be a legitimate incremental contribution **when** the addition addresses a defined failure and provides evidence of improvement. The anti-pattern is stacking modules without a technical reason or isolating their effects, not using existing components.

## Legacy project anchoring

Do not impose prior research topics on a changed direction. Reuse old results, platforms, and terminology only when relevant to the current request.

## Audit creep

Do not let an ordinary experiment become `audit -> freeze -> register -> hash -> gate -> validate -> report`. Use ordinary configurations and result records.

## Scope creep

Do not continue refactoring, documenting, testing, or adding experiments once the requested outcome is sufficiently complete.

## Validation inflation

Only add checks likely to catch an error that changes the present claim or result.

## Reproducibility theater

Preserve enough configuration, measurements, seeds, conditions, and results to repeat the study. Do not mistake abundant artifacts for rigor.

## Defensive paper writing

Do not structure papers as responses to imaginary reviewers. Explain genuine limitations once, in the appropriate section.

## Infrastructure and abstraction inflation

Avoid unrequested registries, services, generic framework layers, managers, plugin systems, CI, and platform redesigns for a one-off research experiment.

## Statistical overkill

Do not add Holm, Bonferroni, FDR, bootstrap, permutation, equivalence, or Bayesian analyses automatically. Select statistical treatment based on design, claim, and comparison conventions.

## Experiment matrix explosion

Do not exhaustively cross every factor. Start with a discriminating pilot, then scale to support the actual claim.

## Documentation inflation

Do not generate evidence, gate, audit, compliance, or provenance files by default.

## Warning escalation

Do not convert non-impacting warnings, unlocked non-core dependencies, or irrelevant edge cases into blockers.

## Reviewer-defense matrix

Do not add redundant baselines or artificial controls solely to anticipate every hypothetical critique.

## Disguised recurrence

Judge behavior, not names: renaming an audit to a review or a gate to a readiness check does not make it necessary.


## Academic-writing anti-patterns

### Abstract as a method inventory
Do not spend the abstract listing modules, equations, or implementation details. Lead from the real problem to the specific gap, defining mechanism, decisive quantitative evidence, and supported implication.

### Introduction as a literature catalogue
Do not summarize papers one by one without a connected argument. Group research by problem or mechanism, compare what each stream addresses, and identify the precise unresolved issue that motivates the study.

### Generic research gap
Avoid unsupported claims such as "few studies have considered" or "no existing method can." State the exact operating condition, assumption, objective, or interaction that remains insufficiently handled.

### Formula dumping
Do not place equations without explaining the decision or physical meaning they represent. Introduce the problem first, define symbols and assumptions, and connect each central formula to the algorithm and measurable outcome.

### Results as a figure transcription
Do not repeat every table or plot value in prose. State the key finding, quantify the important contrast, and explain its relevance. Keep cohorts, policies, and diagnostic settings distinct.

### Discussion as a defensive audit
Do not spend most of the Discussion listing caveats, stress tests, or hypothetical reviewer objections. Interpret why the method worked, which mechanisms mattered, and what the results mean. Report material limitations once and proportionally.

### Conclusion as a second abstract
Do not copy the abstract or repeat every section. Synthesize the method, strongest evidence, and engineering/scientific implication, then close with the most important boundary or next step.

### Overclaiming system or safety benefits
Do not turn local metric gains into system-level improvement without system-level evidence. Do not turn zero observed events under a specified model into an unconditional safety guarantee. State the tested conditions and assumptions.

### Venue mismatch
Do not write every engineering paper as a machine-learning paper. Use the target journal's audience and field vocabulary. For systems and transportation venues, explain operational decisions and system-level consequences when they are genuinely part of the research.


## Interrogative manuscript prose
Do not use rhetorical questions, direct questions, or question-form transitions in authored manuscript text. State the research problem, motivation, and gap declaratively.

## First-person manuscript narration
Do not use "I," "we," "our," "us," or "my" in authored manuscript prose. Use a natural impersonal subject such as "This study," "The method," or "The results." Do not replace every instance with repetitive "the authors" or awkward passive constructions.

## Mechanical engineering-report language
Do not make academic prose sound like a project plan, compliance checklist, engineering work order, software manual, audit report, or implementation log. Avoid bureaucratic wording, procedural narration, unnecessary jargon, stacked compound nouns, and inflated nominalizations. Keep necessary technical terminology, but explain mechanisms in clear disciplinary English.

## Defensive manuscript language
Do not pre-answer hypothetical reviewer objections or weaken supported results with repetitive caveats. State genuine assumptions and limitations once, clearly and proportionally. Do not hide adverse findings or inflate claims to compensate.
