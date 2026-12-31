# Learning map

Eleven background milestones assemble the Bell experiment, conditioning rule and two-qubit
tools. Nineteen further milestones derive the public and complete history bounds and
construct a surviving branch for every record.

The [textbook bridge](bridge.md) identifies the relevant sections of Watrous and works
through an example. Each entry names its earlier dependencies and the part of the proof
it helps explain.

## Background and preliminaries

### M01 · What does each laboratory receive?

Specify two fresh independent question bits and one local sign per side.

Prerequisites — None · [Histories and upper bounds](../science/histories.md)

### M02 · How are the four setting pairs scored?

Use the parity rule to convert the CHSH correlator into a win probability.

Prerequisites — M01 · [Histories and upper bounds](../science/histories.md)

### M03 · Why is two a classical ceiling?

Check that multiplying the four deterministic parity requirements produces a contradiction.

Prerequisites — M02 · [Histories and upper bounds](../science/histories.md)

### M04 · Which resources can cross a round boundary?

Separate permitted classical discussions and retained local systems from a replacement entangled pair.

Prerequisites — M01 · [Textbook bridge](bridge.md)

### M05 · What does a conditional violation mean?

Evaluate the next score at a fixed earlier record and distinguish a law from one observed success.

Prerequisites — M02, M04 · [Histories and upper bounds](../science/histories.md)

### M06 · Which decisions can a public transcript hide?

Identify an internal schedule that neither the questions nor the answers reveal directly.

Prerequisites — M05 · [Textbook bridge](bridge.md)

### M07 · How is the pair described after a local operation?

Use the two Schmidt amplitudes and show why the Schmidt rank cannot increase on a pure branch.

Prerequisites — M04 · [Textbook bridge](bridge.md)

### M08 · How can one number summarize remaining pure entanglement?

Relate concurrence to the product of Schmidt amplitudes and to the determinant of a coefficient matrix.

Prerequisites — M07 · [A filter for every branch](../science/filters.md)

### M09 · What distinguishes a measurement from an instrument?

Identify the answer probabilities and the physical state transformation as separate data.

Prerequisites — M01, M07 · [Histories and upper bounds](../science/histories.md)

### M10 · When can a weaker pure pair be prepared deterministically?

Apply two-component majorization and explain how a message between rounds enables conversion.

Prerequisites — M07, M08 · [Textbook bridge](bridge.md)

### M11 · Why do the possible histories change the question?

Combine the conditioning rule with branch entanglement and explain why a public score
can conceal a spent pair.

Prerequisites — M05, M06, M08, M09, M10 · [Histories and upper bounds](../science/histories.md)

## Narrative and innovation

### M12 · How can local answers assign positive probability to every record?

Randomize which question pair loses and apply a common sign flip to the two answers.

Prerequisites — M03, M06 · [Histories and upper bounds](../science/histories.md)

### M13 · How is the quantum test scheduled?

Choose a single hidden date and keep the initial pair isolated on every earlier local round.

Prerequisites — M04, M12 · [Histories and upper bounds](../science/histories.md)

### M14 · How much can a transcript favor an earlier date?

Divide the likelihood by the all-local law and bound the one factor that can change.

Prerequisites — M12, M13 · [Textbook bridge](bridge.md)

### M15 · Why is the public excess inverse linear?

Translate the posterior floor for the current date into a conditional score bound.

Prerequisites — M02, M14 · [Histories and upper bounds](../science/histories.md)

### M16 · How do four measurement strengths bound the excess?

Decompose each setting into a sharp observable and deterministic answers for scoring purposes.

Prerequisites — M03, M09 · [Histories and upper bounds](../science/histories.md)

### M17 · Which sharp score can a pure branch reach?

Use the correlation singular values to connect the optimized sharp score to concurrence.

Prerequisites — M08, M16 · [Histories and upper bounds](../science/histories.md)

### M18 · What do local determinants charge?

Cancel the branch probability against normalization when averaging the remaining concurrence.

Prerequisites — M08, M09 · [Histories and upper bounds](../science/histories.md)

### M19 · How can the score and remaining state be priced together?

Use the reversibility bound to relate the current excess to the expected decrease in concurrence.

Prerequisites — M16, M17, M18 · [Histories and upper bounds](../science/histories.md)

### M20 · Why does this settle the public order?

Telescope the bound and compare the result with the secret schedule after every public transcript.

Prerequisites — M15, M19 · [Histories and upper bounds](../science/histories.md)

### M21 · How weak can both settings of one party be?

Construct a common parent when the two strengths sum to at most one and infer the incompatibility
requirement.

Prerequisites — M16 · [Histories and upper bounds](../science/histories.md)

### M22 · Why must a complete-record violation cost a constant fraction?

Identify one setting pair that contracts mean concurrence and average over the fresh
question distribution.

Prerequisites — M18, M21 · [Histories and upper bounds](../science/histories.md)

### M23 · What forces a logarithmic duration?

Combine the repeated contraction with the minimum concurrence in the final violating round.

Prerequisites — M17, M22 · [Histories and upper bounds](../science/histories.md)

### M24 · How is the rare joint event suppressed?

Use opposite tilted measurement directions to cancel the two contributions to its amplitude.

Prerequisites — M07, M09 · [A filter for every branch](../science/filters.md)

### M25 · Why perturb the rare effect?

Keep both outcomes full rank while changing the score by an amount controlled by the
squared Schmidt ratio.

Prerequisites — M18, M24 · [A filter for every branch](../science/filters.md)

### M26 · How large is the resulting excess?

Express the four signed correlations through rare marginals and joint probabilities
to check a uniform positive lower bound.

Prerequisites — M02, M25 · [A filter for every branch](../science/filters.md)

### M27 · Can an unlikely pair of answers exhaust the source?

Bound the determinant product divided by probability separately for zero, one and two rare outcomes.

Prerequisites — M18, M25 · [A filter for every branch](../science/filters.md)

### M28 · How is the next test synchronized across branches?

Use deterministic dilution to map every conditional pure state to the same target pair for the next round.

Prerequisites — M10, M27 · [A filter for every branch](../science/filters.md)

### M29 · Why does the construction match the duration bound?

Iterate the decreasing amplitude ratio and track the last guaranteed violation as the target shrinks.

Prerequisites — M23, M26, M28 · [A filter for every branch](../science/filters.md)

### M30 · What distinguishes spending once from genuine reuse?

Compare the two complete strategies and identify where revealing the schedule changes a valid guarantee.

Prerequisites — M20, M29 · [Histories and upper bounds](../science/histories.md)

[Proof route](../science/README.md) · [Main page](../README.md)
