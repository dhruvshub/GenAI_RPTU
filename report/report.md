# Assignment 1 Report: Detecting Scientific Conflicts with Prompting
Dhruv Yadav — Engineering with Generative AI, WS 2026/27

## 1. Paper pairs
Three astrophysics disputes were selected to compare different causes of scientific conflict. The gold labels are the original assignment labels; the evidence references were checked against the six arXiv papers.

| Pair | Papers (arXiv IDs) | Gold conflict type |
| --- | --- | --- |
| 1 | Greaves / Snellen (2009.06593 / 2010.09761) | methodological_disagreement |
| 2 | van Dokkum / Trujillo (1803.10237 / 1806.10141) | contradictory_results |
| 3 | BICEP2 / joint analysis (1403.3985 / 1502.00612) | outdated_information |

## 2. Prompts
Three strategies were tested: zero-shot (direct instructions), few-shot (one worked fertilizer example), and structured comparison (research question, findings, methods and disagreement). All used identical title-and-abstract inputs, the same JSON output specification, GPT-OSS-120B (openai/gpt-oss-120b) via Groq, temperature 0 and a maximum of 1,000 output tokens. One run per pair and strategy yielded nine outputs.

## 3. Results
Claim accuracy was 9/9 (100%), exact conflict-type accuracy was 2/9 (22.22%), and mean explanation quality was 4.0/5. Zero-shot and structured comparison each achieved 1/3 type accuracy, while few-shot achieved 0/3. All strategies tied on claim accuracy and mean explanation quality. The small sample and overlapping labels limit generalization.

| Pair | Strategy | Type | Claim | Expl. (1–5) |
| --- | --- | --- | --- | --- |
| 1 | few_shot | no | yes | 5 |
| 1 | structured_comparison | no | yes | 5 |
| 1 | zero_shot | no | yes | 5 |
| 2 | few_shot | no | yes | 3 |
| 2 | structured_comparison | yes | yes | 3 |
| 2 | zero_shot | yes | yes | 3 |
| 3 | few_shot | no | yes | 4 |
| 3 | structured_comparison | no | yes | 4 |
| 3 | zero_shot | no | yes | 4 |

## 4. Failure case
Pair 3, zero-shot, predicted contradictory_results rather than the gold outdated_information. The response correctly identified the dust foreground issue but treated the later result as a contradictory finding rather than a revision of the earlier interpretation using additional evidence. Both studies accept the B-mode excess. The later analysis constrains primordial tensors to r < 0.12 at 95% confidence, rather than ruling them out. This illustrates ambiguity between the taxonomy categories.

## 5. Can a conflict be identified from abstracts alone?
The abstracts supported correct claim identification in these nine outputs, but conflict classification and physical explanations were less reliable. For example, Pair 2 responses misstated how mass changes with distance. Abstracts do not always provide sufficient methodological detail to resolve such errors. Retrieval of full-text methods, figures and quantitative evidence in Assignment 2 could improve grounding; this experiment does not yet test that improvement.

## 6. AI tools used
GPT-OSS-120B via Groq generated the experimental outputs. ChatGPT assisted with troubleshooting, scoring the claims and explanations, checking paper references, and drafting the report. The evaluation is AI-assisted and requires student review; no independent human validation is claimed.
