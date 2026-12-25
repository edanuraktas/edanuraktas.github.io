# Edanur Aktaş: portfolio

Website: https://edanuraktas.github.io (English) and /tr/ (Turkish)

## Work
| Project | Status |
|---|---|
| Mining risk heterogeneity and expected loss analysis (MSHA, 2000-2025) | Student research project, in progress |
| Provincial traffic accident data analysis in Türkiye (TÜİK, 2015-2025) | Exploratory secondary investigation, no published results |
| Code in `actuarial-modeling/`, `insurance-risk-analysis/`, `financial-data-analysis/` | Draft code, not yet run on real data |

## Folders
- `build.py`: texts, settings and page builder
- `style.css`, `favicon.svg`: design
- `*.html`, `projects/`: English pages (generated)
- `tr/`: Turkish pages (generated)
- `assets/cv/`: CV PDFs
- other folders: draft analysis code and study notes

## Edit and preview (Windows)
1. Change texts, `EMAIL` or `LINKEDIN` in `build.py`. Do not edit the generated HTML by hand.
2. `python build.py`
3. `python -m http.server 8000` then open http://localhost:8000 (Ctrl+C stops it).

## Publish
`git add -A`, `git commit -m "Update site"`, `git push`.
GitHub Pages: Settings, Pages, Deploy from a branch, `main`, `/ (root)`.

## Adding a project
Add an entry to `PROJECTS` in `build.py` with `en` and `tr` texts, then rebuild.
