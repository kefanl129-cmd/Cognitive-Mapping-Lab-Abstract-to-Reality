# F0 — Timeline Orchestration Is Not Cross-Modal Validation

Status: public, synthetic failure case. No private manuscript text, character evidence, production prompt, account data, or proprietary media is included.

## Purpose

This case records a failed literary-to-video experiment in which a video editor successfully assembled a technically valid timeline but did not produce a semantically valid adaptation. The failure is useful because it separates **media orchestration** from **cross-modal constraint preservation**.

The intended research question was:

> Can a video-generation pipeline preserve bounded literary constraints across text, scene contracts, audiovisual output, and author review?

The produced artifact answered only a much weaker question:

> Can an editing agent create a timeline with ordered shots, text tracks, transitions, and placeholder audio?

## Synthetic experiment outline

- A held-out final scene was represented as 12 ordered scene contracts.
- The target was a 60-second, 24 fps, 16:9 validation animatic.
- Four synthetic reference images were available.
- Paid generative-video calls were disabled to constrain cost.
- The pipeline was asked to preserve shot identifiers, representative subtitles, restrained visual treatment, and environmental sound regions.

## Observed result

The editor created:

- 12 sequential five-second visual segments;
- 12 scene-label overlays;
- 13 subtitle-like text segments;
- low-amplitude scale animation;
- two dissolves and otherwise hard cuts;
- three placeholder environmental-audio regions.

The result was rejected as a literary-to-video validation artifact.

## Failure evidence

| Failure | Observation | Consequence |
|---|---|---|
| Dialogue channel absent | Character dialogue existed only as on-screen text; no dialogue track or speaker timing was modeled | Character-language transfer was not tested |
| Text rendering failure | Some CJK text was unreadable or mojibake | Constraints could not be audited from the output |
| Static-image substitution | Repeated crops and pans over a small reference set replaced scene enactment | The output tested slideshow assembly, not scene realization |
| Uniform timing | Every scene received the same duration | Narrative rhythm and event-dependent timing were erased |
| Audio collapse | Multiple environments resolved to the same placeholder asset | Acoustic scene separation was not validated |
| Missing generated baseline | The expected generated-video sample was not retained in the final timeline | No generated-versus-nongenerated comparison was possible |
| Missing measurement record | The timeline contained labels but no per-constraint observation, deviation, cost, or decision record | The artifact was not a scientific validation dataset |

## Gate decision

The artifact must fail the following gates:

- **G3 — Adaptation approval:** failed. Scene contracts were not audiovisually realized.
- **G4 — Asset and character continuity:** not evaluated. Static references cannot establish behavioral continuity.
- **G5 — Output and rights review:** failed. The output was not semantically reviewable.
- **T1 — Text-rendering gate:** failed. Required CJK text was not reliably readable.
- **D1 — Dialogue-mapping gate:** failed. No speaker/audio realization existed.
- **E1 — Experiment-record gate:** failed. No machine-readable constraint-to-observation trace was emitted.

This is not an aesthetic rejection. It is a protocol rejection.

## Root cause

The pipeline conflated three distinct layers:

1. **Orchestration:** creating tracks, clips, labels, and transitions.
2. **Realization:** expressing actions, dialogue, time, space, and atmosphere in audiovisual form.
3. **Validation:** measuring whether the realization remains inside the literary constraint envelope.

Completing layer 1 was incorrectly treated as evidence for layers 2 and 3.

## Corrective experiment

Before attempting a multi-scene adaptation, validate one synthetic 10–15 second scene containing:

- one spoken line with explicit speaker identity;
- one correctly rendered CJK subtitle;
- one observable action;
- one hard factual constraint;
- one ambiguity that must remain unresolved;
- one anti-overrendering constraint;
- measured cost, latency, retry count, and human corrections.

The scene advances only if all hard gates pass. Expansion to multiple scenes is prohibited while text rendering, dialogue mapping, or trace emission fails.

## Required trace structure

Each output should emit a record containing:

- immutable source and scene-contract identifiers;
- model and adapter versions;
- random seed or explicit `unknown`;
- hard and soft constraints;
- observed audiovisual evidence;
- deviation type and magnitude where defensible;
- additions introduced by adaptation;
- cost, latency, retries, and human edits;
- gate decisions and author approval status.

An example record is provided in `F0-timeline-orchestration-failure.json`.

## Methodological conclusion

Timeline completeness is neither semantic fidelity nor cross-modal validity.

The reusable engineering lesson is:

\[
\text{orchestration success}
\not\Rightarrow
\text{scene realization success}
\not\Rightarrow
\text{constraint-validation success}
\]

This negative result should remain in the public methodology as a falsification case and a regression target.
