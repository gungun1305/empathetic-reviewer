import json
import click
import os
from pathlib import Path

# Optional OpenAI import
try:
    from openai import OpenAI
except ImportError:
    OpenAI = None

# ---------- RULE-BASED FALLBACK ----------
def rule_based_rewrite(comment: str, code_snippet: str) -> dict:
    c = comment.lower()

    if "inefficient" in c or "optimize" in c:
        return {
            "positive": "Great logic! Optimization can make it even better.",
            "why": "Efficiency matters for performance when handling large data.",
            "suggestion": "Consider list comprehensions or built-in functions for faster execution."
        }
    elif "bad name" in c or "rename" in c or "unclear" in c:
        return {
            "positive": "Good attempt at keeping names short!",
            "why": "Descriptive names improve readability and maintainability.",
            "suggestion": "Rename variables or functions to reflect their purpose clearly."
        }
    elif "redundant" in c or "unnecessary" in c:
        return {
            "positive": "Clarity is good, but sometimes less is more!",
            "why": "Removing redundancy keeps the code clean and Pythonic.",
            "suggestion": "Avoid extra conditions like `== True` or repeated checks."
        }
    elif "style" in c or "pep8" in c or "format" in c:
        return {
            "positive": "Nice work on structuring the code!",
            "why": "Following style guidelines ensures consistency and readability.",
            "suggestion": "Use tools like `black` or `flake8` to auto-format the code."
        }
    elif "complex" in c or "nested" in c or "hard to read" in c:
        return {
            "positive": "Your solution works! Let’s make it simpler.",
            "why": "Simpler code reduces bugs and helps teammates understand faster.",
            "suggestion": "Break nested loops/conditions into helper functions for clarity."
        }
    elif "bug" in c or "error" in c or "fail" in c:
        return {
            "positive": "Great catch testing the code!",
            "why": "Fixing bugs early improves reliability and prevents failures.",
            "suggestion": "Double-check input validation and edge cases."
        }
    else:
        return {
            "positive": "Good point!",
            "why": "Addressing this will make the code cleaner and more reliable.",
            "suggestion": "_No concrete suggestion available in fallback mode._"
        }

# ---------- LLM-BASED ENHANCEMENT ----------
def llm_rewrite(comment: str, code_snippet: str, client) -> str:
    prompt = f"""
You are an empathetic senior developer.
Rewrite this raw code review comment into 3 parts:
1. Positive Rephrasing (encouraging, constructive)
2. The 'Why' (explain clearly why it matters)
3. Suggested Improvement (with a Python code snippet if possible)

Code:
{code_snippet}

Comment:
{comment}
"""
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.7
    )
    return response.choices[0].message.content.strip()

# ---------- MAIN CLI ----------
@click.command()
@click.option("--infile", "-i", type=click.Path(exists=True), required=True, help="Input JSON file")
@click.option("--outfile", "-o", type=click.Path(), required=True, help="Output Markdown file")
@click.option("--use-llm", is_flag=True, help="Enable OpenAI LLM mode")
def main(infile, outfile, use_llm):
    data = json.loads(Path(infile).read_text())
    code_snippet = data["code_snippet"]
    comments = data["review_comments"]

    # Check OpenAI availability
    use_openai = use_llm and OpenAI is not None and os.getenv("OPENAI_API_KEY")
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY")) if use_openai else None

    lines = []
    for c in comments:
        if use_openai:
            rewritten = llm_rewrite(c, code_snippet, client)
            block = f"### Analysis of Comment: \"{c}\"\n\n{rewritten}\n"
        else:
            rewritten = rule_based_rewrite(c, code_snippet)
            block = f"""### Analysis of Comment: "{c}"

* **Positive Rephrasing:** {rewritten['positive']}
* **The 'Why':** {rewritten['why']}
* **Suggested Improvement:**
{rewritten['suggestion']}
"""
        lines.append(block)

    # Add holistic summary
    lines.append("---\n## Summary\nGreat progress! With these adjustments, your code will be more efficient, Pythonic, and easy to maintain. 🚀")

    Path(outfile).write_text("\n".join(lines), encoding="utf-8")
    print(f"✅ Report written to {outfile}")


if __name__ == "__main__":
    main()
