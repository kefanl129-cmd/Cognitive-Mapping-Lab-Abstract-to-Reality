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
