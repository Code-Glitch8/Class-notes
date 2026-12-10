# Class Notes

A chapter-wise library of Class 11/JEE study PDFs.

## Browse by subject

- [Physics](./Physics/README.md)
- [Chemistry](./Chemistry/README.md)
  - [Physical Chemistry](./Chemistry/Physical%20Chemistry/)
  - [Inorganic Chemistry](./Chemistry/Inorganic%20Chemistry/)
  - [Organic Chemistry](./Chemistry/Organic%20Chemistry/) — folder reserved for notes to be added later.
- [Mathematics](./Mathematics/README.md)
- [Review Needed](./Review%20Needed/README.md) — PDFs the organizer could not classify safely.

Every chapter has its own folder. Original PDF filenames are preserved.

## Automatic organization

The GitHub Actions workflow **Organize Class Notes**:

- Runs whenever a PDF is pushed to the repository.
- Runs a daily catch-up scan at **02:30 IST** (21:00 UTC).
- Can also be started manually from the repository's **Actions** tab.
- Sorts PDFs by subject and chapter using their filenames, then checks the first pages of generically named PDFs.
- Sends unrecognized PDFs to `Review Needed/` rather than guessing.
- Never overwrites a same-named PDF; a numeric suffix is added when necessary.

To add notes, upload the PDF anywhere in the repository and push/commit it. The workflow will file it automatically. If a PDF lands in `Review Needed/`, rename it to include its chapter name or manually move it to the correct chapter folder.

The organizer can be previewed locally with `python scripts/organize_notes.py`; add `--apply` to perform the moves.
