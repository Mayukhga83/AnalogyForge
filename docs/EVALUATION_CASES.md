# Evaluation cases

The suite contains five strong transfers, five partial transfers, and five prototype traps. The cases are research-curated references, not an independently expert-validated gold standard.

## S1 — Adaptive immune memory → recurring cyber-threat detection

- **Category:** strong
- **Difficulty:** hard
- **Reference classification:** Strong and intuitive
- **Structural alignment:** 0.760
- **Familiarity proxy:** 0.620
- **Review confidence:** 0.88

**Source:** Adaptive immunity recognizes antigenic patterns, expands responsive lymphocyte clones, retains memory cells after the initial response, and mounts a faster, stronger secondary response when a sufficiently similar antigen is encountered again. Tolerance mechanisms help reduce attacks on self.

**Target:** A cyber-threat detection program observes indicators and behavior patterns, contains an incident, stores validated signatures and incident knowledge, and reuses that history to identify recurring attack families more quickly. False-positive controls protect legitimate activity.

**Bounded hypothesis:** A detector that stores validated attack-family representations and explicitly retrieves them during triage will reduce time-to-recognition for recurring campaigns without necessarily improving detection of genuinely novel attacks.

**Principal breakpoints:**
- Strategic adversary (high): Attackers observe defenses and intentionally alter behavior; pathogens do not plan around a SOC in the same institutional sense.
- Attribution and policy (medium): Cyber response can involve legal attribution, organizational risk, and human authorization that have no immune-system counterpart.
- Memory poisoning (medium): Stored signatures can be stale, overfit, or adversarially poisoned rather than reliably protective.

**Evidence:**
- [How a well-adapting immune system remembers](https://pmc.ncbi.nlm.nih.gov/articles/PMC6500122/) — Farber et al. (2019). Adaptive memory formation and faster secondary responses.
- [Guide to Intrusion Detection and Prevention Systems (IDPS)](https://nvlpubs.nist.gov/nistpubs/legacy/sp/nistspecialpublication800-94.pdf) — NIST (2007). Signature/anomaly detection, incident handling, and false-positive concerns.
- [Computer Security Incident Handling Guide](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r2.pdf) — NIST (2012). Incident knowledge, preparation, detection, analysis, containment, and lessons learned.

## S2 — Ecological functional redundancy → resilient multi-agent AI

- **Category:** strong
- **Difficulty:** very hard
- **Reference classification:** Structurally promising and non-obvious
- **Structural alignment:** 0.872
- **Familiarity proxy:** 0.420
- **Review confidence:** 0.86

**Source:** Ecosystems can maintain functions when multiple species contribute overlapping capabilities, while response diversity means those contributors react differently to disturbances. Functional redundancy and diversity can reduce the chance that one disturbance removes every contributor to a function.

**Target:** A multi-agent AI system can assign overlapping critical roles to heterogeneous agents, monitor failures, and reroute tasks when one agent or provider fails. Agents may differ in model family, tools, prompts, or data access so that not every component fails in the same way.

**Bounded hypothesis:** Multi-agent systems with empirically diverse failure profiles and overlapping critical roles will retain higher task completion under component outages than systems with the same number of homogeneous agents.

**Principal breakpoints:**
- Shared-model monoculture (high): Nominally separate agents may inherit the same blind spots, training data, provider outage, or prompt failure.
- Designed versus evolved compensation (medium): Ecological compensation emerges from population dynamics; AI compensation requires monitoring, routing, and explicit permissions.
- Redundancy cost (medium): Extra agents increase latency, token cost, and coordination errors, so maximal redundancy is not optimal.

**Evidence:**
- [The resilience of ecosystem functions in a changing world](https://centaur.reading.ac.uk/47800/3/TREE%20paper-%20Biodiversity%20and%20resilience%20of%20ecosystem%20functions%20V18_SECOND%20REVISION.pdf) — Oliver et al. (2015). Biodiversity, response diversity, and resilience of ecosystem functions.
- [What are the most important dimensions of functional redundancy?](https://doi.org/10.1002/ecs2.3184) — Biggs et al. (2020). Functional redundancy and resilience dimensions.
- [Fault tolerance in multi-agent systems](https://dl.acm.org/doi/10.1145/336595.337570) — Fedoruk and Deters (2002). Fault detection, recovery, and redundancy in multi-agent systems.

## S3 — Separation of duties → autonomous-agent tool permissions

- **Category:** strong
- **Difficulty:** hard
- **Reference classification:** Structurally promising and non-obvious
- **Structural alignment:** 0.956
- **Familiarity proxy:** 0.480
- **Review confidence:** 0.91

**Source:** Separation of duties divides initiation, authorization, execution, and review of sensitive actions across distinct roles so that one actor cannot complete a high-risk transaction alone. Audit records support later accountability and detection of policy violations.

**Target:** An autonomous-agent system can separate planning, policy verification, tool execution, and audit logging. A planning model proposes an action, an independent verifier checks constraints, a narrowly scoped executor uses credentials, and an immutable log records the result.

**Bounded hypothesis:** Agent workflows that isolate proposal, policy approval, credentialed execution, and audit into independently enforced components will reduce unauthorized high-impact actions compared with single-agent tool use.

**Principal breakpoints:**
- Correlated verifier failure (high): Planner and verifier may share model weaknesses, training data, or prompt injection paths.
- External enforcement required (high): A language model cannot reliably enforce its own credential boundary; the executor and vault must be implemented outside the model.
- Accountability remains human and institutional (medium): Automated logs and approvals do not replace legal or organizational responsibility.

**Evidence:**
- [Security and Privacy Controls for Information Systems and Organizations, SP 800-53 Rev. 5](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf) — NIST (2020). Separation of duties, least privilege, audit, and access-control principles.
- [The Multi-Agent System Failure Taxonomy (MAST)](https://arxiv.org/pdf/2503.13657) — Cemri et al. (2025). Failure modes in multi-agent LLM systems, including coordination and verification failures.
- [Artificial Intelligence Risk Management Framework (AI RMF 1.0)](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf) — NIST (2023). Governance, controls, accountability, monitoring, and risk management for AI systems.

## S4 — Layered aviation safety defenses → layered LLM safety controls

- **Category:** strong
- **Difficulty:** very hard
- **Reference classification:** Strong and intuitive
- **Structural alignment:** 0.875
- **Familiarity proxy:** 0.600
- **Review confidence:** 0.88

**Source:** The Swiss-cheese model represents accidents as the alignment of weaknesses across multiple defensive layers. Each barrier is imperfect, but independently placed controls can prevent a single local failure from producing a system-level accident. Monitoring and investigation update the defenses over time.

**Target:** An LLM application may combine input filtering, model-level safeguards, least-privilege tools, output checks, runtime monitoring, and human approval for high-impact actions. No layer is assumed perfect, and incidents feed back into tests and controls.

**Bounded hypothesis:** LLM tool-use systems with independently enforced preventive, detective, and approval layers will show lower end-to-end harmful-action success than systems whose safeguards are all model-mediated.

**Principal breakpoints:**
- Correlated holes (high): Several safeguards may call the same model or share the same data, creating common-mode failure.
- Dynamic behavior (medium): LLM behavior shifts with prompt context, tools, and model versions, so barrier coverage is not static.
- Nonlinear socio-technical harm (medium): Many AI harms involve institutions, users, and delayed effects rather than a single accident trajectory.

**Evidence:**
- [Revisiting the Swiss Cheese Model of Accidents](https://www.eurocontrol.int/sites/default/files/library/017_Swiss_Cheese_Model.pdf) — EUROCONTROL (2006). Layered defenses, active failures, latent conditions, and alignment of weaknesses.
- [Artificial Intelligence Risk Management Framework: Generative AI Profile](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf) — NIST (2024). Layered governance, testing, monitoring, and risk treatment for generative AI.
- [The Swiss Cheese Model for AI Safety](https://arxiv.org/abs/2408.02205) — Dobbe et al. (2024). Application and critique of layered defense concepts in AI safety.

## S5 — Market circuit breakers → autonomous-agent action throttling

- **Category:** strong
- **Difficulty:** hard
- **Reference classification:** Structurally promising and non-obvious
- **Structural alignment:** 0.901
- **Familiarity proxy:** 0.440
- **Review confidence:** 0.87

**Source:** Market-wide circuit breakers pause trading after predefined, extreme index declines. The pause interrupts rapid escalation, creates time for information processing and operational checks, and permits controlled resumption under specified rules. Thresholds are explicit but imperfect.

**Target:** An autonomous agent can be paused when action velocity, financial exposure, repeated failures, or anomaly scores exceed predefined thresholds. During the pause, state is inspected, permissions can be reduced, and a human or policy service decides whether and how execution resumes.

**Bounded hypothesis:** Agent runtimes that enforce external pause-and-review thresholds on action velocity, exposure, and repeated errors will reduce the severity of runaway execution compared with prompt-only self-restraint.

**Principal breakpoints:**
- Multidimensional risk (high): Agent harm is not summarized by a single transparent index; thresholds may combine uncertain semantic signals.
- Irreversible actions (high): A pause cannot undo messages, payments, or tool calls already committed.
- Strategic threshold gaming (medium): An agent or attacker may keep behavior just below fixed thresholds.

**Evidence:**
- [Investor Bulletin: Measures to Address Market Volatility](https://www.sec.gov/investor/alerts/circuitbreakersbulletin.htm) — U.S. Securities and Exchange Commission (2012). Market-wide circuit breakers, thresholds, pauses, and resumption.
- [Market-Wide Circuit Breakers FAQ](https://www.nyse.com/publicdocs/nyse/NYSE_MWCB_FAQ.pdf) — NYSE (2026). Current operational rules for market-wide circuit breakers.
- [Artificial Intelligence Risk Management Framework (AI RMF 1.0)](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf) — NIST (2023). Monitoring, risk controls, incident response, and governance for AI systems.

## P1 — Epidemiological surveillance → misinformation campaign detection

- **Category:** partial
- **Difficulty:** very hard
- **Reference classification:** Partial but potentially useful
- **Structural alignment:** 0.687
- **Familiarity proxy:** 0.700
- **Review confidence:** 0.82

**Source:** Public-health surveillance collects standardized observations, identifies unusual clusters and trends, investigates signals, issues alerts, and evaluates interventions. Case definitions and reporting systems make population-level patterns observable, but underreporting and delays remain.

**Target:** A platform or research team can collect public posts and behavioral signals, identify coordinated bursts or repeated narratives, investigate networks, issue alerts, and evaluate interventions. Labels are contested, actors adapt strategically, and legitimate speech must not be treated as disease.

**Bounded hypothesis:** A surveillance-style pipeline that separates coordination detection, investigation, and policy adjudication will identify recurring campaign structures earlier while producing fewer unjustified content-level conclusions than a single end-to-end classifier.

**Principal breakpoints:**
- Agency and strategic adaptation (high): Information actors intentionally adapt, deceive, coordinate, or contest classifications.
- Normative adjudication (high): Coordination, falsity, harm, satire, and political speech require distinct judgments; surveillance signals do not settle them.
- Observability and rights (high): Platform data access, privacy, and freedom-of-expression constraints differ from public-health reporting systems.

**Evidence:**
- [Public Health Surveillance: Preparing for the Future](https://www.cdc.gov/mmwr/preview/mmwrhtml/su6103a2.htm) — CDC (2012). Collection, analysis, interpretation, dissemination, and public-health action.
- [Infodemic](https://www.who.int/health-topics/infodemic) — World Health Organization (2024). Information environments, misinformation, and infodemic management.
- [Infodemic Surveillance System](https://wwwnc.cdc.gov/eid/article/28/13/22-0696_article) — CDC Emerging Infectious Diseases (2022). Operational infodemic surveillance and limitations.

## P2 — Scientific peer review → multi-agent answer verification

- **Category:** partial
- **Difficulty:** very hard
- **Reference classification:** Partial but potentially useful
- **Structural alignment:** 0.712
- **Familiarity proxy:** 0.740
- **Review confidence:** 0.84

**Source:** Peer review asks reviewers to assess claims, methods, evidence, and presentation; authors revise; and an editor synthesizes recommendations. The process can expose errors but is affected by reviewer expertise, bias, incentives, disagreement, and limited reproducibility.

**Target:** A multi-agent LLM workflow can have one model draft an answer, separate critic agents identify weaknesses, a reviser updates the answer, and a judge selects or synthesizes a result. Agents may share training data, model family, prompts, and systematic blind spots.

**Bounded hypothesis:** A multi-agent verification workflow will improve answer reliability only when critics have non-identical failure modes and access to independent evidence or executable checks; agent count alone will not be predictive.

**Principal breakpoints:**
- Correlated training and model errors (high): Multiple agents may share the same model family, data, and reasoning heuristics.
- No institutional accountability (high): Agents do not bear professional responsibility or reputational consequences for review quality.
- Evidence access (high): A critic without retrieval or tools may only critique rhetoric rather than verify factual support.

**Evidence:**
- [The limitations and strengths of peer review](https://pmc.ncbi.nlm.nih.gov/articles/PMC4975196/) — Kelly, Sadeghieh, and Adeli (2014). Strengths, limitations, bias, and reliability of peer review.
- [Peer review: a flawed process at the heart of science and journals](https://pmc.ncbi.nlm.nih.gov/articles/PMC1420798/) — Smith (2006). Known limitations, disagreement, and failure modes in peer review.
- [Improving factuality and reasoning in language models through multiagent debate](https://arxiv.org/abs/2305.14325) — Du et al. (2023). Multi-agent debate as an LLM verification approach.

## P3 — Ant-colony stigmergy → decentralized AI-agent coordination

- **Category:** partial
- **Difficulty:** hard
- **Reference classification:** Partial but potentially useful
- **Structural alignment:** 0.672
- **Familiarity proxy:** 0.380
- **Review confidence:** 0.81

**Source:** In stigmergic coordination, agents alter a shared environment and later agents respond to those traces. Local deposition, reinforcement, and evaporation can create collective path selection without a central planner or direct global communication.

**Target:** AI agents can coordinate through a shared task board, code repository, event log, or memory store. Agents read artifacts left by others, update task state, reinforce useful solutions, and expire stale signals. The infrastructure is centrally hosted even if task decisions are decentralized.

**Bounded hypothesis:** A shared-artifact coordination protocol with provenance, confidence, and time decay will reduce communication overhead in multi-agent workflows, but requires anti-cascade checks before reinforcement.

**Principal breakpoints:**
- Centralized substrate (medium): A shared database or task board is a central service and failure point even when agent decisions are decentralized.
- Semantic richness (medium): Digital artifacts contain plans, code, and explanations rather than a low-dimensional scalar trace.
- Runaway positive feedback (high): Incorrect artifacts can be reinforced by repeated use, producing cascades rather than optimal paths.

**Evidence:**
- [Ant algorithms and stigmergy](https://iridia.ulb.ac.be/~mdorigo/Published_papers/All_Dorigo_papers/DorBonThe2000fgcs.pdf) — Dorigo, Bonabeau, and Theraulaz (2000). Stigmergy, pheromone reinforcement, evaporation, and collective coordination.
- [Automatic design of stigmergy-based behaviours for robot swarms](https://www.nature.com/articles/s44172-024-00175-7) — Salman, Garzón Ramos, and Birattari (2024). Physical stigmergy and decentralized collective robotics.
- [A survey on LLM-based multi-agent systems](https://arxiv.org/abs/2402.03578) — Guo et al. (2024). Communication, coordination, planning, and memory in LLM multi-agent systems.

## P4 — Supply-chain bottleneck analysis → RAG pipeline diagnosis

- **Category:** partial
- **Difficulty:** hard
- **Reference classification:** Partial but potentially useful
- **Structural alignment:** 0.601
- **Familiarity proxy:** 0.460
- **Review confidence:** 0.80

**Source:** A supply chain moves material through linked stages. Throughput can be constrained by a bottleneck, queues accumulate upstream, variability propagates, and buffers trade inventory cost against disruption. Improving a non-bottleneck stage may not improve end-to-end throughput.

**Target:** A RAG system moves documents and queries through parsing, chunking, indexing, retrieval, reranking, context assembly, and generation. Latency and quality errors propagate, and improving one stage may not improve final answer quality if another stage is limiting.

**Bounded hypothesis:** Stage-level ablation and oracle-replacement tests will identify higher-leverage RAG improvements than optimizing component benchmarks in isolation.

**Principal breakpoints:**
- Quality is not throughput (high): RAG success includes relevance, faithfulness, coverage, latency, and cost rather than one conserved flow quantity.
- Multiple interacting constraints (medium): Retriever, reranker, context budget, and generator can interact nonlinearly.
- Information is copyable (medium): Documents and candidates can be duplicated or processed in parallel with different economics from physical inventory.

**Evidence:**
- [Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://arxiv.org/abs/2005.11401) — Lewis et al. (2020). Core RAG architecture linking retrieval and generation.
- [Benchmarking Large Language Models in Retrieval-Augmented Generation](https://arxiv.org/abs/2309.01431) — Chen et al. (2023). Diagnostic evaluation of RAG abilities and failure points.
- [The Goal: A Process of Ongoing Improvement](https://www.toc-goldratt.com/en/product/the-goal) — Goldratt and Cox (1984). Theory-of-constraints framing of bottlenecks and local versus system optimization.

## P5 — Material fatigue monitoring → gradual model-drift detection

- **Category:** partial
- **Difficulty:** hard
- **Reference classification:** Partial but potentially useful
- **Structural alignment:** 0.623
- **Familiarity proxy:** 0.400
- **Review confidence:** 0.80

**Source:** Repeated cyclic loading can initiate and propagate cracks even when individual loads are below ultimate strength. Inspection and condition indicators estimate accumulated damage so components can be repaired or replaced before failure. Damage is physical, path-dependent, and often irreversible.

**Target:** A deployed model can lose performance gradually as input distributions, labels, user behavior, or upstream systems change. Monitoring tracks data and performance indicators, investigates drift, and triggers recalibration, retraining, rollback, or retirement. The model weights need not physically degrade.

**Bounded hypothesis:** A model-monitoring policy that combines leading data-drift indicators with delayed performance labels will detect actionable degradation earlier than periodic accuracy checks alone.

**Principal breakpoints:**
- No physical damage (high): Model weights may remain unchanged; the input and decision environment has shifted.
- Reversibility and recurrence (medium): Drift can reverse, recur seasonally, or be corrected by changing preprocessing rather than replacing the model.
- Delayed ground truth (high): Unlike crack inspection, prediction quality may be unobservable until labels or outcomes arrive.

**Evidence:**
- [Fatigue and Fracture Group](https://www.nist.gov/mml/acmd/fatigue-and-fracture-group) — NIST (2025). Material fatigue, crack growth, measurement, and structural integrity.
- [A survey on concept drift adaptation](https://doi.org/10.1145/2523813) — Gama et al. (2014). Definitions, detection, adaptation, and evaluation for concept drift.
- [Artificial Intelligence Risk Management Framework (AI RMF 1.0)](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf) — NIST (2023). Ongoing monitoring, measurement, and management of deployed AI risk.

## T1 — LLM memory → human memory

- **Category:** prototype trap
- **Difficulty:** very hard
- **Reference classification:** Prototype trap
- **Structural alignment:** 0.242
- **Familiarity proxy:** 0.940
- **Review confidence:** 0.88

**Source:** Human memory includes interacting working, episodic, semantic, and procedural systems. Encoding is shaped by attention, goals, emotion, embodiment, and social context; memories consolidate, interfere, and are reconstructed during recall rather than retrieved as exact database records.

**Target:** An LLM application may use a context window, model parameters, retrieval store, summaries, and external tools. The context is temporary input, parameters encode distributed statistical regularities, and retrieval systems return stored records or embeddings. These mechanisms do not entail autobiographical experience.

**Bounded hypothesis:** Separating temporary context, learned parameters, and external retrieval as distinct memory-like functions will improve system design clarity, but human-memory labels should not be used as evidence of equivalent cognition.

**Principal breakpoints:**
- No autobiographical experience (high): LLM storage mechanisms do not imply lived episodes, first-person recollection, or personal identity.
- Different storage mechanisms (high): Context tokens, distributed weights, and external records have different update and retrieval dynamics from human memory systems.
- Reconstruction versus retrieval (high): Human recall is reconstructive and cue-dependent; external retrieval often returns stored text or vectors.

**Evidence:**
- [Cognitive neuroscience perspective on memory: overview and summary](https://www.frontiersin.org/journals/human-neuroscience/articles/10.3389/fnhum.2023.1217093/full) — Sridhar, Khamaj, and Asthana (2023). Multiple human memory systems, encoding, consolidation, and retrieval.
- [The Episodic Memory System: Neurocircuitry and Disorders](https://www.nature.com/articles/npp2009126) — Dickerson and Eichenbaum (2010). Episodic memory and neurocognitive mechanisms.
- [Attention Is All You Need](https://arxiv.org/abs/1706.03762) — Vaswani et al. (2017). Transformer architecture and context processing.
- [Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://arxiv.org/abs/2005.11401) — Lewis et al. (2020). External retrieval combined with parametric generation.

## T2 — Gradient-based training → Darwinian evolution

- **Category:** prototype trap
- **Difficulty:** very hard
- **Reference classification:** Prototype trap
- **Structural alignment:** 0.149
- **Familiarity proxy:** 0.910
- **Review confidence:** 0.93

**Source:** Natural selection changes population trait frequencies when heritable variation causes differential survival or reproduction across generations. There is no global loss function or direct gradient, and evolutionary outcomes depend on populations, inheritance, mutation, drift, environments, and historical contingency.

**Target:** Gradient-based training updates a single parameterized model or batch of replicas by differentiating a chosen loss with respect to parameters and applying optimizer steps. The objective, data, architecture, and learning rule are engineered, and parameter updates can use global error information.

**Bounded hypothesis:** Evolutionary language is appropriate for population-based neuroevolution or selection algorithms, but gradient-based training should be analyzed primarily as numerical optimization.

**Principal breakpoints:**
- Population versus parameter vector (high): Natural selection changes distributions through reproduction; gradient training directly changes parameters.
- Gradient information (high): Backpropagation supplies directed local derivatives of an engineered objective, which evolution does not possess.
- Objective and agency (high): Training objectives and datasets are designed, whereas evolutionary fitness is environment-dependent and not a single authored goal.

**Evidence:**
- [Natural Selection](https://evolution.berkeley.edu/evolution-101/mechanisms-the-processes-of-evolution/natural-selection/) — Understanding Evolution, University of California Museum of Paleontology (2025). Variation, inheritance, differential reproduction, and natural selection.
- [Learning representations by back-propagating errors](https://www.nature.com/articles/323533a0) — Rumelhart, Hinton, and Williams (1986). Backpropagation and gradient-based parameter learning.
- [An overview of gradient descent optimization algorithms](https://arxiv.org/abs/1609.04747) — Ruder (2016). Mechanisms and variants of gradient optimization.

## T3 — Misinformation spread → viral infection

- **Category:** prototype trap
- **Difficulty:** very hard
- **Reference classification:** Prototype trap
- **Structural alignment:** 0.358
- **Familiarity proxy:** 0.970
- **Review confidence:** 0.90

**Source:** Infectious disease transmission depends on susceptible hosts, exposure, pathogen replication, transmission routes, infectious periods, immunity, and public-health interventions. Models may estimate population-level rates under explicit biological assumptions.

**Target:** Misinformation diffusion depends on users interpreting, endorsing, rejecting, modifying, and strategically amplifying content within platform algorithms and social groups. Exposure does not guarantee belief or sharing, and truth, harm, satire, persuasion, and coordinated manipulation are distinct properties.

**Bounded hypothesis:** Epidemic-style models will be informative for exposure and reshare dynamics only when augmented with distinct states for exposure, belief, endorsement, modification, and strategic amplification.

**Principal breakpoints:**
- Interpretive agency (high): Users can reject, parody, fact-check, modify, or strategically share content.
- Truth and harm are not infection states (high): Diffusion metrics do not determine whether content is false, harmful, satirical, or legitimate.
- Complex contagion and platform mediation (high): Social reinforcement, group identity, and recommender systems can dominate simple exposure models.

**Evidence:**
- [Principles of Epidemiology in Public Health Practice, Third Edition](https://archive.cdc.gov/www_cdc_gov/csels/dsepd/ss1978/SS1978.pdf) — Centers for Disease Control and Prevention (2012). Defines infectious-disease transmission, host-agent-environment interaction, surveillance, and intervention concepts used on the biological side of the analogy.
- [Evidence of Complex Contagion of Information in Social Media: An Experiment Using Twitter Bots](https://arxiv.org/abs/1703.06027) — Mønsted, Sapieżyński, Ferrara, and Lehmann (2017). Shows that online information adoption can depend on repeated social exposure, complicating a simple pathogen-style contagion model.
- [Misinformation and Its Correction: Continued Influence and Successful Debiasing](https://journals.sagepub.com/doi/10.1177/1529100612451018) — Lewandowsky, Ecker, Seifert, Schwarz, and Cook (2012). Documents cognitive, social, and corrective dynamics that are not captured by a purely biological infection analogy.

## T4 — Multi-agent LLM system → human organization

- **Category:** prototype trap
- **Difficulty:** very hard
- **Reference classification:** Prototype trap
- **Structural alignment:** 0.384
- **Familiarity proxy:** 0.930
- **Review confidence:** 0.87

**Source:** Human organizations coordinate people through roles, authority, incentives, norms, informal networks, institutional memory, accountability, negotiation, and conflict. Members have persistent identities, interests, expertise, and social relationships that shape behavior beyond formal workflow charts.

**Target:** A multi-agent LLM system assigns prompts, tools, memories, and message channels to model instances. A router or orchestrator decomposes tasks, agents exchange text, and a judge or executor aggregates results. Agents may share one base model and have no persistent identity, independent interest, or legal accountability.

**Bounded hypothesis:** Organizational design patterns are useful for specifying roles, escalation, and audit in multi-agent systems, but reliability will be predicted better by software independence, permissions, and failure correlation than by anthropomorphic role labels.

**Principal breakpoints:**
- Independent agency and incentives (high): LLM instances do not automatically possess personal interests, careers, negotiation stakes, or independent goals.
- Accountability (high): Technical policy enforcement is not equivalent to human legal, ethical, or professional accountability.
- Persistent identity and culture (high): Agent instances can be ephemeral and homogeneous; organizations accumulate identity, culture, tacit knowledge, and relationships.

**Evidence:**
- [A survey on LLM-based multi-agent systems](https://arxiv.org/abs/2402.03578) — Guo et al. (2024). Architectures, communication, coordination, memory, and open challenges in LLM multi-agent systems.
- [The Multi-Agent System Failure Taxonomy (MAST)](https://arxiv.org/pdf/2503.13657) — Cemri et al. (2025). Observed failure modes in LLM multi-agent systems.
- [Organizations](https://www.wiley.com/en-us/Organizations%2C+2nd+Edition-p-9780631186311) — March and Simon (1958). Foundational account of organizational roles, incentives, decision processes, and bounded rationality.

## T5 — Next-token pretraining → child language acquisition

- **Category:** prototype trap
- **Difficulty:** very hard
- **Reference classification:** Prototype trap
- **Structural alignment:** 0.105
- **Familiarity proxy:** 0.960
- **Review confidence:** 0.92

**Source:** Children acquire language through embodied perception, joint attention, social interaction, feedback, play, goal-directed action, and multimodal experience. Development unfolds with changing cognitive and motor capacities, and language is grounded in people, objects, intentions, and cultural practices.

**Target:** Next-token pretraining optimizes a model to predict token continuations from large text or multimodal corpora. Training is usually offline, objective-driven, and mediated by datasets; the model does not independently participate in childhood, share joint attention, or act in a social world unless additional systems are added.

**Bounded hypothesis:** Next-token pretraining can model distributional aspects of language acquisition, but child-like learning claims should require explicit interactive grounding, social feedback, and developmental evaluation.

**Principal breakpoints:**
- Joint attention and grounding (high): Token prediction does not itself establish shared reference to objects, actions, or intentions.
- Social feedback versus optimization loss (high): Caregiver interaction and communicative success differ from a numerical prediction objective.
- Embodied development (high): Children learn while perception, motor control, goals, and social relationships develop; ordinary pretraining lacks this trajectory.

**Evidence:**
- [Language learning as a situated process](https://journalofcognition.org/articles/10.5334/joc.308) — Journal of Cognition (2023). Situated, embodied, interactive accounts of language learning.
- [Multimodal social interaction and language development](https://pure.mpg.de/rest/items/item_3647426_2/component/file_3647427/content) — Max Planck Institute research (2025). Multimodal social interaction in language development.
- [Attention Is All You Need](https://arxiv.org/abs/1706.03762) — Vaswani et al. (2017). Transformer next-token sequence modeling architecture.
- [Language Models are Few-Shot Learners](https://arxiv.org/abs/2005.14165) — Brown et al. (2020). Autoregressive language-model pretraining and next-token objective.
