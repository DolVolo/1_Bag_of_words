# career_plan_agents_classic

Classic / YAML CrewAI project. LLM is selected from `.env` via `build_llm()` in
`src/career_plan_agents_classic/crew.py`.

## Run

```bash
cd ~/crewai/career_plan_agents_classic
crewai install          # or: uv sync
uv run career_plan_agents_classic
```

Make sure Ollama is running first: `ollama run llama3:latest` (then `/bye`).

The final report is written to `output/career_plan_report.md`.

## Switch model

Edit `.env`:

- Ollama local: `MODEL=ollama/llama3:latest` + `OLLAMA_BASE_URL=http://localhost:11434`
- Gemini:       `GOOGLE_API_KEY=...` + `MODEL=gemini/gemini-2.0-flash`
