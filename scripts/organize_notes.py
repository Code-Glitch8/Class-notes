#!/usr/bin/env python3
"""Sort Class Notes PDFs into subject/chapter folders without overwriting files."""

from __future__ import annotations

import argparse
import re
import sys
from collections import Counter
from pathlib import Path
from typing import Optional

ROOT = Path(__file__).resolve().parents[1]
REVIEW_DIR = "Review Needed"

# A filename match is preferred. For generically named PDFs, the first three
# pages are searched for these chapter names (PyMuPDF is installed in Actions).
RULES = [
    ("Physics", "Center of Mass and System of Particles",
     ["Center of Mass and System of Particle", "Centre of Mass and System of Particles"]),
    ("Physics", "Circular Motion", ["Circular Motion"]),
    ("Physics", "Laws of Motion - Friction", ["Laws of Motion Friction", "Laws of Motion"]),
    ("Physics", "Mathematical Tools", ["Mathematical Tools"]),
    ("Physics", "Motion in a Plane", ["Motion in a Plane"]),
    ("Physics", "Rotational Motion", ["Rotational Motion", "Rotation"]),
    ("Physics", "Motion in a Straight Line", ["Motion in a Straight Line"]),
    ("Physics", "Scalars and Vectors", ["Scalars and Vectors"]),
    ("Physics", "Units and Measurements", ["Units and Measurements"]),
    ("Physics", "Work, Energy and Power", ["Work Energy and Power", "Work, Energy and Power"]),

    ("Chemistry/Physical Chemistry", "Chemical Equilibrium", ["Chemical Equilibrium"]),
    ("Chemistry/Inorganic Chemistry", "Redox Reactions", ["Redox Reaction", "Redox Reactions"]),
    ("Chemistry/Physical Chemistry", "Ionic Equilibrium", ["Ionic Equilibrium"]),
    ("Chemistry/Physical Chemistry", "Some Basic Concepts of Chemistry", ["Some Basic Concepts of Chemistry"]),
    ("Chemistry/Physical Chemistry", "State of Matter", ["State of Matter"]),
    ("Chemistry/Physical Chemistry", "Structure of Atom", ["Structure of Atom"]),
    ("Chemistry/Physical Chemistry", "Thermodynamics", ["Thermodynamics"]),

    ("Chemistry/Organic Chemistry", "KMQ", ["KMQ"]),
    ("Chemistry/Organic Chemistry", "General Organic Chemistry",
     ["General Organic Chemistry", "Organic Chemistry - Some Basic Principles and Techniques", "Some Basic Principles of Organic Chemistry", "Some Basic Principles and Techniques", "GOC"]),
    ("Chemistry/Organic Chemistry", "Isomerism", ["Isomerism"]),
    ("Chemistry/Organic Chemistry", "Hydrocarbons", ["Hydrocarbons"]),
    ("Chemistry/Organic Chemistry", "Purification and Characterisation of Organic Compounds",
     ["Purification and Characterisation of Organic Compounds", "Purification and Characterization of Organic Compounds"]),

    ("Chemistry/Inorganic Chemistry", "Chemical Bonding and Molecular Structure",
     ["Chemical Bonding and Molecular Structure"]),
    ("Chemistry/Inorganic Chemistry", "Classification of Elements and Periodicity in Properties",
     ["Classification of Elements and Periodicity in Properties"]),

    ("Mathematics", "Basic Mathematics", ["Basic Mathematics"]),
    ("Mathematics", "Circles", ["Circles"]),
    ("Mathematics", "Binomial Theorem", ["Binomial Theorem"]),
    ("Mathematics", "Complex Numbers", ["Complex Number"]),
    ("Mathematics", "Permutations and Combinations",
     ["Permutations and Combinations", "_Permutations and Combinations"]),
    ("Mathematics", "Quadratic Equations", ["Quadratic Equations"]),
    ("Mathematics", "Relations and Functions", ["Relation And Function", "Relations and Functions"]),
    ("Mathematics", "Sequence and Series", ["Sequence and Series"]),
    ("Mathematics", "Sets", ["Sets"]),
    ("Mathematics", "Straight Lines", ["Straight Lines"]),
    ("Mathematics", "Trigonometric Equations", ["Trigonometric Equation"]),
    ("Mathematics", "Trigonometric Functions", ["Trigonometric Functions"]),
]

# Resource-type fallbacks are used only when no chapter name is recognized.
# Chapter-specific PDFs stay grouped with their chapter, even when their title
# also contains PRO, PYQ, or Assignment.
RESOURCE_RULES = [
    ("Physics", "PRO", ["PRO"]),
    ("Physics", "Top Relevant PYQs", ["Top Relevant PYQ", "Top Relevant PYQs"]),
    ("Mathematics", "Assignments", ["Assignment", "Assignments"]),
]


def normalize(value: str) -> str:
    value = value.lower().replace(".pdf", "")
    value = re.sub(r"[^a-z0-9]+", " ", value)
    return re.sub(r"\s+", " ", value).strip()


def find_rule(text: str) -> Optional[tuple[str, str]]:
    normalized = normalize(text)
    padded = f" {normalized} "

    # Try chapter rules first so a file such as "PRO 04 Laws of Motion"
    # remains inside the Laws of Motion chapter instead of a generic PRO folder.
    for rule_set in (RULES, RESOURCE_RULES):
        candidates: list[tuple[int, tuple[str, str]]] = []
        for subject, chapter, aliases in rule_set:
            lengths = [
                len(normalize(alias))
                for alias in aliases
                if f" {normalize(alias)} " in padded
            ]
            if lengths:
                candidates.append((max(lengths), (subject, chapter)))

        if candidates:
            longest = max(length for length, _ in candidates)
            winners = {rule for length, rule in candidates if length == longest}
            # If equally specific phrases point to different folders, keep the
            # file in Review Needed rather than making an unsafe guess.
            return next(iter(winners)) if len(winners) == 1 else None

    return None

def extract_first_pages(path: Path) -> str:
    try:
        import fitz  # type: ignore
        with fitz.open(path) as document:
            return " ".join(document[index].get_text() for index in range(min(3, len(document))))
    except Exception:
        return ""


def classify(path: Path) -> Optional[tuple[str, str]]:
    # The filename is the most reliable signal and avoids opening every PDF.
    match = find_rule(path.stem)
    if match:
        return match
    # Fall back to the first pages for files named things like "Lecture 01.pdf".
    return find_rule(extract_first_pages(path))


def inside_subject_tree(path: Path) -> bool:
    parts = path.relative_to(ROOT).parts
    if not parts:
        return False
    if parts[0] in {"Physics", "Mathematics"}:
        return len(parts) >= 3
    if parts[0] == "Chemistry":
        return len(parts) >= 4 and parts[1] in {
            "Physical Chemistry", "Inorganic Chemistry", "Organic Chemistry"
        }
    return False


def unique_destination(path: Path) -> Path:
    if not path.exists():
        return path
    number = 2
    while True:
        candidate = path.with_name(f"{path.stem} ({number}){path.suffix}")
        if not candidate.exists():
            return candidate
        number += 1


def main() -> int:
    parser = argparse.ArgumentParser(description="Organize class-note PDFs by subject and chapter.")
    parser.add_argument("--apply", action="store_true", help="Perform moves. Without this flag, only preview them.")
    args = parser.parse_args()

    planned: list[tuple[Path, Path]] = []
    excluded_dirs = {REVIEW_DIR, "Short note", "Imp question"}
    excluded_root_files = {"README.pdf", "study-materials-manifest.pdf", "study-materials-audit.pdf"}
    pdfs = sorted(
        path for path in ROOT.rglob("*")
        if path.is_file()
        and path.suffix.lower() == ".pdf"
        and ".git" not in path.parts
        and not any(d in path.parts for d in excluded_dirs)
        and not (path.parent == ROOT and path.name in excluded_root_files)
    )

    for source in pdfs:
        classification = classify(source)
        if classification is None:
            # A PDF already placed in a structured subject/chapter folder is
            # treated as intentionally filed; otherwise it goes to review.
            if inside_subject_tree(source):
                continue
            destination = ROOT / REVIEW_DIR / source.name
        else:
            subject, chapter = classification
            destination = ROOT / subject / chapter / source.name

        if source.resolve() == destination.resolve():
            continue
        destination = unique_destination(destination)
        planned.append((source, destination))

    if not planned:
        print(f"No PDFs need organizing. Scanned {len(pdfs)} PDF(s).")
        return 0

    counts: Counter[str] = Counter()
    for source, destination in planned:
        print(f"{'MOVE' if args.apply else 'DRY-RUN'}: {source.relative_to(ROOT)} -> {destination.relative_to(ROOT)}")
        if args.apply:
            destination.parent.mkdir(parents=True, exist_ok=True)
            source.rename(destination)
        counts[destination.relative_to(ROOT).parts[0]] += 1

    mode = "Moved" if args.apply else "Would move"
    print(f"{mode} {len(planned)} PDF(s): " + ", ".join(f"{key}: {value}" for key, value in sorted(counts.items())))
    if not args.apply:
        print("Run again with --apply to perform the moves.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
