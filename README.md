# AnalogyForge

## Relational Hypothesis Generation and Analogy Validation Workbench

AnalogyForge is an interactive LLM reasoning workbench for generating, inspecting, and stress-testing cross-domain analogies. It is designed for situations where an analogy may be useful for research ideation, technical design, failure analysis, or explanation—but where surface resemblance alone is not enough.

The application converts a source mechanism and a target problem into directed relational graphs, maps the mechanisms between them, calculates inspectable diagnostic scores, identifies where the transfer breaks, proposes a counter-analogy, and produces a bounded hypothesis with a suggested test.

The project is inspired by the paper **“From Prototypical to Relational: How LLMs Navigate Complex Analogies”** by Mayukh Das and Wolf-Tilo Balke: https://aclanthology.org/2025.inlg-main.28/. The paper distinguishes three semantic perspectives that can lead to different analogy answers:

- ranked relational overlap;
- contextual embedding similarity;
- prototypicality.

AnalogyForge turns that research distinction into an applied reasoning system. Structural alignment, context similarity, and familiarity are deliberately kept separate rather than compressed into a single opaque “analogy quality” score.

---

## What the application does

A visitor can describe:

1. a **source mechanism**, such as ecological functional redundancy;
2. a **target problem**, such as resilient multi-agent AI design;
3. a **transfer goal**, such as generating a testable architecture hypothesis.

AnalogyForge then:

1. generates exactly three competing transfer candidates;
2. extracts independent directed relation graphs for source and target;
3. aligns relations as exact, strong, partial, metaphorical, contradictory, or unmapped;
4. uses a high-performing internal critic to identify breakpoints and unsupported claims;
5. calculates deterministic structure, coverage, directionality, and groundedness metrics;
6. compares relational contexts through embeddings;
7. generates a counter-analogy and a bounded hypothesis;
8. supports relation ablation and directionality stress tests;
9. exports the analysis as Markdown, JSON, and CSV.

The interface also contains a **15-case research-curated evaluation suite** with:

- 5 structurally strong transfers;
- 5 partial but potentially useful transfers;
- 5 high-familiarity prototype traps.

---

## Main pages

### 1. Forge an Analogy

Choose a curated case or enter a custom source and target. Custom live analysis uses a low-cost model to generate three candidate mechanisms. One selected candidate can then be passed through the full audit.

### 2. Inspect the Mapping

Inspect:

- source and target relation graphs;
- interactive cross-domain mapping edges;
- relation salience and confidence;
- semantic lens scores;
- analogy breakpoints;
- rationale grounding;
- bounded transfer hypothesis;
- counter-analogy;
- model and prompt trace.

### 3. Stress-Test the Analogy

Run deterministic tests without another API request:

- remove one source relation and recalculate structural alignment;
- inspect whether causal and temporal direction is preserved;
- compare the selected analogy with the generated counter-analogy;
- review the breakpoint severity matrix.

### 4. Research Evaluation

Explore all 15 curated cases, load their reference analyses, run a selected case through the live pipeline, and have the result judged against the reference by the internal evaluation model.

### 5. Method and Paper

Review the research foundation, paper results, model policy, graph ontology, deterministic scoring formula, evaluation design, and limitations.

---

## Model policy

AnalogyForge deliberately separates low-cost public testing from high-value internal reasoning.

| Pipeline stage | Default model | Purpose |
|---|---|---|
| Candidate generation | `gpt-5.4-mini` | Generate three candidate transfers |
| Optional cheaper candidate generation | `gpt-5.4-nano` | Lowest-cost public testing option |
| Graph extraction and relation mapping | Selected mini/nano model | Produce structured source and target graphs |
| Internal analogy critic | `gpt-5.4` | Breakpoints, rationale audit, counter-analogy, hypothesis |
| Evaluation judge | `gpt-5.4` | Compare generated analyses with curated references |
| Context similarity | `text-embedding-3-small` | Embed source and target relation contexts |

The public interface does not expose the internal critic or judge model selector. This reserves the more capable model for the reasoning stages where quality matters most.

Official model documentation:

- https://developers.openai.com/api/docs/models/gpt-5.4-mini
- https://developers.openai.com/api/docs/models/gpt-5.4-nano
- https://developers.openai.com/api/docs/models/gpt-5.4

---

## Owner API-key design

The application uses the project owner’s OpenAI API key. Visitors are not asked to provide a key.

Locally, the key is read from `.env`. On Streamlit Community Cloud, it is read from the app’s secrets configuration.

The repository intentionally does **not** include:

- visitor API-key entry;
- built-in usage quotas or rate limiting;
- a separate caching/privacy architecture.

Because public visitors can trigger calls billed to the owner, use a dedicated OpenAI project key and monitor API usage in the OpenAI dashboard.

Never commit `.env` or `.streamlit/secrets.toml`.

---

## Tech stack

### Front end

- **Streamlit** for the multipage application and session workflow
- **Custom CSS** for the visual design
- **Plotly** for semantic profiles, candidate maps, ablation charts, and evaluation visualizations
- **PyVis** for the interactive relational mapping graph

### LLM and semantic layer

- **OpenAI Responses API**
- **OpenAI Structured Outputs** with Pydantic schemas
- **OpenAI Embeddings API**
- **Tenacity** for retry handling

### Data and scoring

- **Pydantic** for validated pipeline contracts
- **Pandas** and **NumPy**
- deterministic Python scoring for structure, coverage, direction, groundedness, risk, and ablation
- JSON reference cases and CSV paper-result data

### Quality and reproducibility

- **Pytest**
- prompt and scoring version fields
- model trace stored in every analysis
- CLI evaluation runner

The project intentionally avoids local transformer models, Neo4j, a vector database, and heavy agent frameworks so that it remains lightweight enough for Streamlit Community Cloud.

---

## Repository structure

```text
AnalogyForge/
├── app.py
├── pages/
│   ├── 1_Forge_an_Analogy.py
│   ├── 2_Inspect_the_Mapping.py
│   ├── 3_Stress_Test_the_Analogy.py
│   ├── 4_Research_Evaluation.py
│   └── 5_Method_and_Paper.py
├── src/
│   ├── config.py
│   ├── data_loader.py
│   ├── evaluation.py
│   ├── exports.py
│   ├── openai_client.py
│   ├── pipeline.py
│   ├── prompts.py
│   ├── schemas.py
│   ├── scoring.py
│   ├── state.py
│   └── ui.py
├── visualizations/
│   ├── charts.py
│   └── graph_view.py
├── data/
│   ├── evaluation_cases.json
│   ├── paper_model_results.csv
│   └── evaluation_runs/
├── docs/
│   ├── ARCHITECTURE.md
│   ├── EVALUATION_CASES.md
│   └── EVALUATION_METHODOLOGY.md
├── scripts/
│   ├── run_evaluation.py
│   └── validate_project.py
├── tests/
├── .streamlit/config.toml
├── .env.example
├── requirements.txt
└── README.md
```

---

# Run in VS Code on Windows

## 1. Install Python 3.12

Check that Python 3.12 is available:

```powershell
py -3.12 --version
```

If the command fails, install Python 3.12 and enable the option to add Python to PATH.

## 2. Open the folder in VS Code

In VS Code:

1. Select **File → Open Folder**.
2. Open the `AnalogyForge` folder.
3. Open **Terminal → New Terminal**.

## 3. Create a virtual environment

```powershell
py -3.12 -m venv .venv
```

Activate it:

```powershell
.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, run this once in the current terminal:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.venv\Scripts\Activate.ps1
```

## 4. Select the VS Code interpreter

1. Press `Ctrl+Shift+P`.
2. Search for **Python: Select Interpreter**.
3. Choose the interpreter inside `.venv`.

## 5. Install dependencies

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## 6. Create the local environment file

```powershell
Copy-Item .env.example .env
```

Open `.env` and replace:

```text
OPENAI_API_KEY=your_openai_api_key_here
```

with your real project key.

The default model settings are already included:

```text
ANALOGYFORGE_TEST_MODEL=gpt-5.4-mini
ANALOGYFORGE_AGENT_MODEL=gpt-5.4
ANALOGYFORGE_EVAL_MODEL=gpt-5.4
ANALOGYFORGE_EMBEDDING_MODEL=text-embedding-3-small
```

## 7. Validate the local project

```powershell
python scripts/validate_project.py
pytest -q
```

## 8. Start the application

```powershell
streamlit run app.py
```

Streamlit will print a local address, normally:

```text
http://localhost:8501
```

Stop the application with `Ctrl+C` in the terminal.

---

# Run on macOS or Linux

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
cp .env.example .env
streamlit run app.py
```

---

# Using the app

## Explore without API calls

1. Open **Forge an Analogy**.
2. Keep **Curated research example** selected.
3. Choose one of the 15 cases.
4. Click **Load this case and inspect the mapping**.
5. Continue to **Inspect the Mapping** or **Stress-Test the Analogy**.

## Run a custom live analysis

1. Open **Forge an Analogy**.
2. Select **Create a custom analogy**.
3. Choose `gpt-5.4-mini` or `gpt-5.4-nano`.
4. Describe a source mechanism in detail.
5. Describe the target problem in detail.
6. State the transfer goal.
7. Click **Generate three candidate analogies**.
8. Review the surface–structure candidate map.
9. Select a candidate.
10. Click **Run the full relational audit**.

A full custom audit normally makes:

- one candidate-generation call;
- one graph-extraction and mapping call;
- one high-precision critic call;
- one embeddings request.

---

# Run the evaluation suite

## Run one case

```powershell
python scripts/run_evaluation.py --case S1 --test-model gpt-5.4-mini
```

## Run the full 15-case suite

```powershell
python scripts/run_evaluation.py --all --test-model gpt-5.4-mini
```

## Use the cheaper extraction model

```powershell
python scripts/run_evaluation.py --all --test-model gpt-5.4-nano
```

## Test only the first few cases

```powershell
python scripts/run_evaluation.py --all --limit 3 --test-model gpt-5.4-mini
```

Each case runs the generation/extraction pipeline, the GPT-5.4 internal critic, and a separate GPT-5.4 evaluation judgement. A full run therefore uses substantially more API calls than one interactive analysis.

Results are saved to:

```text
data/evaluation_runs/
```

Generated run files are ignored by Git by default.

---

# Evaluation suite

The 15 reference cases are stored in `data/evaluation_cases.json`. Every case contains:

- source and target descriptions written independently;
- source and target relation graphs;
- typed and directed relations;
- relation salience values;
- source-target mappings;
- direction-preservation labels;
- analogy breakpoints;
- rationale claims linked to mapping IDs;
- a counter-analogy;
- a bounded hypothesis and suggested test;
- evidence sources and their role in the annotation;
- review status and confidence.

The cases are research-curated references rather than an independently expert-validated gold standard. This distinction is shown prominently in the interface and documentation.

See:

- `docs/EVALUATION_CASES.md`
- `docs/EVALUATION_METHODOLOGY.md`

---

# Scoring design

The structural alignment score is calculated in Python rather than directly supplied by an LLM:

```text
sum(source salience × alignment factor × mapping confidence × direction factor)
──────────────────────────────────────────────────────────────────────────────
                         sum(source salience)
```

Alignment factors:

| Mapping type | Factor |
|---|---:|
| Exact structural | 1.00 |
| Strong functional | 0.85 |
| Partial | 0.55 |
| Metaphorical | 0.30 |
| Contradictory | 0.00 |
| Unmapped | 0.00 |

The application separately reports:

- structural alignment;
- structural coverage;
- direction consistency;
- rationale groundedness;
- context similarity;
- familiarity/prototypicality proxy;
- analogy risk.

These values are diagnostic measures. They are not probabilities that an analogy is true.

---

# Streamlit Community Cloud deployment

1. Push the repository to GitHub.
2. Create a Streamlit Community Cloud app from the repository.
3. Select `app.py` as the entry point.
4. Use Python 3.12.
5. Open the app’s **Secrets** settings.
6. Add:

```toml
OPENAI_API_KEY = "your_openai_api_key_here"
ANALOGYFORGE_TEST_MODEL = "gpt-5.4-mini"
ANALOGYFORGE_AGENT_MODEL = "gpt-5.4"
ANALOGYFORGE_EVAL_MODEL = "gpt-5.4"
ANALOGYFORGE_EMBEDDING_MODEL = "text-embedding-3-small"
```

Do not add `.env` or `secrets.toml` to GitHub.

The application is designed for Streamlit Cloud because it uses API-hosted models, small local JSON/CSV assets, and in-memory graph construction. It does not need a GPU, local LLM, Neo4j server, or vector database.

---

# Testing

Run all local tests:

```powershell
pytest -q
```

The tests verify:

- the 15-case balance;
- evidence and breakpoint presence;
- graph and mapping integrity;
- expected strong/partial/trap score ordering;
- valid ablation results;
- export generation.

No OpenAI API key is required for the unit tests.

---

# Known limitations

- Live custom analyses infer relations from the supplied text and are not independently fact-checked.
- Familiarity is an LLM-generated proxy, not an objective corpus-frequency measure.
- The curated suite is transparent and source-grounded but not independently expert validated.
- Structured output improves reliability but does not remove model sensitivity.
- The high-performing internal critic and judge increase the cost of a full audit or evaluation run.
- A high structural score supports further investigation; it does not establish that the transferred hypothesis is empirically correct.
- PyVis renders a temporary in-memory graph and is not intended as persistent knowledge-graph storage.

---

# Suggested CV bullet

> Developed AnalogyForge, an LLM-based relational reasoning workbench that generates and audits cross-domain hypotheses by extracting directed relation graphs, aligning source–target mechanisms, calculating deterministic structural metrics, detecting analogy breakpoints, and visualizing evidence-grounded mappings in Streamlit.

---

# License

MIT License. See `LICENSE`.
