CONFLICT_TYPES = [
    "contradictory_results",
    "methodological_disagreement",
    "replication_failure",
    "definition_scope_mismatch",
    "effect_size_disagreement",
    "outdated_information",
]

SYSTEM = (
    "You are a careful scientific analyst. You compare two research papers that address "
    "the same question and identify the substantive point on which they disagree. "
    "Base your answer only on the texts provided. Respond with a single JSON object and nothing else."
)

OUTPUT_SPEC = f"""Return ONLY a JSON object with exactly these keys:
- "conflicting_claim": the main claim on which the two papers disagree (one sentence)
- "conflict_type": exactly one of {CONFLICT_TYPES}
- "explanation": 2-4 sentences explaining the disagreement

Conflict type definitions:
- contradictory_results: the studies report opposing findings for the same question
- methodological_disagreement: differences in methods, data or experimental setup lead to different conclusions
- replication_failure: a later study cannot reproduce a result reported by an earlier study
- definition_scope_mismatch: the apparent conflict comes from different definitions, populations or conditions
- effect_size_disagreement: same direction of effect but very different magnitudes
- outdated_information: a claim from an earlier paper is challenged by more recent evidence"""

PAPERS = """=== PAPER A ===
{a}

=== PAPER B ===
{b}"""

# Worked example: a made-up pair, deliberately NOT one of the three evaluation pairs.
FEW_SHOT_EXAMPLE = """--- WORKED EXAMPLE ---
=== PAPER A ===
Title: Fertiliser Z boosts barley yield
Abstract: In a two-season field trial at one site we find that fertiliser Z raises barley yield by 30% over untreated plots.

=== PAPER B ===
Title: Fertiliser Z shows no yield benefit under realistic baselines
Abstract: Repeating the trial across 12 sites and comparing against standard commercial fertiliser rather than untreated plots, we find no significant yield difference.

Answer:
{"conflicting_claim": "Fertiliser Z increases barley yield.", "conflict_type": "methodological_disagreement", "explanation": "Paper A compares against untreated plots at a single site and reports a large gain. Paper B uses a stronger, realistic baseline and many sites and finds no benefit. The difference in baseline and sampling plausibly explains the diverging conclusions."}
--- END OF EXAMPLE ---
"""

def build_prompt(strategy: str, text_a: str, text_b: str) -> str:
    papers = PAPERS.format(a=text_a, b=text_b)
    if strategy == "zero_shot":
        return f"Identify the scientific conflict between the two papers below.\n\n{papers}\n\n{OUTPUT_SPEC}"
    if strategy == "few_shot":
        return (f"Identify the scientific conflict between the two papers below. "
                f"First study the worked example.\n\n{FEW_SHOT_EXAMPLE}\n"
                f"Now do the same for these papers.\n\n{papers}\n\n{OUTPUT_SPEC}")
    if strategy == "structured_comparison":
        return (f"Compare the two papers below in a structured way before answering. Silently work through: "
                f"(1) the research question, (2) each paper's main finding, (3) each paper's method/data, "
                f"(4) whether the findings are opposed, differ in scope, or differ in method, and why. "
                f"Then give only the final JSON.\n\n{papers}\n\n{OUTPUT_SPEC}")
    raise ValueError(f"unknown strategy {strategy}")

STRATEGIES = ["zero_shot", "few_shot", "structured_comparison"]
