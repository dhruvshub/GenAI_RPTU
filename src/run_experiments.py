"""Run every prompting strategy on every pair and save the JSON outputs.
Works with any OpenAI-compatible API (Groq, Google Gemini, OpenRouter, Ollama, OpenAI ...).
Set three environment variables, e.g. for Groq (free tier):
    export API_KEY=...  BASE_URL=https://api.groq.com/openai/v1  MODEL=llama-3.3-70b-versatile
Gemini (free tier):  BASE_URL=https://generativelanguage.googleapis.com/v1beta/openai/  MODEL=gemini-2.0-flash
Ollama (local):      BASE_URL=http://localhost:11434/v1  API_KEY=x  MODEL=llama3.1
Usage: python src/run_experiments.py [--strategies zero_shot few_shot]"""
import argparse, json, os, pathlib, time
from openai import OpenAI
from prompts import build_prompt, SYSTEM, STRATEGIES, CONFLICT_TYPES

ROOT = pathlib.Path(__file__).resolve().parents[1]

def parse_json(text: str) -> dict:
    start, end = text.find("{"), text.rfind("}")
    if start == -1 or end == -1:
        raise ValueError("no JSON object in model output")
    return json.loads(text[start:end + 1])

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--strategies", nargs="+", default=STRATEGIES)
    args = ap.parse_args()
    model = os.environ["MODEL"]
    client = OpenAI(api_key=os.environ["API_KEY"], base_url=os.environ["BASE_URL"])
    pairs = json.loads((ROOT / "data/pairs.json").read_text())
    (ROOT / "outputs").mkdir(exist_ok=True)

    for p in pairs:
        text_a = (ROOT / f"data/texts/{p['pair_id']}_a.txt").read_text(encoding="utf-8")
        text_b = (ROOT / f"data/texts/{p['pair_id']}_b.txt").read_text(encoding="utf-8")
        for strat in args.strategies:
            resp = client.chat.completions.create(
                model=model, temperature=0, max_tokens=1000,
                messages=[{"role": "system", "content": SYSTEM},
                          {"role": "user", "content": build_prompt(strat, text_a, text_b)}],
            )
            raw = resp.choices[0].message.content
            try:
                out = parse_json(raw)
                out["_valid_type"] = out.get("conflict_type") in CONFLICT_TYPES
            except Exception as e:
                out = {"_error": str(e), "_raw": raw}
            out.update({"_pair_id": p["pair_id"], "_strategy": strat, "_model": model})
            path = ROOT / f"outputs/{p['pair_id']}__{strat}.json"
            path.write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8")
            print("saved", path.name)
            time.sleep(2)  # stay under free-tier rate limits

if __name__ == "__main__":
    main()
