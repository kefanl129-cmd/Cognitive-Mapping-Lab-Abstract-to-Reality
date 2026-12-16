# I001 — Binary Demo Corruption and Recovery

Status: resolved and independently visible in Git history.

## Executive summary

Four modeling-demo assets existed in the repository but could not be opened reliably on GitHub. Their filenames and commits were present, which initially created a false impression that the deliverables had survived synchronization. Direct decoding showed that the files were damaged.

The incident was traced to binary `add/add` conflicts during a rebase. The conflicted commits had been skipped because equivalent paths already existed upstream, but path existence did not prove binary integrity. Valid source artifacts were subsequently recovered from the local build outputs, verified by SHA-256, committed, and pushed.

This record is intentionally retained. It demonstrates failure detection, correction, and evidence-based recovery rather than presenting the project as error-free.

## Impact

| Artifact | Damaged repository size | Restored size |
|---|---:|---:|
| `constraint_space_spring_demo.mp4` | 30,015 bytes | 1,436,464 bytes |
| `constraint_space_spring_preview.png` | 30,012 bytes | 128,809 bytes |
| `rational_affective_double_helix.mp4` | 30,015 bytes | 3,074,474 bytes |
| `rational_affective_helix_preview.png` | 30,013 bytes | 133,515 bytes |

The source code and mathematical models were unaffected. The failure was confined to published binary outputs and their usability as public demonstrations.

## Detection

The issue was detected after the assets appeared in Git history but could not be opened from GitHub. Validation then proceeded below the filename level:

1. inspect byte signatures and sizes;
2. decode the PNG previews;
3. compare repository artifacts with retained local build outputs;
4. verify exact equality after replacement using SHA-256.

The damaged PNG files contained recognizable PNG headers but failed image decoding. The two damaged MP4 files also contained plausible container headers, showing why extension and header checks alone were insufficient.

## Root cause

The immediate cause was unresolved semantic ambiguity around binary `add/add` conflicts during rebase. Git could identify conflicting paths but could not merge their media content.

The process failure was a weak acceptance criterion:

```text
path exists in the rebased branch
⇒ incorrectly treated as
artifact is valid and playable
```

The correct criterion is:

```text
path exists
+ expected size range
+ successful decode or playback probe
+ provenance/hash comparison when available
⇒ artifact accepted
```

## Recovery evidence

The valid build artifacts were copied back into the repository and compared byte-for-byte with their retained sources.

| Artifact | SHA-256 |
|---|---|
| `constraint_space_spring_demo.mp4` | `DC5425C56757BB6A54D32E881276382635BD1989FBB0B4F0A5E338195AEF2EBF` |
| `constraint_space_spring_preview.png` | `5AEA4C32EF3F3326B49DDEE13C87666BCE97E2538B324D1F3404976B976573FA` |
| `rational_affective_double_helix.mp4` | `B399E11AACE198DFC0ECD6B7DD1A3DF34868080C2161FAC6746F34414A0DBFC1` |
| `rational_affective_helix_preview.png` | `F26B362A7F65AB17FCC2B92043792310021410DBD69B275E2AB098B52F9C244A` |

Relevant Git evidence:

- affected demo introductions: `79bfa3a`, `14ab9b6`;
- first effective literary-video sample: `4b01981`;
- binary restoration: `e202c1e`.

GitHub's binary diff visibly preserves the transition from incomplete/transparent previews to restored visualizations. This is useful audit evidence, not repository noise.

## Corrective and preventive actions

- Treat binary conflicts as unresolved until media-level validation passes.
- Never infer artifact validity from filename, extension, commit presence, or magic bytes alone.
- Record expected byte size and SHA-256 for publishable generated assets.
- Decode PNG/JPEG previews after any rebase or conflict resolution.
- Probe MP4 duration, streams, dimensions, and codec before release when tooling is available.
- Keep generated source outputs until the remote version has been verified.
- Preserve incident records and corrective commits instead of rewriting history to appear flawless.

## Client-facing interpretation

The value of this incident is not that an error occurred. Its value is that the project provides a traceable answer to four questions important to an enterprise or commissioning party:

1. What failed?
2. Why did existing checks miss it?
3. What evidence proves the repair?
4. What changed to reduce recurrence?

An engineering portfolio becomes credible when it exposes this complete loop:

\[
\text{failure} \rightarrow \text{observation} \rightarrow \text{root cause}
\rightarrow \text{verified repair} \rightarrow \text{new control}
\]

Success is therefore represented as recoverability and learning, not as the absence of mistakes.

