# AnalogyForge architecture

## Design objective

The system must distinguish structural transfer from contextual or prototypical resemblance while remaining small enough to run on Streamlit Community Cloud.

## Pipeline

```text
Source mechanism + target problem + goal
                    |
                    v
      Low-cost candidate generator
      gpt-5.4-mini / gpt-5.4-nano
                    |
          exactly 3 candidates
                    |
                    v
   Low-cost independent graph extraction
   and relation mapping with structured output
                    |
                    v
       High-precision analogy critic
                 gpt-5.4
        /           |             \
 breakpoints   rationale audit   hypothesis
                    |
                    v
       text-embedding-3-small
       source/target context score
                    |
                    v
      Deterministic Python scoring
                    |
                    v
     Streamlit visualizations + exports
```

## Why the graph is extracted independently

The source and target are modeled before the mapping is interpreted. This reduces the tendency to rewrite the target so that it artificially resembles the source.

## Why the structural score is deterministic

The LLM classifies and explains individual mappings, but Python aggregates them. This makes the score traceable to:

- source-relation salience;
- mapping type;
- mapping confidence;
- preserved or reversed direction.

## Why there is no agent framework

The workflow is staged and inspectable, but it does not require LangChain, CrewAI, or another orchestration framework. Direct SDK calls reduce dependencies and keep the execution path clear for reviewers.

## State flow

Streamlit session state stores:

- the current source, target, and goal;
- the three generated candidates;
- the selected full analysis;
- the latest single-case evaluation result.

Curated reference cases are loaded from JSON. Evaluation run files are saved only when a live evaluation is explicitly run.

## Structured contracts

Pydantic schemas define:

- `CandidateAnalogy`
- `DomainGraph`
- `Relation`
- `RelationMapping`
- `Breakpoint`
- `RationaleClaim`
- `Hypothesis`
- `AuditAnalysis`
- `EvaluationCase`
- `EvaluationJudgement`

## Visualization architecture

- Plotly: semantic profile, surface–structure map, relation ablation, evaluation map, paper result comparison.
- PyVis: interactive source-target mapping graph.
- Streamlit tables: mappings, rationale grounding, raw relations, breakpoint matrix, evaluation results.
