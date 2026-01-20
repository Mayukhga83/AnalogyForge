# Research basis

AnalogyForge is inspired by **From Prototypical to Relational: How LLMs Navigate Complex Analogies** by Mayukh Das and Wolf-Tilo Balke.

## Core research distinction

The paper studies analogy questions in which every target option is semantically plausible. Instead of assuming one universal answer, it evaluates candidates with three complementary semantic measures:

1. **Ranked relational overlap** — the overlap of salient, ranked relations between the source and target pairs.
2. **Context-embedding similarity** — similarity between relational contexts derived from text.
3. **Prototypicality** — whether the target is a familiar or representative example of the source relation.

## Finding translated into the project

The reported experiments show that models generally perform better on contextual and prototypical measures than on fine-grained relational overlap. Rationale analysis also finds that fluent explanations may omit the decisive relations and behave as post-hoc justifications.

AnalogyForge operationalizes these observations through:

- independent source and target graph extraction;
- relation salience and typed direction;
- deterministic structural scoring;
- a separate context-similarity score;
- a familiarity/prototypicality proxy;
- rationale claims linked to mapping IDs;
- explicit analogy breakpoints;
- relation ablation;
- counter-analogy generation;
- bounded hypothesis synthesis.

## Paper data included in the repository

`data/paper_model_results.csv` contains the model accuracy values used by the Method and Architecture page to visualize the paper’s comparison across relational overlap, context embedding, and prototypicality under knowledge-enhanced prompting.
