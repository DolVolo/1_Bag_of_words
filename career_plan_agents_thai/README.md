# career_plan_agents_thai

Thai-language version of the Career Plan crew. The agents and tasks are instructed
to write **all output in Thai (ภาษาไทย)**. LLM is selected from `.env` via
`build_llm()` in `src/career_plan_agents_thai/crew.py`.

## Run

```bash
cd ~/crewai/career_plan_agents_thai
crewai install          # or: uv sync
uv run career_plan_agents_thai
```

The final report (in Thai) is written to `output/career_plan_report.md`.

## REST API

```bash
uv run serve            # http://localhost:8000  (docs at /docs)
```

Then open `web/index.html` in a browser, or:

```bash
curl -X POST http://localhost:8000/career-plan \
  -H "Content-Type: application/json" -d '{"target_career":"Data Scientist"}'
```

## Model

`.env`:
- Gemini (default): `MODEL=gemini/gemini-flash-lite-latest` + `GEMINI_API_KEY=...`
- Ollama local: uncomment the Ollama lines and comment the Gemini ones.

## How the Thai output works

The language comes from the **prompts**, not the model. See the
`IMPORTANT: ...write ALL output in Thai (ภาษาไทย).` lines in
`config/agents.yaml` (backstory) and `config/tasks.yaml` (description / expected_output).
