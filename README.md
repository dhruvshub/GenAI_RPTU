# Assignment 1 - Detecting Scientific Conflicts with Prompting
Engineering with Generative AI, WS 2026/27

Three astrophysics/cosmology paper pairs, each with a gold label in `gold/`.
Each pair is given to an LLM as title + abstract of Paper A and Paper B, with three prompting strategies
(`zero_shot`, `few_shot`, `structured_comparison`). The paper texts are identical across strategies.

## Run
```bash
pip install -r requirements.txt
export API_KEY=... BASE_URL=https://api.groq.com/openai/v1 MODEL=llama-3.3-70b-versatile  # any OpenAI-compatible API
python src/fetch_texts.py               # downloads abstracts from arXiv -> data/texts/
python src/run_experiments.py           # writes outputs/<pair>__<strategy>.json
python src/evaluate.py                  # writes results/scores.csv (type check is automatic)
# fill in claim_correct (yes/no) and explanation_score (1-5) in results/scores.csv by hand
python src/evaluate.py --table          # markdown table for the report
```
Temperature is 0. Outputs may still vary slightly between runs and model versions.

## Layout
- `gold/` reference answers (JSON)
- `data/pairs.json` arXiv IDs; `data/texts/` fetched abstracts
- `src/prompts.py` all prompts; `src/run_experiments.py`; `src/evaluate.py`
- `outputs/` raw model JSON; `results/scores.csv` evaluation; `report/report.md`

## AI tools
See the statement in the report.
