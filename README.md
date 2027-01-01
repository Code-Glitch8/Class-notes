# Class Notes

A chapter-wise library of Class 11/JEE study PDFs.

## Browse by subject

- [Physics](./Physics/README.md)
- [Chemistry](./Chemistry/README.md)
  - [Physical Chemistry](./Chemistry/Physical%20Chemistry/)
  - [Inorganic Chemistry](./Chemistry/Inorganic%20Chemistry/)
  - [Organic Chemistry](./Chemistry/Organic%20Chemistry/)
- [Mathematics](./Mathematics/README.md)
  - [Circles](./Mathematics/Circles/)
- [Review Needed](./Review%20Needed/README.md) — only PDFs that still need manual identification.

Every chapter has its own folder. Original PDF filenames are preserved.

## Study Notes & Important Questions

Built from a complete page-level audit of all **364 source PDFs (12,839 pages)** — original PDFs remain unchanged:

- **[Short note](./Short%20note/README.md)** — Chapter-wise revision notes ([Physics](./Short%20note/Physics/README.md) · [Chemistry](./Short%20note/Chemistry/README.md) · [Mathematics](./Short%20note/Mathematics/README.md))
  - Highlight: **[RY Explosive Register](./Short%20note/Physics/RY%20Explosive%20Register.md)** (16/16 visually verified Physics shortcuts)
- **[Imp question](./Imp%20question/README.md)** — Curated important & conceptual trap questions ([Physics](./Imp%20question/Physics/README.md) · [Chemistry](./Imp%20question/Chemistry/README.md) · [Mathematics](./Imp%20question/Mathematics/README.md))
- **[study-materials-manifest.md](./study-materials-manifest.md)** — Page-by-page source manifest of all 364 PDFs
- **[study-materials-audit.md](./study-materials-audit.md)** — Final audit report (coverage, question counts, shortages, anomalies)

## Automatic organization

The GitHub Actions workflow **Organize Class Notes**:

- Runs whenever a PDF is pushed to the repository.
- Runs a daily catch-up scan at **02:30 IST** (21:00 UTC).
- Can also be started manually from the repository's **Actions** tab.
- Sorts PDFs by subject and chapter using their filenames, then checks the first pages of generically named PDFs.
- Files KMQ question sets under Organic Chemistry.
- Keeps chapter-specific PRO, Top Relevant PYQ, and Assignment PDFs with their chapters; generic ones go to Physics or Mathematics resource folders.
- Sends unrecognized PDFs to `Review Needed/` rather than guessing.
- Never overwrites a same-named PDF; a numeric suffix is added when necessary.

To add notes, upload the PDF anywhere in the repository and push/commit it. The workflow will file it automatically. If a PDF lands in `Review Needed/`, rename it to include its chapter name or manually move it to the correct chapter folder.

The organizer can be previewed locally with `python scripts/organize_notes.py`; add `--apply` to perform the moves.
