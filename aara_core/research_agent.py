def run_research(topic: str) -> str:
    return (
        "AARA – Agentic AI Research Assistant\n\n"
        "Research Topic:\n"
        f"{topic}\n\n"
        "Status:\n"
        "Backend is working correctly.\n"
        "UI is connected.\n"
        "Project setup is successful."
    )
from aara_core.web_search import safe_web_search

MAX_ITERATIONS = 1  # hard stop to avoid loops

def run_research(topic: str) -> str:
    findings = []
    iteration = 0

    while iteration < MAX_ITERATIONS:
        web_results = safe_web_search(topic)

        if not web_results:
            break

        findings.extend(web_results)
        iteration += 1

    output = (
        "AARA – Agentic AI Research Assistant\n\n"
        f"Research Topic:\n{topic}\n\n"
        "Key Web Findings:\n"
    )

    if findings:
        for i, item in enumerate(findings, 1):
            output += f"{i}. {item}\n"
    else:
        output += "No web data retrieved.\n"

    output += (
        "\nSafety Notes:\n"
        "- Max iterations enforced\n"
        "- Controlled web access\n"
        "- No autonomous looping\n"
    )

    return output
