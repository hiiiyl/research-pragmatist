# Academic Writing

Use this module for a full paper or the requested part. Work in the manuscript language. Preserve technical meaning, evidence and author intent across translations. Deliver the requested prose or artifact directly. Keep verification notes outside the paper.

## Start here

- For journal adaptation, novelty, related work or citations, use [Sources and journal style](sources.md).
- For formulations, proofs, algorithms and statistical claims, use [Mathematical review](mathematics.md).
- For figures, captions and tables, use [Visual standards](visuals.md).
- For a full revision use all three. Check the original paper, available results and bibliography before editing. Use [experiment guidance](../references/experiment-guidelines.md) for design and [writing pitfalls](../references/anti-patterns.md) for diagnosis.

## Length and depth

**When no strict length limit applies, prioritize a complete research narrative, sufficient mathematical derivations and clear explanations of the method. Never shorten a manuscript solely for brevity.** A typical article length, a short exemplar, a general response preference or an abstract limit does not impose a body limit. Preserve useful examples, boundary cases, intermediate steps and interpretation. Cut repetition, filler and duplicate displays. If a binding limit applies, identify exactly what it counts, trim repetition first and keep the central argument and proof intelligible. Respect requested scope and any prohibition on supplements.

## Title and structure

Write the central finding in one sentence for internal use. Trace the decision, unresolved limitation, mechanism, evidence and consequence across sections. Choose a searchable title naming the task and distinguishing contribution. Add the setting or assumption when it changes the result. Avoid unfamiliar acronym strings and unsupported priority claims. Match claim strength to the study design.

Give each paragraph a distinct role. Explain causal transitions and why the next step is needed. Use headings for substantive changes of topic. Merge fragments describing the same mechanism. Do not enforce paragraph, equation, citation or subsection quotas.

## Related work

Build a separate section when the manuscript calls for one. Group methods by the decision, information, objective or assumption that determines comparability. Explain each family's mechanism, strength and specific remaining limitation with verified citations. Compare the closest alternative directly under equivalent conditions. End with the unresolved consequence that motivates the formulation. Keep only the motivation and representative context in the introduction when the review is separate.

## Manuscript guidance

Write publication-ready engineering papers around one clear research argument. The paper should explain a meaningful problem, show why existing approaches leave a specific need unresolved, present a mechanism that addresses it, and connect the evidence to the claimed contribution and its engineering significance.

Use the target journal's disciplinary language and audience. For transportation and systems-engineering papers, foreground system operation, network or fleet performance, resource availability, demand, interactions, constraints, and practical operating implications where these are genuinely central. Do not force transportation framing onto unrelated research.

### Core narrative

Prefer this progression:

`real problem -> operational/scientific consequence -> precise gap -> proposed mechanism -> measurable evidence -> interpretation and implication`

Keep the same central argument consistent across the title, abstract, introduction, methods, results, discussion, and conclusion. Each section has a different job; do not repeat the same paragraph in different words.

### Abstract

Build the abstract as a compact, self-contained account, usually in one paragraph when the target journal expects that format:

1. Introduce the real application or scientific problem and why it matters.
2. Identify the specific limitation in current approaches; avoid generic claims that a topic is underexplored.
3. State what this study develops, investigates, or evaluates.
4. Explain the defining mechanism in enough detail to distinguish the work from a generic method label.
5. Report the study design and the most informative quantitative findings, including relevant comparison conditions.
6. End with the supported contribution or implication.

Prioritize a small number of decisive results over a catalogue of every experiment. Include sample sizes or operating conditions when they are necessary to interpret the result. Keep percentages, denominators, cohorts, and comparator names consistent with the main text. Distinguish separate experimental cohorts rather than combining their outcomes. Do not turn finite zero-event observations or model-conditional risk checks into unconditional safety guarantees. Follow the target journal's word limit and abstract format rather than imposing a universal length.

### Introduction

Construct a connected argument rather than a broad literature inventory. A useful engineering-paper sequence is:

1. **Context and importance:** define the operating system, scientific setting, or engineering task and explain why its performance matters.
2. **Underlying challenge:** show the mechanism by which the problem arises. Prefer a concrete operational consequence over abstract statements about complexity.
3. **Relevant prior work:** organize literature by the decisions, mechanisms, or problem dimensions it addresses. Compare what methods do and where their assumptions or objectives leave a consequential issue unresolved.
4. **Specific research gap:** state exactly what is not adequately handled and why that omission matters. Avoid unsupported formulations such as "no studies have considered" or "few studies exist."
5. **Study response:** introduce the proposed method and explain how its main components address the identified gap.
6. **Contributions:** give a short, non-overlapping list of concrete contributions. Tie each contribution to a mechanism, formulation, analysis, or empirical finding that the paper actually contains.

Make the transition from prior work to the proposed study explicit. Do not cite papers merely to demonstrate reading volume; use representative, verified references to support specific statements. Do not claim novelty by renaming established components.

### Methodology

Explain the engineering or scientific decision before presenting its mathematics. Introduce each model, objective, constraint, and algorithmic component in the order a reader needs it. For every important equation, explain the variables, units or interpretation, assumptions, and role in the method. Make the connection between the problem definition, optimization objective, algorithm, and execution process explicit.

Keep the main paper self-contained: a reader should be able to understand the core method without opening a supplement. Put essential objective functions, defining cost or value terms, important constraints, propositions, and proof steps in the main text when they are central to the contribution. Move only lengthy derivations, exhaustive parameter lists, or low-level implementation detail when the venue permits supplementary files. If the user or submission plan requires no supplementary file, integrate the explanations and derivations needed to understand and reproduce the method into the main paper and use a public code/data repository for extended implementation details.

### Results

Organize results around the research questions and claims, not the chronological order in which experiments were run. Lead each subsection with the main finding, then provide the relevant quantitative evidence and interpretation. Use effect sizes and uncertainty intervals where they matter. Explain what a figure or table establishes rather than repeating every value already visible in it.

Keep distinct cohorts, seed families, test conditions, and diagnostic experiments clearly identified. Do not transfer a result from one policy, implementation, or experimental cohort to another. Separate primary confirmation results from mechanism diagnostics, stress tests, replications, and computational measurements. Report adverse or null findings when they materially qualify a claim, but do not allow secondary negative results to obscure the primary contribution.

### Discussion

Interpret the findings instead of restating the Results section. Develop the following points as far as the evidence permits.

- What does the overall performance gain mean for the research problem or engineering system?
- Which mechanisms account for the improvement, and what evidence supports that interpretation?
- How does the result compare with relevant prior approaches?
- Under which operating conditions is the benefit most meaningful?
- Which limitations materially affect interpretation or practical use?

Emphasize demonstrated strengths and explain why the method works. Discuss negative or mixed findings proportionally and accurately; do not hide them, but do not turn the discussion into a defensive audit or a list of every possible limitation. Distinguish measured effects from plausible explanations. State an important limitation once, in the section where it is most useful.

### Conclusion

Use the conclusion to close the research argument, not to reproduce the abstract or enumerate the paper section by section. Close the argument in this sequence.

1. Restate the problem addressed and the method developed.
2. Summarize the defining mechanisms and how they work together.
3. Report the strongest quantitative findings with the correct cohorts and comparators.
4. State the main scientific or engineering implication.
5. Mention only the most consequential limitation and a focused next step when needed.

Do not introduce new experiments, unsupported claims, or a new literature review. Avoid generic endings such as "the method has great potential" or "more research is needed." End with a concrete implication that follows from the evidence.

### Practical applications and engineering implications

When the target journal requests a Practical Applications section, write for engineers, operators, planners, and decision makers rather than repeating the abstract. Explain the real operational decision the method can improve, what information or process should change, and what the results mean in practice. Use plain language, define or avoid specialist abbreviations, and include deployment conditions that materially affect use. Do not claim field readiness from simulation-only evidence.

### Style and claim discipline

- Use direct, natural, technically precise prose. Prefer clear subjects and verbs over noun-heavy or inflated constructions.
- Explain the mechanism in ordinary disciplinary language before introducing a method acronym.
- Use concrete transitions that show cause, consequence, contrast, or contribution; avoid formulaic "firstly/secondly/finally" scaffolding when it adds nothing.
- Keep terminology stable across sections, figures, equations, and tables.
- Prefer a few strong, non-overlapping contributions over a long list of minor implementation details.
- Do not use defensive phrases to pre-answer hypothetical reviewers. State the actual scope and assumptions directly.
- Do not oversell: align causal, safety, generality, and deployment claims with the experimental design and evidence.
- Preserve meaningful quantitative detail, but remove repeated numbers and explanations that do not advance the argument.
- Adapt structure, word count, headings, citation style, and required declarations to the target journal. Venue compliance is not a substitute for a coherent research story.

### Mandatory manuscript style constraints

Apply these rules to all authored manuscript prose, including abstracts, introductions, methods, results, discussions, conclusions, captions, and practical applications:

1. **No interrogative sentences.** Do not write rhetorical, conversational, or direct questions in the manuscript. Express research questions, motivations, and unresolved issues as declarative statements. Use declarative headings.
2. **No first-person pronouns.** Do not use `I`, `we`, `our`, `us`, or `my` in manuscript prose. Prefer natural impersonal constructions such as "This study develops," "The proposed method evaluates," and "The results indicate." Do not mechanically replace every first-person phrase with "the authors."
3. **No mechanical or over-engineered prose.** Avoid bureaucratic, procedural, specification-like, project-management, audit-report, and software-manual language. Do not inflate sentences with stacked compound nouns, unnecessary jargon, excessive acronyms, or nominalizations. Use natural disciplinary English that explains the scientific mechanism clearly. This rule does not prohibit necessary technical terminology or precise descriptions of engineering methods.
4. **No defensive writing.** Do not pre-empt hypothetical reviewer objections, repeatedly qualify supported findings, or fill the manuscript with generic disclaimers and self-justification. State genuine assumptions and consequential limitations directly and once, where they matter. Emphasize demonstrated contributions without hiding negative results or overstating evidence.

These are manuscript-writing constraints, not restrictions on ordinary conversation, research dialogue, or quoted source material. Scientific accuracy takes priority: retain essential uncertainty, assumptions, limitations, and safety conditions in concise declarative prose.

### Revision workflow

Revise in this order:
1. **Argument:** identify the paper's one-sentence central claim and check that every section supports it.
2. **Structure:** repair the logic between problem, gap, method, evidence, and implication before polishing sentences.
3. **Evidence:** verify every number, cohort, comparator, statistical statement, and scope qualifier against the source results.
4. **Clarity:** define technical terms, improve paragraph transitions, and explain why each mechanism matters.
5. **Completeness and editing:** first restore missing links and derivations. Then remove repeated explanations, redundant figures/tables, low-value implementation detail, and defensive prose without deleting information needed to understand or reproduce the contribution.
6. **Venue fit:** check the target journal's audience, length limits, abstract rules, figure/table requirements, references, and declarations.

For a full manuscript revision, inspect the complete source manuscript and its relevant results before rewriting. Preserve supported technical content and author intent; do not invent references, results, methods, or claims.
