# M2 — Bounded Quantification and Generalization Priority

Status: author-approved methodological principle; empirical validation remains pending.

## Motivation

Human sensitivity depends on interacting biological, hormonal, physiological, psychological, environmental and historical factors. Identical observed stimuli need not produce identical responses, even within one individual. Literature derives part of its artistic value from experiences, ambiguity and individuality that cannot be reliably or exhaustively quantified from available evidence.

Engineering must support understanding rather than replace literary expression. Perfect alignment with a finite narrative dataset is not the objective. Increasing model flexibility to reproduce every observed detail can cause overfitting, especially with limited samples, unobserved variables and inadequate independent validation. Alignment itself does not mathematically imply overfitting.

## Residual interpretation

Distinguish model misspecification, observation error, unobserved influences and contextual or individual variation. This is a conceptual taxonomy, not an identifiable additive decomposition without further assumptions and evidence. A residual is not automatically a logical error, nor is unexplained variation an excuse for demonstrable model defects.

## Engineering policy

- Enforce supported logical and causal constraints and justified error tolerances.
- Prefer parsimonious models and transferable structures over exact reproduction of training observations.
- Preserve feasible intervals when evidence is insufficient, and qualitative descriptions when numerical measurement is not defensible. Do not manufacture precision or label uncalibrated intervals as confidence intervals.
- Compare against simple baselines, use independent validation and ablation, and separate model selection from final held-out evaluation. Group or time-aware splits should respect dependence and chronology where appropriate.
- A candidate selection objective is validation loss plus lambda times model complexity, subject to justified constraints. Fit parameters on training data, select complexity using validation data, and reserve test data for final assessment. Neither the loss nor the penalty is universally prescribed.
- Preserve original creative material, ambiguity and author authority. Never infer that a character's unobserved biological or psychological state has been measured merely because a model assigns a value.

## Relationship to the existing framework

[M0](dual-phase-cognitive-engineering.md) governs divergent exploration and reverse constraint convergence. [M1](structural-mapping-and-ontological-independence.md) preserves source-domain individuality and the limits of structural analogy. M2 governs the limits of quantification and prioritizes generalization over exhaustive alignment.

The objective is to extract interpretable, testable and transferable cognitive structures without destroying the distinctive qualities of the modeled domain. This extends the existing mathematics–AI–computer science cognitive modeling framework and its cross-domain applications. No private literary material or unverified experimental results are included.
