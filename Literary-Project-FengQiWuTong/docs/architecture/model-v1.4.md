# Model v1.4 — design specification
Status: conceptual baseline; implementation and empirical validation pending.

## Principles A0–A20
These are modeling assumptions, not universal scientific laws.
- A0 Accumulation: gradual state accumulation may produce threshold transitions.
- A1 Causal invariance: compare evidence-supported mechanisms rather than surface events.
- A2 Dual regulation: fast local responses and slow global state evolution.
- A3 Worldview scaling: exposure breadth is a candidate proxy for cognitive scope, not a direct measure.
- A4 Dynamic equilibrium: bounded affective evolution.
- A5 Latent energy transformation: latent memory/state bookkeeping, not physical energy.
- A6 Dynamic allocation: state-dependent allocation of latent resources.
- A7 Pressure adaptation: adaptation is conditional; overload can cause deterioration.
- A8 Bounded stability: evaluate perturbation recovery.
- A9 Bounded rationality and motive uncertainty.
- A10 Error bounds: distinguish tolerance, estimated error and calibrated coverage.
- A11 Shadow integration: acceptance of disowned traits; not endorsement of harmful behavior.
- A12 Inverse falsification: exclude only demonstrably incompatible hypotheses.
- A13 Dual-branch causal control: factual and affective constraints.
- A14 Deterministic priority: route decomposable, consistent, error-bounded propositions first.
- A15 Deterministic-to-uncertain mapping: factual constraints restrict latent feasible sets.
- A16 Modular uncertainty: independent interfaces, not assumed statistical independence.
- A17 Asymmetric behavioral mapping: behavior generally does not uniquely identify motive; cryptographic analogy only.
- A18 Dual-channel memory transformation.
- A19 Causal-affective resonance: joint trigger similarity.
- A20 Core value invariance and cognitive expansion.

## Architecture
Private evidence -> atomic propositions -> time/causal graph -> five-stage response (stimulus, transmission, integration, output transmission, response) -> dynamic state -> behavior hypotheses -> validation. Keep event time, recall time and disclosure order separate. Missing labels remain unknown.

## Deterministic gate
Accept p into the deterministic modeling space only if logical decomposition and consistency pass and a justified local linear causal error bound is <= epsilon. Evidence support is required; consistency alone does not establish truth. Unknown error routes to uncertainty. Propagate bounds by b_next <= L*b + delta. Local linearization and ridge regression are candidate implementations, not causal identification.

## Local alignment
Restrict cross-context matching to an author-defined common stimulus subset, without publishing its private contents. Match causal subgraphs within calibrated error bounds; shared stimulus is a candidate onset, not proof of integration.

## Memory
A_next=(1-alpha)*A+beta*L+I; L_next=(1-beta)*L+alpha*A.
For compatible units and alpha,beta in [0,1], total state changes by I. This is a bookkeeping assumption.
Candidate trigger K=K_c*K_e, with normalized PSD kernels; beta=beta_max*sigmoid(k*(K-gamma)). No claim of psychological conservation.

## Robust affective dynamics
Reference m*=m0+A*sin(omega*t+phi); deviation z=m-m*.
z''+2*zeta*omega0*z'+omega0^2*z=F(t).
Evaluate recovery to a tolerance band after bounded, terminating perturbations; finite observation does not prove global stability.

## Value-constrained personality
Candidate behavior set = intersection of value, factual and affective feasible sets. Dynamic personality selects within the set. Empty intersection is a conflict/abstention; observed violations remain evidence. Core values are relatively invariant, not necessarily immutable.

## Cognitive kernels and selective expansion
Separate human-understanding and world-understanding feature maps. Candidate direct-sum kernel K=K_H+K_W is PSD if both components are PSD. Fixed feature space and retained historical vectors yield nested spans. Regularized novelty score K(x,x)-k^T(G+lambda*I)^(-1)k is not a direct measure of growth.
Reject contradicted propositions, accept evidence-supported ones, retain unresolved hypotheses as intervals/sets. Novelty triggers review, not automatic belief acceptance. Corrected beliefs and historical memory must be distinct.

## Validation
Use author anchors, self-supervision and calibrated weak labels privately. Grouped and chronological holdouts, nested tuning, baseline comparisons, ablations, false exclusion, coverage and feasible-set width. No uncalibrated confidence claims. Prior proxy experiments do not establish semantic prediction validity. No empirical results are asserted in this public baseline.
