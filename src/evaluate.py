"""Compare model outputs with the gold labels.
Step 1: python src/evaluate.py          -> writes results/scores.csv (conflict_type check is automatic)
Step 2: open results/scores.csv and fill in claim_correct (yes/no) and explanation_score (1-5) by hand
Step 3: python src/evaluate.py --table  -> prints the markdown results table for the report"""
import argparse, csv, json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
CSV = ROOT / "results/scores.csv"
FIELDS = ["pair_id", "strategy", "gold_type", "model_type", "type_correct",
          "claim_correct", "explanation_score", "notes"]

def build_rows():
    old = {}
    if CSV.exists():
        for r in csv.DictReader(CSV.open(encoding="utf-8")):
            old[(r["pair_id"], r["strategy"])] = r
    rows = []
    for gold_path in sorted((ROOT / "gold").glob("*.json")):
        gold = json.loads(gold_path.read_text(encoding="utf-8"))
        for out_path in sorted((ROOT / "outputs").glob(f"{gold['pair_id']}__*.json")):
            out = json.loads(out_path.read_text(encoding="utf-8"))
            key = (gold["pair_id"], out["_strategy"])
            prev = old.get(key, {})
            rows.append({
                "pair_id": gold["pair_id"], "strategy": out["_strategy"],
                "gold_type": gold["conflict_type"], "model_type": out.get("conflict_type", "PARSE_ERROR"),
                "type_correct": "yes" if out.get("conflict_type") == gold["conflict_type"] else "no",
                "claim_correct": prev.get("claim_correct", ""),
                "explanation_score": prev.get("explanation_score", ""),
                "notes": prev.get("notes", ""),
            })
    return rows

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--table", action="store_true")
    args = ap.parse_args()
    rows = build_rows()
    (ROOT / "results").mkdir(exist_ok=True)
    with CSV.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS); w.writeheader(); w.writerows(rows)
    if args.table:
        print("| Pair | Strategy | Type | Claim | Expl. (1-5) |\n|---|---|---|---|---|")
        for r in rows:
            print(f"| {r['pair_id']} | {r['strategy']} | {r['type_correct']} | {r['claim_correct'] or '?'} | {r['explanation_score'] or '?'} |")
    else:
        print(f"wrote {CSV} with {len(rows)} rows - now fill in the manual columns")

if __name__ == "__main__":
    main()
