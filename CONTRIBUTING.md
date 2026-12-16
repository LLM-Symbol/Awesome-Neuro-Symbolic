# Contributing

Thank you for helping keep this list accurate and complete. Suggestions are welcome as issues or pull requests.

## What belongs here

A work is in scope when it **combines a neural model with an explicit symbolic component** and the symbolic part does real
work: logic or rules, programs, formal languages and proof assistants, solvers, planners, constraint models, knowledge or
scene graphs used as symbolic structures, symbolic memory, or symbolic training signals. Plain chain-of-thought prompting
without symbolic structure is out of scope, unless the paper analyses it in direct comparison with symbolic methods.

Benchmarks are in scope when they test reasoning that has, or can be checked against, a symbolic form.

## How to add a paper

1. Add an object to [`data/papers.json`](data/papers.json):

   ```json
   {
     "title": "Exact paper title",
     "short": "ShortName",
     "year": 2025,
     "venue": "NeurIPS 2025",
     "venue_type": "conference",
     "paper": "https://arxiv.org/abs/xxxx.xxxxx",
     "code": "https://github.com/owner/repo",
     "project": null,
     "authors": ["First Author", "Second Author"],
     "taxonomy": ["A.2.1"]
   }
   ```

   - `venue`: the published venue and year (for example `ICLR 2025`, `TACL 2024`, `Findings of ACL 2025`). Use `arXiv 2026`
     only for papers that have not been published elsewhere.
   - `venue_type`: `conference`, `journal`, `workshop`, `book`, `preprint` or `software`.
   - `code`: official repositories only.
   - `taxonomy`: one or two section ids from [`data/taxonomy.json`](data/taxonomy.json), most specific first.
     The integration patterns are `A.1` to `A.5`; see the table in the README for how they differ.

2. Benchmarks go to [`data/benchmarks.json`](data/benchmarks.json) with `name`, `year`, `venue`, `task`, `symbolic_form`,
   `size`, `paper`, `code`/`data` and a `T.*` id.

3. Run `python3 scripts/build.py` to regenerate `README.md`, `references.bib` and `assets/figures/stats.svg`, and include
   the regenerated files in your pull request.

## Corrections

Wrong venue, dead link, a paper in the wrong section? Please open an issue or fix the entry in `data/papers.json`.
Every venue and link in the list was checked against arXiv, publisher or proceedings metadata; we would rather fix an
error than keep it.
