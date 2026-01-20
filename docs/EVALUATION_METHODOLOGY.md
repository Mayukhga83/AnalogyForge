# Evaluation methodology

## Purpose

The evaluation suite tests whether AnalogyForge can distinguish a structurally defensible transfer from a familiar but weak analogy. It is diagnostic rather than statistically conclusive.

## Composition

The suite contains 15 cases:

- 5 **strong** analogies with several high-salience structural mappings.
- 5 **partial** analogies that support a bounded hypothesis but contain major breakpoints.
- 5 **prototype traps** with high familiarity or contextual similarity and weak mechanism-level correspondence.

## Curation protocol

Each source and target was described independently before mapping. For each side, the curation process recorded:

1. entities and a concise mechanism summary;
2. 4–8 directed relations;
3. relation type and salience;
4. evidence sources;
5. source-target mappings and direction preservation;
6. at least two analogy breakpoints;
7. rationale claims linked to mapping IDs;
8. a counter-analogy;
9. a bounded transfer hypothesis and suggested test.

## Evidence policy

The reference cases use peer-reviewed research, standards, institutional publications, scholarly books, and authoritative technical material. URLs and the exact role of each source are stored in `data/evaluation_cases.json`.

## Status of the references

The cases are **research-curated references**, not an independently expert-validated gold standard. They are intended to make the system inspectable and to support error analysis. Before using them as a formal published benchmark, an independent review and inter-annotator study should be added.

## Model policy

- Candidate generation and graph extraction: `gpt-5.4-mini` by default, with `gpt-5.4-nano` as the cheaper option.
- Internal analogy critic: `gpt-5.4`.
- Evaluation judge: `gpt-5.4`.
- Context embeddings: `text-embedding-3-small`.

## Metrics

The GPT-5.4 evaluation judge scores:

- relation extraction;
- mapping quality;
- breakpoint quality;
- hypothesis grounding;
- final classification agreement.

The application separately calculates deterministic metrics for structural alignment, coverage, direction consistency, rationale groundedness, and relation ablation.

## Reproducibility metadata

Every generated analysis stores model IDs, prompt version, scoring version, and embedding model. Evaluation runs are written to `data/evaluation_runs/`.
