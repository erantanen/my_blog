# Nyble a Day — LLM Wiki

Welcome to my personal LLM engineering wiki and knowledge base. This site replaces the legacy Pelican blog with a fast, searchable static documentation hub hosted under a strict 10 MB footprint.

## Knowledge Areas

- **[Prompts](llm/prompts/index.md)** — Prompt engineering patterns, system prompt templates, and few-shot structures.
- **[Models](llm/models/index.md)** — Notes, benchmarks, and quantization/context trade-offs for local and API models.
- **[Workflows](workflows/index.md)** — RAG pipelines, agentic workflows, and VS Code / IDE integrations.
- **[Archive](archive/AdminStuff/about.md)** — Historical posts migrated from the original Pelican site.

## Architecture Overview

```mermaid
flowchart LR
    A[Markdown in docs/] --> B[MkDocs Material Build]
    B --> C[site/ < 9.5 MB]
    C --> D[FTP/FTPS Sync to Register4Less]
```
