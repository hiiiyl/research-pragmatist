# Mathematical review

Apply these checks to the changed argument and its dependencies. In a full revision trace the formulation through the algorithm, implementation and reported metric. Keep working checks outside the manuscript.

## Formulation

1. Define the decision epoch, available information, state, action, indices, feasible set, objective direction and horizon. Separate observed, estimated and latent quantities. In rolling planning distinguish prediction, commitment and execution intervals.
2. Track each symbol's first definition, domain, shape, units and scope. Check dimensions in sums, matrix products, exponentials and weighted objectives. Explain normalization, signs, penalties and ties. Define empty sets, zero denominators and terminal states where reachable.
3. Explain the operational choice before each major equation and the consequence after it. Derive key terms from assumptions or identify them as design choices. Explain how parameters are determined and how constraints enter the solver.

## Derivations and proofs

- State assumptions before use. Specify quantifiers, probability space, conditioning, valid parameter ranges and the exact conclusion. Distinguish necessary from sufficient conditions, equality from bounds, and exact models from approximations.
- Reconstruct the argument from definitions. Supply nontrivial intermediate steps and name the identity, theorem or assumption supporting each transition. Check sign changes, strict inequalities, independence, existence, differentiability and exchanged limits where relevant. Verify theorem hypotheses before applying a cited result.
- Test the weakest step with a small instance or limiting case. For recursive claims give the base case, induction step and terminal condition. For optimization distinguish feasibility, optimality, termination and runtime. State what a heuristic or timeout can still establish.
- Compare pseudocode to equations and available code for update order, indexing, units, stopping rules and fallback behavior. Explain complexity in terms of defined input sizes and repeated operations. Never infer a worst-case bound from timing data.
- Repair an invalid implication by deriving a valid bound, proving a narrower statement or identifying the missing evidence. Propagate the change into the abstract, captions and conclusion. Do not silently assume a missing premise.

## Worked check

For events E_i in one horizon, the union bound gives P(any E_i) ≤ Σ_i P(E_i). With upper bounds b_i on the same probability space and Σ_i b_i ≤ ε, the horizon probability is at most ε. Independence is unnecessary. A per-horizon bound alone gives no identical mission-wide bound. Explain how repeated decisions, conditioning and risk allocation enter any stronger claim.

## Empirical claims

Define the observational unit and denominator. Recompute absolute and relative changes from unrounded data when available. For a positive baseline B and new value A, a cost reduction is 100(B−A)/B percent. Distinguish percentage points from relative percentages. Use matched differences for paired designs and preserve dependence when resampling. Identify interval type, confidence level, sample count, aggregation and multiple comparisons where applicable. Check that the estimand in the text matches the plotted estimate. Label unavailable checks explicitly outside the paper.
