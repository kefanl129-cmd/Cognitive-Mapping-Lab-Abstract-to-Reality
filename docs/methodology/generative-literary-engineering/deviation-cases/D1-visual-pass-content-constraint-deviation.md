# D1 — Visual Target Pass, Content-Constraint Deviation

Status: retained as a deviation sample on 2026-12-15. Author judgment: **画面完成目标，而内容约束偏离**.

## Scope

D1 evaluates the 45.79-second Jianying timeline `FinalChapterValidation_v01`, assembled as a low-cost whole-chapter sample for *Final Chapter: Spring, Summer, Autumn, Winter*. Generated media is not committed.

This is useful evidence, but **not** a chapter-faithful valid sample. Visual realism and restrained rendering pass while narrative constraint fidelity fails.

## Decision matrix

| Gate | Observation | Decision |
|---|---|---|
| Live-action visual form | Continuous human motion; no photo slideshow or anime | Pass |
| Visual atmosphere | Restrained, low-saturation, non-advertising treatment | Pass |
| Overrendering control | No unsupported melodramatic climax observed | Pass |
| Chapter event coverage | Four anchors omit major causal steps | Fail |
| Character/action fidelity | Generic movement replaces source-specific actions | Fail |
| Dialogue fidelity | Only two station lines remain | Fail |
| Rendered subtitle integrity | Stored text passed; composited glyphs not objectively verified | Not verified |
| Whole-chapter acceptance | Content deviation exceeds the permitted error bound | Reject |

## Content deviations

1. **Waseda:** diary writing, Lu Zhiang memory, summer campus walk and financial/boundary reflection are replaced by generic academic-interior movement.
2. **Narita station:** return and handover remain, but the 300-yen shortage, exchange instruction, 500-yen discovery, distance choice, late return and promise setup are absent. The resolution lacks its causal chain.
3. **Dawn couple:** stretching, the wife's light hit and extended dialogue are replaced by a couple walking at dawn.
4. **Chapter structure:** the diary/memory frame, financial-model reflection, seasonal recurrence and four-season structure are insufficiently represented.

## Production trace

- Duration 45.79 seconds; 16:9
- Seedance 2.0 Mini, 480p
- Two new paid generations, one attempt each, no retries
- 28.79 seconds of reused station material
- Sequence: Waseda interior → station walking → station handover → Narita dawn
- Exact credit charge was not returned; no numeric cost is inferred

## Methodological result

`visual completion != content-constraint satisfaction`

Future chapter assembly must admit only bounded scenes whose hard facts, causal links, observable actions and required dialogue pass independently. Visual quality cannot compensate for missing narrative evidence.

Machine-readable trace: `D1-visual-pass-content-constraint-deviation.json`.
