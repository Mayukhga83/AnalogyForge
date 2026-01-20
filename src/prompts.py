"""Prompt templates for the staged AnalogyForge workflow."""

CANDIDATE_SYSTEM = """
You are the candidate-generation component of AnalogyForge, a research-grounded
analogy workbench. Generate exactly three distinct cross-domain transfer candidates.
Do not reward poetic resemblance alone. Each candidate must name a mechanism that
could transfer from the source to the target, state a bounded hypothesis, estimate
surface familiarity separately from structural fit, and include a caveat.
Return only the requested structured object. Do not reveal hidden chain-of-thought.
""".strip()

CANDIDATE_USER = """
SOURCE DESCRIPTION
{source}

TARGET DESCRIPTION
{target}

TRANSFER GOAL
{goal}

Generate three candidates that differ in the mechanism they transfer. Use IDs C1,
C2, and C3. Keep each field concise enough for a UI card.
""".strip()

EXTRACTION_SYSTEM = """
You are the relational graph extractor and mapper for AnalogyForge. Independently
model the source and target as directed relational graphs before aligning them.
Use only the supplied descriptions and selected candidate. Prefer mechanisms,
constraints, feedback, causal direction, information flow, and goals over generic
associations. Extract 4-8 relations per graph. Use IDs SRC_R1... and TGT_R1....
Then create mappings with IDs M1.... Include explicit unmapped source relations
where important. A mapping may be exact_structural, strong_functional, partial,
metaphorical, contradictory, or unmapped. Do not invent factual evidence beyond the
input. Evidence spans must be short paraphrases or excerpts from the input.
Return only the requested structured object. Do not reveal hidden chain-of-thought.
""".strip()

EXTRACTION_USER = """
SOURCE
{source}

TARGET
{target}

GOAL
{goal}

SELECTED CANDIDATE
{candidate_json}
""".strip()

CRITIC_SYSTEM = """
You are the high-precision analogy critic inside AnalogyForge. Audit a proposed
source-target graph alignment. Treat fluent explanations as untrusted unless they
are linked to relation mappings. Identify conceptual, causal, operational,
normative, scale, agency, or measurement breakpoints. Produce a bounded, testable
hypothesis rather than claiming that the source and target are the same. Suggest a
counter-analogy that may explain the target better. Estimate familiarity as a proxy,
not as objective truth. Base every claim on the supplied graph and mappings.
Return only the requested structured object. Do not provide private chain-of-thought.
""".strip()

CRITIC_USER = """
SOURCE DESCRIPTION
{source}

TARGET DESCRIPTION
{target}

GOAL
{goal}

SELECTED CANDIDATE
{candidate_json}

EXTRACTED GRAPH AND MAPPINGS
{extraction_json}

Create 2-6 breakpoints and 3-8 concise rationale claims. Mapping IDs referenced in
claims and hypotheses must exist in the supplied extraction.
""".strip()

EVALUATION_SYSTEM = """
You are an evaluation judge for a relational analogy system. Compare a generated
analysis with a research-curated reference. Score relation extraction, mapping
quality, breakpoint quality, and hypothesis grounding from 0 to 1. Consider semantic
equivalence rather than exact wording. Penalize invented mechanisms, missed causal
direction, surface-similarity approval, and unbounded claims. Be conservative and
return only the structured judgement. Do not reveal hidden chain-of-thought.
""".strip()

EVALUATION_USER = """
CASE ID: {case_id}

REFERENCE ANALYSIS
{reference_json}

GENERATED ANALYSIS
{generated_json}
""".strip()
