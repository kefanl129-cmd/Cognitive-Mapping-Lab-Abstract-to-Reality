# Final Chapter RAG Derivatives

This directory contains immutable-source derivatives for the first real-text Context Sovereignty experiment.

- `chunks.json`: verbatim event, dialogue, memory and reflection chunks.
- `graph.json`: partial-order and semantic relations, protected evidence nodes, and the known D1 visual shortcut.
- `validate.py`: verifies unique IDs, graph integrity and that every chunk is an exact substring of the source.

The source remains at `../../source-text/最终章_春夏秋冬.md` and is not modified by this pipeline.

## Validation

    python validate.py

The next experiment compares frequency-first retrieval against evidence-and-poset retrieval using these same nodes.

## Retrieval comparison

`compare_retrieval.py` compares surface-first, evidence-first, and path-aware
retrieval under the same character budget. See `retrieval-comparison.md` for
assumptions and falsification conditions.

    python compare_retrieval.py

## Controlled compression error model

`compression_error.py` tests whether the complete N01-N12 causal path can fit
within 220 characters and reports a multidimensional semantic-loss vector. See
`compression-error-model.md`; machine-readable output is stored in
`compression-error-results.json`.

## Blinded generation comparison

`blind_generation_test.py` prepares an anonymous full-context versus compressed-context
generation test. Keep `blind-reveal.local.json` away from the evaluator until scores
are frozen. See `blind-generation-protocol.md`.

`run_blind_generation.py` executes both packets repeatedly against one fixed,
explicitly configured compatible endpoint while recording failures and usage.
The first completed private local loop used the already installed `qwen2.5:7b`.
Its frozen scores, revealed comparison, raw generations and bounded author
assessment are documented in `results/qwen2.5-7b-local/`.
