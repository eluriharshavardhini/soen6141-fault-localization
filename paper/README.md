# Final report (IEEE double-column)

`main.tex` + `refs.bib` → `main.pdf` (6 pages including references; limit is 8 + references).

## Build

Overleaf: upload `main.tex`, `refs.bib` and `figures/`, then Recompile (IEEEtran is built in).

Local (TeX Live with `texlive-publishers` and `texlive-latex-extra`):

```bash
cd paper
pdflatex main && bibtex main && pdflatex main && pdflatex main
```

The figure is regenerated from the results with `python paper/make_figure.py` (needs matplotlib).

## Filling in the Zenodo DOI

The first-page footnote and the Data Availability section read the DOI from one line at the top of
`main.tex`:

```latex
\newcommand{\zenodoDOI}{10.5281/zenodo.25028246}
```

Replace `XXXXXXX` with the number Zenodo gives you (use **Reserve DOI** on the upload form to get it
before publishing), then rebuild. Also put it in `CITATION.cff`.
