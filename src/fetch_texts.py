"""Download title + abstract of every paper (via the arXiv API) into data/texts/.
Usage: python src/fetch_texts.py
The same files are then used for ALL prompting strategies, so only the prompt varies."""
import json, pathlib, urllib.request, xml.etree.ElementTree as ET

ROOT = pathlib.Path(__file__).resolve().parents[1]
NS = {"a": "http://www.w3.org/2005/Atom"}

def fetch(arxiv_id: str) -> tuple[str, str]:
    url = f"http://export.arxiv.org/api/query?id_list={arxiv_id}"
    with urllib.request.urlopen(url, timeout=30) as r:
        entry = ET.fromstring(r.read()).find("a:entry", NS)
    title = " ".join(entry.find("a:title", NS).text.split())
    abstract = " ".join(entry.find("a:summary", NS).text.split())
    return title, abstract

if __name__ == "__main__":
    pairs = json.loads((ROOT / "data/pairs.json").read_text())
    for p in pairs:
        for side in ("a", "b"):
            title, abstract = fetch(p[side])
            out = ROOT / f"data/texts/{p['pair_id']}_{side}.txt"
            out.write_text(f"Title: {title}\n\nAbstract: {abstract}\n", encoding="utf-8")
            print("saved", out.name, "->", title)
