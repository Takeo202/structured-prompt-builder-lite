# structured-prompt-builder-lite

Lightweight, zero-dependency Python utility to assemble deterministic, structured LLM prompts combining role definition, grounding context, strict anti-hallucination guardrails, and output format constraints.

> **Prefer a visual browser builder with ready-to-use templates & instant assembly?**  
> Try the full interactive version on **[AIANDIA Structured Prompt Generator & Anti-Hallucination Guardrails](https://www.aiandia.com/en/applications/generateur-prompts-ia/)**.

## Features

- Separates system role, task instructions, grounding context, and output rules into clean XML-delimited sections.
- Injects built-in grounding guardrails instructing the model to cite sources or abstain when context is missing.
- Supports strict output format declarations (`json`, `markdown`, `bullet-list`).
- Zero external dependencies (standard Python library only).

## Quick Start

    from prompt_builder import build_structured_prompt

    prompt = build_structured_prompt(
        role="Technical documentation analyst",
        task="Extract all hardware requirements mentioned in the source text.",
        context="Minimum requirements: 16 GB system RAM, 8 GB GPU VRAM, Python 3.11+.",
        output_format="json",
        strict_grounding=True,
    )

    print(prompt)

## Full Web Utility & More AI Tools

- **Interactive Structured Prompt Generator:** https://www.aiandia.com/en/applications/generateur-prompts-ia/
- **AIANDIA Web Utilities & Research:** https://www.aiandia.com/en/

## License

MIT License — This standalone CLI/library snippet is open-source. The full web application and user interface remain proprietary to AIANDIA.
