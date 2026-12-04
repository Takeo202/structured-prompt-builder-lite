"""
Lightweight structured prompt builder with anti-hallucination grounding guardrails.
Full interactive browser version: https://www.aiandia.com/en/applications/generateur-prompts-ia/
"""

from typing import List, Optional


def build_structured_prompt(
    task: str,
    role: str = "Precise analytical assistant",
    context: Optional[str] = None,
    output_format: str = "markdown",
    strict_grounding: bool = True,
    extra_constraints: Optional[List[str]] = None,
) -> str:
    """Assemble a clean, delimited prompt with explicit grounding and output rules."""
    if not task or not task.strip():
        raise ValueError("task must not be empty")

    sections: List[str] = [
        f"<role>\n{role.strip()}\n</role>",
        f"<task>\n{task.strip()}\n</task>",
    ]

    if context and context.strip():
        sections.append(f"<context>\n{context.strip()}\n</context>")

    rules: List[str] = [
        f"Format the final response strictly as {output_format.strip()}.",
        "Keep answers concise, factual, and free of filler.",
    ]

    if strict_grounding:
        rules.extend([
            "Rely exclusively on facts explicitly present in <context> when context is provided.",
            "If the provided context does not contain enough information to answer, state 'Insufficient context' instead of guessing.",
        ])

    if extra_constraints:
        rules.extend(c.strip() for c in extra_constraints if c and c.strip())

    formatted_rules = "\n".join(f"- {r}" for r in rules)
    sections.append(f"<constraints>\n{formatted_rules}\n</constraints>")

    return "\n\n".join(sections) + "\n"


if __name__ == "__main__":
    print(
        build_structured_prompt(
            task="Summarize the supported quantization formats.",
            context="Supported formats include Q4_K_M, Q5_K_M, and Q8_0.",
            output_format="bullet-list",
        )
    )
