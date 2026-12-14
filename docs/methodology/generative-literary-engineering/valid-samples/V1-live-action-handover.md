# V1 — First Effective Live-Action Constraint Sample

Status: author accepted on 2026-12-14. This record contains no generated media, private production prompt, account identifier, or character-model evidence chain.

## Purpose

V1 is the first output accepted as an effective literary-to-video constraint sample after the F0 timeline-orchestration failure. It tests one bounded scene instead of attempting a complete chapter: a young man returns to a station at night and hands a small object to a middle-aged uniformed worker.

The artifact is a 12.04-second, 16:9, 480p AI-generated live-action clip produced with Seedance 2.0 Mini. The approved edit is retained in the Jianying timeline `LiveActionValidation_v01`; the media itself is not committed to this public repository.

## Why it qualifies

| Constraint | Observation | Decision |
|---|---|---|
| Scene realization | People enact a continuous return-and-handover event | Pass |
| Observable hard fact | The object is transferred and received | Pass |
| Text rendering | Two Japanese/Chinese subtitle segments were readable in author preview | Pass by author preview |
| Anti-overrendering | Performance remained restrained and did not add a melodramatic confrontation | Pass by author review |
| Static-image exclusion | The scene is live-action motion, not a pan/zoom slideshow | Pass |

This is an effective sample because the audiovisual output realizes a bounded event that can be checked against a scene contract. It is not accepted merely because a timeline exists.

## Subtitle observation

- 00:05.0–00:07.5 — `約束します（我遵守约定）`
- 00:07.5–00:10.0 — `お待たせしました（让您久等了）`

The subtitles were created manually to avoid the earlier mojibake path.

## Open measurements

V1 does not claim more than was observed:

- precise lip synchronization was not verified frame by frame;
- spoken-dialogue mapping was not verified;
- cross-scene character continuity cannot be evaluated from one scene;
- the exact Jianying-credit charge was not returned, although the generation operated under a 3,000-credit ceiling;
- model seed and exact generation latency remain unknown.

These are open measurements, not silently imputed passes.

## Methodological result

V1 establishes the minimum viable experimental unit:

\[
\text{one scene contract}
\rightarrow
\text{continuous audiovisual realization}
\rightarrow
\text{constraint observations}
\rightarrow
\text{bounded author approval}
\]

Future samples should preserve this unit, add verified speech and cost telemetry, and expand only after each bounded scene passes its hard gates.

The machine-readable trace is stored in `V1-live-action-handover.json`.
