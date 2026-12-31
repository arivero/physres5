# Installation

```bash
tar -xzf devries_agentic_project.tar.gz
cd devries_agentic_project
python3 -m venv .venv
. .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install pytest pyyaml
make test
make manuscript
```

## Codex local

```bash
codex --cd . --ask-for-approval on-request "Read AGENTS.md and codex_tasks/T00_bootstrap_repo.md. Plan first, then execute T00."
```

## Codex Cloud

Push this directory as a Git repository, connect it in Codex web, and launch tasks from `codex_tasks/`. Start with `T00_bootstrap_repo.md`.

## GPT-6 concept review

After Codex completes T02–T08, give the [concept review prompt](prompts/06_concept_review.md), compiled manuscript and current review findings to the reviewer specified in [Agent models](AGENTS.md#agent-models).
