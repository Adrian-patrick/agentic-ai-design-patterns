# Agentic AI Design Patterns

This repository contains 20 agentic design patterns. Each pattern is a small, runnable example built with Pydantic AI and pydantic-graph in Python, using Azure OpenAI as the model provider.

## Patterns

### Core prompting and reasoning

| Pattern | What the example does |
| --- | --- |
| [prompt-chaining](patterns/prompt-chaining/) | Runs summarizer, pointer, and responder agents in sequence, each consuming the previous agent's output. |
| [routing](patterns/routing/) | A router agent classifies the query and sends it to either the summarizer or pointer agent. |
| [parallelization](patterns/parallelization/) | Runs summarizer and pointer agents concurrently, then a responder agent combines both outputs into one answer. |
| [reflection](patterns/reflection/) | Summarizer drafts a summary, a critic reviews it, and the summarizer revises using feedback for up to three rounds. |
| [reasoning-techniques](patterns/reasoning-techniques/) | Proponent and opponent agents argue both sides; a judge agent checks weaknesses, ranks points, and synthesizes a verdict. |

### Tools, knowledge, and memory

| Pattern | What the example does |
| --- | --- |
| [tool-use](patterns/tool-use/) | A tool agent gathers data using web search and a calculator; a response agent formats the answer. |
| [rag](patterns/rag/) | Chunks documents, uses simulated keyword retrieval, ranks chunks, generates a cited answer, and retries when quality fails. |
| [memory-management](patterns/memory-management/) | Loads stored memories, answers using them, classifies new memories, and compresses the short-term buffer into long-term storage. |
| [learning-adaptation](patterns/learning-adaptation/) | Runs the task with dynamic prompts and examples, validates feedback, and deploys or rolls back evaluator-scored adaptations. |
| [exploration-discovery](patterns/exploration-discovery/) | Scouts sources, clusters themes, scores and selects one, then drafts hypotheses; final next steps are hard-coded. |

### Planning and multi-agent coordination

| Pattern | What the example does |
| --- | --- |
| [planning](patterns/planning/) | Planner agent picks each next step, worker agent executes it with search and calculator tools, capped at three iterations. |
| [multi-agent](patterns/multi-agent/) | A classifier picks which specialists to use; an orchestrator delegates instructions to summarizer and pointer agents, then synthesizes. |
| [inter-agent-communication](patterns/inter-agent-communication/) | Prints a simulated permission handshake, then a search agent queries the web and a synthesis agent summarizes the results. |
| [prioritization](patterns/prioritization/) | Scores tickets, boosts aged ones, sorts the queue, dispatches work, and preempts when a higher-priority ticket arrives. |
| [goal-setting-monitoring](patterns/goal-setting-monitoring/) | Creates a goal spec, runs turns against simulated telemetry, and adapts the plan when the monitor reports off track. |

### Safety, control, and reliability

| Pattern | What the example does |
| --- | --- |
| [guardrails-safety](patterns/guardrails-safety/) | Checks input risk, redacts or blocks unsafe prompts, runs the request, then reviews the output and allows it, adds a compliance note, or blocks it. |
| [human-in-the-loop](patterns/human-in-the-loop/) | Simulated human decisions (approve, deny, edit, takeover) branch into feedback learning and a simulated fatigue monitor that adjusts automation. |
| [exception-handling](patterns/exception-handling/) | Simulated service calls raise errors; a triage agent routes to retry, fallback, or emergency stop, then reports lessons. |
| [evaluation-monitoring](patterns/evaluation-monitoring/) | Generates code, compiles it and runs unit tests as quality gates, patching up to three times on failure. |
| [resource-aware-optimization](patterns/resource-aware-optimization/) | Classifies query complexity, labels it low or high cost, runs it with a matching prompt, and estimates token savings. |

## How each example is organised

Every folder under `patterns/` has the same layout:

- `main.py` - entry point that builds the initial state and runs the graph.
- `agentic_system/graph.py` - graph nodes, plus `build_graph()`, `build_deps()`, and `run_graph()`.
- `agentic_system/agents.py` - Pydantic AI agents, their methods, and in some examples agent tools.
- `agentic_system/models.py` - Pydantic models for state, dependencies, and structured agent outputs.
- `agentic_system/prompts.py` - system prompts and sample inputs used by that example.
- `agentic_system/config.py` - builds the Azure OpenAI chat model from environment variables.
- `about.md` - when to use the pattern.
- `diagram.mmd` - a general Mermaid diagram of the pattern.

Because each pattern folder has its own `agentic_system` package, run each example from its own folder.

## Run an example

Requires Python 3.12 or newer and [uv](https://docs.astral.sh/uv/). The dependency is pinned to `pydantic-ai-slim` 1.x because the code passes `run_end_type` to `pydantic_graph.Graph`; 2.x removed that argument.

```bash
git clone https://github.com/Adrian-patrick/agentic-ai-design-patterns.git
cd agentic-ai-design-patterns
uv sync
cp .env.example .env    # then fill in your Azure OpenAI values
cd patterns/reflection
uv run python main.py
```

Edit `.env` in the repository root and set `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_API_VERSION`, and `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`.

## Tests

```bash
uv run pytest
```

The tests check that every example imports its `main` module and builds its graph and dependencies in a subprocess, using dummy Azure OpenAI environment values. They do not call a model, do not need network access, and do not check model output. The tests also check that every pattern folder has a `README.md` and that at least 20 patterns are present.

## Notes

This is a learning project. Several examples simulate external systems instead of calling real services: for example, ticket queues, service calls and failures, human review decisions, reviewer fatigue, progress telemetry, and document retrieval are hard-coded or scenario-driven where the code does so. In addition, patterns that define an offline fallback print a notice and return hard-coded agent results when the Azure OpenAI environment variables are missing. Patterns without a fallback need valid Azure OpenAI settings to run. Three examples (tool-use, planning and inter-agent-communication) search the web with the `ddgs` package and need network access.
