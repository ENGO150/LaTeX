# LaTeX Archive

A personal collection of LaTeX documents—lecture notes, solved problem sets, seminar papers, scientific posters, and reusable templates—spanning high school through university mathematics, physics, and computer science.

Most materials are written in **Czech** (with a few papers and templates in **English**), and nearly every folder includes both the `.tex` source and the compiled `.pdf`.

---

## Repository Structure

### University & Bridge Courses

| Folder | Description |
| :--- | :--- |
| **`FAV/`** | University lecture notes (Faculty of Applied Sciences), including full notes for *Matematická analýza 1* (`MA1`). |
| **`FJFI/`** | Coursework and proof-based homework sets from FJFI ČVUT (`MAM2`). |
| **`MatFyz/`** | Solved exercises from MFF UK correspondence/preparatory courses (*Vektory a matice* and *Programování v TeXu a LaTeXu*). |
| **`Přípravný týden/`** | Notes from the pre-semester mathematics preparatory week. |

### Projects, Papers & Templates

| Folder | Description |
| :--- | :--- |
| **`TV@J/`** | Research reports and a conference poster from *Týden vědy na Jaderce* (FJFI ČVUT), covering excitable media simulations (*Cestující plamen*) and cloud chamber experiments (*Mlžná komora*). |
| **`Seminárky/`** | Seminar papers and mini-projects on quantum mechanics, dynamical systems & chaos theory, introductory calculus, and a Python game project. |
| **`Random/`** | Miscellaneous standalone documents and reusable templates (such as a minimalist 16:9 Beamer template for math and physics). |

### High School & Maturita Study Guides

| Folder | Description |
| :--- | :--- |
| **`Fyzika příklady/`** | Worked physics problem sets grouped by topic (mechanics, thermodynamics, electromagnetism, AC circuits, and optics). |
| **`Maturita MA/`** | Exam preparation topics for Mathematics (logic & proofs, complex numbers, functions, calculus, sequences & series, combinatorics, probability). |
| **`Maturita FYS/`** | Exam preparation topics covering classical mechanics, molecular physics & thermodynamics, electricity & magnetism, optics, relativity, and nuclear/atomic physics. |
| **`Maturita ITC/`** | Exam preparation topics for IT & Computer Science (networking, hardware, operating systems, algorithms, and Python/Tkinter programming). |
| **`Maturita CJ/`** | Literary analyses and book summaries for the Czech Language & Literature exam. |

---

## Compiling

Precompiled PDFs are committed alongside most `.tex` files so everything can be browsed directly on GitHub.

To build a document locally, use a standard TeX distribution (such as **TeX Live** or **MiKTeX**):

```bash
pdflatex main.tex
```

- Documents with bibliographies (`*.bib`) use `biber` / `bibtex` (or simply `latexmk -pdf main.tex`).
- Some templates and posters (e.g. the poster in `TV@J/`, which includes a `Makefile`) expect `xelatex`.

---

## Note

These notes and solutions were written primarily for personal study. While care was taken to keep derivations and proofs accurate, occasional typos may exist.
