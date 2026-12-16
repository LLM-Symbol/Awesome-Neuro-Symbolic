#!/usr/bin/env python3
"""Build README.md, references.bib and assets/figures/stats.svg from data/*.json.

Usage: python3 scripts/build.py
"""
import json
import re
import datetime
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
TODAY = datetime.date.today().isoformat()


def load(name, default=None):
    p = DATA / name
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else default


TAX = load("taxonomy.json")
PAPERS = load("papers.json", [])
BENCH = load("benchmarks.json", [])
RES = load("resources.json", [])
RELATED = load("related_lists.json", [])
NEWS = load("news.json", [])


def walk(nodes, depth=0, parent=None):
    for n in nodes:
        yield n, depth, parent
        yield from walk(n.get("children", []), depth + 1, n)


NODES = {n["id"]: n for n, _, _ in walk(TAX)}
LEAVES = [n["id"] for n, _, _ in walk(TAX) if not n.get("children")]
TOP = {n["id"]: n for n in TAX}


def top_of(tid):
    return tid.split(".")[0]


def anchor(tid):
    return "sec-" + tid.replace(".", "-").lower()


TYPE_RANK = {"conference": 0, "journal": 0, "book": 1, "workshop": 2, "software": 3, "preprint": 4}


def sort_key(p):
    return (-int(p.get("year") or 0), TYPE_RANK.get(p.get("venue_type"), 5), p["title"].lower())


def fmt_title(p):
    t = p["title"].strip().rstrip(".")
    short = (p.get("short") or "").strip()
    m = re.match(r"^([^:]{2,60}):\s+(.*)$", t)
    if m:
        return f"**{m.group(1)}**: {m.group(2)}"
    if short and short.lower() not in t.lower():
        return f"**{short}**: {t}"
    return t


def links(p):
    out = []
    for k in ("paper", "code", "project", "data"):
        if p.get(k):
            out.append(f"[[{k}]({p[k]})]")
    return " ".join(out)


def entry(p):
    book = " 📖" if p.get("in_book") else ""
    venue = p.get("venue") or str(p.get("year"))
    return f"- **`{venue}`** {fmt_title(p)}. {links(p)}{book}"


def bib_key(p):
    first = ""
    if p.get("authors"):
        first = re.sub(r"[^a-z]", "", p["authors"][0].split()[-1].lower())
    word = next((w for w in re.findall(r"[a-z]+", p["title"].lower()) if w not in {"a", "an", "the", "on", "of", "towards", "toward"}), "x")
    return f"{first or 'anon'}{p.get('year', '')}{word}"


def bibtex(p, key):
    vt = p.get("venue_type")
    kind = {"conference": "inproceedings", "workshop": "inproceedings", "journal": "article", "book": "book"}.get(vt, "misc")
    f = {"title": "{" + p["title"] + "}", "year": str(p.get("year", ""))}
    if p.get("authors"):
        f["author"] = " and ".join(p["authors"])
    venue = re.sub(r"\s*\d{4}$", "", p.get("venue") or "")
    if kind == "inproceedings":
        f["booktitle"] = venue
    elif kind == "article":
        f["journal"] = venue
    elif venue:
        f["howpublished"] = venue
    if p.get("paper"):
        f["url"] = p["paper"]
    body = ",\n".join(f"  {k} = {{{v}}}" if not v.startswith("{") else f"  {k} = {v}" for k, v in f.items())
    return f"@{kind}{{{key},\n{body}\n}}"


# ---------------------------------------------------------------- statistics
def stats_svg(papers):
    years = list(range(2017, datetime.date.today().year + 1))
    groups = [("H", "Foundations"), ("R", "Representations"), ("A", "Integration patterns"),
              ("T", "Benchmarks"), ("P", "Applications"), ("S", "Surveys"), ("F", "Open questions")]
    colors = {g: TOP[g]["color"] for g, _ in groups}
    colors["F"] = "#9b8bb8"
    colors["S"] = "#a3adbf"
    cnt = defaultdict(Counter)
    for p in papers:
        y = int(p.get("year") or 0)
        if y < years[0]:
            y = years[0]
        cnt[y][top_of(p["taxonomy"][0])] += 1
    pats = Counter()
    for p in papers:
        t = p["taxonomy"][0]
        if t.startswith("A."):
            pats[t[:3]] += 1
    W, H = 1200, 430
    left, bottom, top = 70, 360, 70
    plot_w = 700
    vmax = max(sum(cnt[y].values()) for y in years) or 1
    step = 10 ** (len(str(vmax)) - 1) // (1 if vmax / 10 ** (len(str(vmax)) - 1) > 3 else 2) or 1
    vmax = (vmax // step + 1) * step
    bw = plot_w / len(years) * 0.66
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Georgia, \'Times New Roman\', serif">',
         f'<rect width="{W}" height="{H}" fill="#f7f5ef"/>',
         f'<text x="{left}" y="38" font-size="22" fill="#14213d">Papers in this list by year</text>',
         f'<text x="{left}" y="58" font-size="12" fill="#5c6b88" font-family="Menlo, monospace">stacked by part · years before {years[0]} folded into {years[0]}</text>']
    for k in range(0, vmax + 1, step):
        y = bottom - (bottom - top) * k / vmax
        s.append(f'<line x1="{left}" x2="{left + plot_w}" y1="{y:.1f}" y2="{y:.1f}" stroke="#14213d" stroke-opacity="0.08"/>')
        s.append(f'<text x="{left - 8}" y="{y + 4:.1f}" font-size="11" text-anchor="end" fill="#5c6b88" font-family="Menlo, monospace">{k}</text>')
    for i, yv in enumerate(years):
        x = left + plot_w / len(years) * (i + 0.17)
        acc = 0
        for g, _ in groups:
            v = cnt[yv][g]
            if not v:
                continue
            h = (bottom - top) * v / vmax
            s.append(f'<rect x="{x:.1f}" y="{bottom - (bottom - top) * acc / vmax - h:.1f}" width="{bw:.1f}" height="{h:.1f}" fill="{colors[g]}"/>')
            acc += v
        s.append(f'<text x="{x + bw / 2:.1f}" y="{bottom - (bottom - top) * acc / vmax - 6:.1f}" font-size="10.5" text-anchor="middle" fill="#14213d" font-family="Menlo, monospace">{acc}</text>')
        lab = f"≤{yv}" if i == 0 else str(yv)
        s.append(f'<text x="{x + bw / 2:.1f}" y="{bottom + 18}" font-size="11" text-anchor="middle" fill="#3b4766" font-family="Menlo, monospace">{lab}</text>')
    lx = left
    for g, name in groups:
        s.append(f'<rect x="{lx}" y="{bottom + 36}" width="12" height="12" fill="{colors[g]}"/>')
        s.append(f'<text x="{lx + 17}" y="{bottom + 46}" font-size="12" fill="#14213d">{name}</text>')
        lx += 22 + 7.2 * len(name) + 14
    # pattern panel
    px = 840
    s.append(f'<text x="{px}" y="38" font-size="22" fill="#14213d">Integration patterns</text>')
    s.append(f'<text x="{px}" y="58" font-size="12" fill="#5c6b88" font-family="Menlo, monospace">papers listed under each pattern</text>')
    pmax = max(pats.values() or [1])
    for i, a in enumerate(["A.1", "A.2", "A.3", "A.4", "A.5"]):
        n = NODES[a]
        y = 92 + i * 52
        w = 300 * pats[a] / pmax
        s.append(f'<text x="{px}" y="{y}" font-size="13" fill="#14213d">{n["title"].split("· ")[-1]}</text>')
        s.append(f'<rect x="{px}" y="{y + 8}" width="{w:.1f}" height="16" rx="3" fill="{n["color"]}"/>')
        s.append(f'<text x="{px + w + 8:.1f}" y="{y + 21}" font-size="12" fill="#14213d" font-family="Menlo, monospace">{pats[a]}</text>')
    s.append("</svg>")
    return "\n".join(s)


# ---------------------------------------------------------------- README
def main():
    papers = [p for p in PAPERS if p.get("taxonomy")]
    for p in papers:
        p["taxonomy"] = [t for t in p["taxonomy"] if t in NODES and not NODES[t].get("children")] or p["taxonomy"]
    by_leaf = defaultdict(list)
    for p in papers:
        by_leaf[p["taxonomy"][0]].append(p)
    n_total = len(papers)
    n_bench = len(BENCH)
    n_code = sum(1 for p in papers if p.get("code"))
    n_book = sum(1 for p in papers if p.get("in_book"))

    def count(tid):
        ids = [l for l in LEAVES if l == tid or l.startswith(tid + ".") or (tid == "F" and l == "F")]
        seen = set()
        for l in ids:
            for p in by_leaf[l]:
                seen.add(p["title"].lower())
        if tid.startswith("T"):
            seen |= {b["name"].lower() for b in BENCH if b["taxonomy"] == tid or b["taxonomy"].startswith(tid + ".") or tid == "T"}
        return len(seen)

    L = []
    w = L.append
    w('<p align="center"><img src="assets/cover.jpg" width="100%" alt="Neuro-Symbolic AI meets Foundation Models"></p>')
    w("")
    w('<div align="center">')
    w("")
    w(f"[![Papers](https://img.shields.io/badge/papers-{n_total}-14213d?style=flat-square)](#contents)"
      f" [![Benchmarks](https://img.shields.io/badge/benchmarks-{n_bench}-2a9d8f?style=flat-square)](#{anchor('T')})"
      f" [![With code](https://img.shields.io/badge/with%20code-{n_code}-e4572e?style=flat-square)](#contents)"
      f" [![Updated](https://img.shields.io/badge/updated-{TODAY.replace('-', '--')}-5c6b88?style=flat-square)](#news)"
      f" [![LLM-Symbol](https://img.shields.io/badge/series-LLM--Symbol-7b5ea7?style=flat-square)](https://llm-symbol.github.io/)"
      f" [![BibTeX](https://img.shields.io/badge/BibTeX-references.bib-c08a1e?style=flat-square)](references.bib)"
      f" [![PRs welcome](https://img.shields.io/badge/PRs-welcome-2a9d8f?style=flat-square)](CONTRIBUTING.md)")
    w("")
    w("</div>")
    w("")
    w("# Awesome Neuro-Symbolic AI")
    w("")
    w("A curated, structured reading list on **neuro-symbolic AI in the era of foundation models**: how large language and multimodal "
      "models work with logic, programs, proofs, plans, graphs and constraints, so that their reasoning can be executed, checked and reused.")
    w("")
    w("The list follows the structure of our forthcoming book, ***Foundation Models Meet Reasoning: A Neuro-Symbolic Perspective***. "
      "It goes from symbolic representations, through five integration patterns, to tasks, applications and open questions. "
      "It also covers the classic neuro-symbolic learning literature and the surveys, benchmarks, tools and venues of the field.")
    w("")
    w(f"> **{n_total}** papers · **{n_bench}** benchmarks · **{n_code}** with official code · **{n_book}** discussed in the book (marked 📖) · last updated {TODAY}")
    w("")
    if NEWS:
        w('<a id="news"></a>')
        w("")
        w("## News")
        w("")
        for n in NEWS:
            w(f"- **{n['date']}** · {n['text']}")
        w("")
    w("## Browse")
    w("")
    w('<p align="center">')
    for i, (tid, img) in enumerate([("S", "surveys"), ("H", "foundations"), ("R", "representations"), ("A", "integration"),
                                    ("T", "benchmarks"), ("P", "applications"), ("F", "open-questions"), ("resources", "resources")]):
        href = anchor(tid) if tid != "resources" else "resources"
        alt = TOP[tid]["title"] if tid in TOP else "Resources"
        w(f'  <a href="#{href}"><img src="assets/nav/{img}.png" width="23%" alt="{alt}"></a>')
        if i == 3:
            w("  <br>")
    w("</p>")
    w("")
    w("## The field at a glance")
    w("")
    w("We group foundation-model-era systems by **where the symbolic computation happens**. The patterns compose: a single system may "
      "search over candidate proofs, check them with an external prover, store the lemmas that work, and learn from the verified results.")
    w("")
    w('<p align="center"><img src="assets/figures/patterns.png" width="100%" alt="Five integration patterns"></p>')
    w("")
    w("| Pattern | Where symbolic computation happens | Typical symbolic object | What the symbolic side adds | Papers |")
    w("| :--- | :--- | :--- | :--- | ---: |")
    rows = [("A.1", "Inside the model's generated trace", "Logical forms, structured steps", "Structure and readability; no external guarantee"),
            ("A.2", "In an external engine (solver, interpreter, prover, database, planner)", "Formulas, programs, queries, PDDL", "Exact execution or checking of the submitted artefact"),
            ("A.3", "In an evaluator inside a propose-and-test loop", "Equations, proofs, programs", "Exploration of large spaces with automatic scoring"),
            ("A.4", "In a store that persists across steps and tasks", "Facts, states, skills, lemmas, world models", "Reuse, consistency and long-horizon state"),
            ("A.5", "In training, through rewards or verified data", "Verifier outcomes, formal corpora", "Symbolic checks absorbed into the weights")]
    for tid, where, obj, gain in rows:
        w(f"| [{NODES[tid]['title'].split('· ')[-1]}](#{anchor(tid)}) | {where} | {obj} | {gain} | {count(tid)} |")
    w("")
    w('<p align="center"><img src="assets/figures/timeline.png" width="100%" alt="A short history of neuro-symbolic AI"></p>')
    w("")
    w('<p align="center"><img src="assets/figures/stats.svg" width="100%" alt="Papers by year and by integration pattern"></p>')
    w("")
    # contents
    w('<a id="contents"></a>')
    w("")
    w("## Contents")
    w("")
    w("<details open>")
    w("<summary><b>Show / hide the full table of contents</b></summary>")
    w("")
    for n, depth, _ in walk(TAX):
        if n["id"] == "F" and depth == 1:
            continue
        c = count(n["id"])
        w("  " * depth + f"- [{n['title']}](#{anchor(n['id'])})" + (f" · {c}" if c else ""))
    w("- [Resources: venues, tutorials and software](#resources)")
    w("- [Related lists](#related-lists)")
    w("- [Contributing](#contributing) · [Citation](#citation) · [Contact](#contact)")
    w("")
    w("</details>")
    w("")
    w("**Legend.** `Venue Year` · **Short name**: title · [paper] [code] [project] · 📖 discussed in the book.")
    w("Entries are sorted by year, newest first. Each paper is listed once, under its main section; `data/papers.json` keeps up to two section tags per paper.")
    w("")
    # sections
    for n, depth, parent in walk(TAX):
        tid = n["id"]
        if tid == "F" and depth == 1:
            continue
        w(f'<a id="{anchor(tid)}"></a>')
        w("")
        hashes = "#" * min(depth + 2, 4)
        if depth == 0:
            w("---")
            w("")
            w(f'## <img src="assets/nav/icon-{tid.lower()}.png" height="30" align="top" alt=""> {n["title"]}')
            w("")
            if n.get("intro"):
                w(f"> {n['intro']}")
                w("")
            if tid == "A":
                w('<p align="center"><img src="assets/figures/patterns.png" width="92%" alt="Five integration patterns"></p>')
                w("")
            if tid == "R":
                w('<p align="center"><img src="assets/figures/representations.png" width="92%" alt="Symbolic representations"></p>')
                w("")
        else:
            w(f"{hashes} {n['title']}")
            w("")
            if n.get("intro"):
                w(f"*{n['intro']}*")
                w("")
        if not n.get("children") or tid == "F":
            leaf = tid
            items = sorted(by_leaf[leaf], key=sort_key)
            if tid.startswith("T"):
                rows_b = sorted([b for b in BENCH if b.get("taxonomy") == tid], key=lambda b: (-int(b.get("year") or 0), b["name"].lower()))
                if rows_b:
                    w("| Benchmark | Venue | What it tests | Symbolic form | Scale | Links |")
                    w("| :--- | :--- | :--- | :--- | :--- | :--- |")
                    for b in rows_b:
                        lk = " ".join(f"[{k}]({b[k]})" for k in ("paper", "code", "data", "project") if b.get(k))
                        w(f"| **{b['name']}** | {b.get('venue', '')} | {b.get('task', '')} | {b.get('symbolic_form', '')} | {b.get('size', '') or ''} | {lk} |")
                    w("")
                if items:
                    w("<details><summary>Methods and analyses evaluated on these tasks</summary>")
                    w("")
            for p in items:
                w(entry(p))
            if tid.startswith("T") and items:
                w("")
                w("</details>")
            w("")
            w(f'<p align="right"><a href="#contents">back to contents ↑</a></p>')
            w("")
    # resources
    w("---")
    w("")
    w('<a id="resources"></a>')
    w("")
    w('## <img src="assets/nav/icon-resources.png" height="30" align="top" alt=""> Resources: Venues, Tutorials and Software')
    w("")
    groups = defaultdict(list)
    for r in RES:
        groups[r.get("type", "other")].append(r)
    order = ["conference", "venue", "journal", "workshop", "tutorial", "course", "book", "library", "tool", "community", "dataset", "other"]
    names = {"conference": "Conferences", "community": "Community", "venue": "Conferences", "workshop": "Workshops", "journal": "Journals", "tutorial": "Tutorials and talks",
             "course": "Courses", "book": "Books", "library": "Software libraries", "tool": "Tools and solvers", "dataset": "Data", "other": "Other"}
    for g in sorted(groups, key=lambda g: order.index(g) if g in order else 99):
        w(f"#### {names.get(g, g.title())}")
        w("")
        for r in sorted(groups[g], key=lambda r: r["name"].lower()):
            w(f"- [{r['name']}]({r['url']})" + (f" · {r['note']}" if r.get("note") else ""))
        w("")
    w('<a id="related-lists"></a>')
    w("")
    w("## Related lists")
    w("")
    w("Other curated lists we learned from. This list differs mainly in its organisation by integration pattern and its coverage of the foundation-model era.")
    w("")
    for r in RELATED:
        w(f"- [{r['name']}]({r['url']})" + (f" · {r['note']}" if r.get("note") else ""))
    w("")
    w('<a id="contributing"></a>')
    w("")
    w("## Contributing")
    w("")
    w("Missing a paper, or found a wrong venue or link? Please open an issue or a pull request. All entries live in "
      "[`data/papers.json`](data/papers.json); `python3 scripts/build.py` regenerates this README, the BibTeX file and the statistics. "
      "See [CONTRIBUTING.md](CONTRIBUTING.md) for the format and the inclusion criteria.")
    w("")
    w('<a id="citation"></a>')
    w("")
    w("## Citation")
    w("")
    w("If this list helps your work, please cite it:")
    w("")
    w("```bibtex")
    w("@misc{awesome-neuro-symbolic,")
    w("  title        = {Awesome Neuro-Symbolic AI: A Reading List on Neuro-Symbolic AI in the Era of Foundation Models},")
    w("  author       = {Fei, Hao},")
    w(f"  year         = {{{TODAY[:4]}}},")
    w("  howpublished = {\\url{https://github.com/LLM-Symbol/Awesome-Neuro-Symbolic}}")
    w("}")
    w("```")
    w("")
    w('<a id="contact"></a>')
    w("")
    w("## Contact")
    w("")
    w("[Hao Fei](https://haofei.vip/) (haofei7419@gmail.com) · part of the [LLM-Symbol](https://llm-symbol.github.io/) research series.")
    w("")
    (ROOT / "README.md").write_text("\n".join(L), encoding="utf-8")

    # bib
    keys = Counter()
    out = []
    for p in sorted(papers + [b for b in BENCH if b.get("title")], key=lambda p: (p.get("year") or 0, p["title"])):
        k = bib_key(p)
        keys[k] += 1
        if keys[k] > 1:
            k += chr(ord("a") + keys[k] - 1)
        out.append(bibtex(p, k))
    (ROOT / "references.bib").write_text("\n\n".join(out) + "\n", encoding="utf-8")
    (ROOT / "assets/figures/stats.svg").write_text(stats_svg(papers), encoding="utf-8")
    print(f"README: {n_total} papers, {n_bench} benchmarks, {len(RES)} resources")


if __name__ == "__main__":
    main()
