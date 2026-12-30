#!/usr/bin/env python3
"""Self-contained offline validator for the agama-data public archive repository.

Checks:
  1. SHA256SUMS.txt integrity for every file under data/, schemas/, and assets/;
  2. Frictionless manifest (datapackage.json) byte counts, sha256 hashes, and coverage;
  3. JSON Schema (Draft 2020-12) offline validation for manifest, glossary, topics,
     7 books, study-and-misc, and all 7,348 JSONL sutta records across 24 canons;
  4. Cross-file referential integrity (all glossary_note_ids in 1..999, zero broken
     sutta cross_refs, all topic sutta numbers exist, all book images exist,
     zero unexpanded {{BASE}} placeholders, zero empty sutta bodies);
  5. Third-party copyright exclusion gate & public boundary hygiene.

Usage:
  python3 scripts/validate.py
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
SCHEMAS = ROOT / "schemas"
ASSETS = ROOT / "assets"

FORBIDDEN_PATTERNS = (
    re.compile(r"/home/[A-Za-z0-9_-]+/"),
    re.compile(r"/Users/[A-Za-z0-9_-]+/"),
    re.compile(r"file://"),
    re.compile(r"(?:^|[\s\"'])[A-Za-z]:\\\\"),
    re.compile(r"\{\{BASE\}\}"),
)

EXCLUDED_BOOK_IDS = {"aps"}


def all_tracked_files() -> set[str]:
    rels: set[str] = set()
    for base_name, base_dir in (("data", DATA), ("schemas", SCHEMAS), ("assets", ASSETS)):
        if not base_dir.is_dir():
            continue
        for p in base_dir.rglob("*"):
            if p.is_file():
                rels.add(f"{base_name}/{p.relative_to(base_dir).as_posix()}")
    return rels


def check_checksums() -> list[str]:
    errors: list[str] = []
    sums = ROOT / "SHA256SUMS.txt"
    if not sums.is_file():
        return ["missing SHA256SUMS.txt"]
    expected: set[str] = set()
    for line in sums.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        digest, rel = line.split(None, 1)
        rel = rel.strip()
        expected.add(rel)
        target = ROOT / rel
        if not target.is_file():
            errors.append(f"checksum target missing: {rel}")
            continue
        actual = hashlib.sha256(target.read_bytes()).hexdigest()
        if actual != digest:
            errors.append(f"checksum mismatch for {rel}: expected {digest}, got {actual}")
    actual_files = all_tracked_files()
    for extra in sorted(actual_files - expected):
        errors.append(f"tracked file missing from SHA256SUMS.txt: {extra}")
    return errors


def check_datapackage() -> list[str]:
    errors: list[str] = []
    dp_path = ROOT / "datapackage.json"
    if not dp_path.is_file():
        return ["missing datapackage.json"]
    try:
        pkg = json.loads(dp_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        return [f"datapackage.json invalid JSON: {exc}"]
    listed: set[str] = set()
    for res in pkg.get("resources", []):
        rel = res.get("path", "")
        listed.add(rel)
        target = ROOT / rel
        if not target.is_file():
            errors.append(f"datapackage resource missing: {rel}")
            continue
        raw = target.read_bytes()
        if res.get("bytes") != len(raw):
            errors.append(f"datapackage bytes mismatch for {rel}: {res.get('bytes')} != {len(raw)}")
        expected_hash = f"sha256:{hashlib.sha256(raw).hexdigest()}"
        if res.get("hash") != expected_hash:
            errors.append(f"datapackage hash mismatch for {rel}")
        schema_rel = res.get("jsonSchema")
        if schema_rel and not (ROOT / schema_rel).is_file():
            errors.append(f"datapackage jsonSchema missing: {schema_rel}")
    actual_files = all_tracked_files()
    for extra in sorted(actual_files - listed):
        errors.append(f"tracked file missing from datapackage.json: {extra}")
    return errors


def load_validators() -> dict[str, Draft202012Validator]:
    validators: dict[str, Draft202012Validator] = {}
    for sp in sorted(SCHEMAS.glob("*.schema.json")):
        schema = json.loads(sp.read_text(encoding="utf-8"))
        Draft202012Validator.check_schema(schema)
        validators[sp.name] = Draft202012Validator(schema, format_checker=FormatChecker())
    return validators


def validate_json(validator: Draft202012Validator, data: object, label: str) -> list[str]:
    errs = sorted(validator.iter_errors(data), key=lambda e: list(e.path))
    if not errs:
        return []
    first = errs[0]
    path = "/".join(map(str, first.path)) or "<root>"
    return [f"{label}: {len(errs)} schema error(s); first at {path}: {first.message}"]


def check_corpus_and_schemas() -> tuple[list[str], dict]:
    errors: list[str] = []
    validators = load_validators()
    stats = {}

    manifest = json.loads((DATA / "manifest.json").read_text(encoding="utf-8"))
    errors.extend(validate_json(validators["manifest.schema.json"], manifest, "data/manifest.json"))

    glossary = json.loads((DATA / "glossary-notes.json").read_text(encoding="utf-8"))
    errors.extend(validate_json(validators["glossary-notes.schema.json"], glossary, "data/glossary-notes.json"))
    note_ids = {n["id"] for n in glossary["notes"]}
    if len(note_ids) != glossary["count"]:
        errors.append(f"glossary count mismatch: {len(note_ids)} != {glossary['count']}")

    topics = json.loads((DATA / "topics.json").read_text(encoding="utf-8"))
    errors.extend(validate_json(validators["topics.schema.json"], topics, "data/topics.json"))

    study_misc = json.loads((DATA / "study-and-misc.json").read_text(encoding="utf-8"))
    errors.extend(validate_json(validators["study-and-misc.schema.json"], study_misc, "data/study-and-misc.json"))

    # Validate all 24 JSONL canon files line by line
    sutta_validator = validators["sutta.schema.json"]
    sutta_ids: set[str] = set()
    redirect_ids: set[str] = set()
    for src_path in manifest.get("redirects", {}):
        m = re.match(r"^/([a-z]{2})/(\d+)/$", src_path)
        if m:
            redirect_ids.add(f"{m.group(1)}/{m.group(2)}")

    sutta_cross_refs: list[tuple[str, str]] = []
    sutta_count = 0
    for canon_info in manifest["canons"]:
        cid = canon_info["id"]
        jl_path = ROOT / canon_info["file"]
        if not jl_path.is_file():
            errors.append(f"missing canon file: {canon_info['file']}")
            continue
        line_count = 0
        with jl_path.open("r", encoding="utf-8") as fh:
            for idx, line in enumerate(fh, 1):
                line = line.strip()
                if not line:
                    continue
                rec = json.loads(line)
                line_count += 1
                sutta_count += 1
                errs = validate_json(sutta_validator, rec, f"{canon_info['file']}:{idx}")
                if errs:
                    errors.extend(errs)
                    if len(errors) > 50:
                        return errors, stats
                if rec["id"] != f"{rec['canon']}/{rec['num']}":
                    errors.append(f"{canon_info['file']}:{idx} id mismatch: {rec['id']}")
                if rec["canon"] != cid:
                    errors.append(f"{canon_info['file']}:{idx} canon mismatch: {rec['canon']} != {cid}")
                if rec["id"] in sutta_ids:
                    errors.append(f"duplicate sutta id: {rec['id']}")
                sutta_ids.add(rec["id"])

                content = rec["content"]
                if not (content["agama_html"].strip() or content["nikaya_html"].strip() or content["pali_html"].strip()):
                    errors.append(f"empty sutta body: {rec['id']}")
                for nid in rec["glossary_note_ids"]:
                    if nid not in note_ids:
                        errors.append(f"{rec['id']}: missing glossary note id {nid}")
                for xref in rec["cross_refs"]:
                    sutta_cross_refs.append((rec["id"], xref))
        if line_count != canon_info["sutta_count"]:
            errors.append(f"{canon_info['file']}: line count {line_count} != manifest {canon_info['sutta_count']}")

    if sutta_count != manifest["counts"]["suttas"]:
        errors.append(f"total suttas {sutta_count} != manifest {manifest['counts']['suttas']}")

    valid_targets = sutta_ids | redirect_ids
    for src_id, xref in sutta_cross_refs:
        if xref not in valid_targets:
            errors.append(f"{src_id}: broken cross_ref -> {xref}")
    for note in glossary["notes"]:
        for xref in note["cross_refs"]:
            if xref not in valid_targets:
                errors.append(f"glossary #{note['id']}: broken cross_ref -> {xref}")

    # Validate topics sutta references
    topic_total = 0
    for idx_obj in topics["indexes"]:
        cid = idx_obj["id"]
        for grp in idx_obj["groups"]:
            for tp in grp["topics"]:
                topic_total += 1
                for st in tp["suttas"]:
                    tid = f"{cid}/{st['num']}"
                    if tid not in valid_targets:
                        errors.append(f"topic {cid}/{tp['title']}: broken sutta ref {tid}")
    if topic_total != topics["topic_count"]:
        errors.append(f"topic count mismatch: {topic_total} != {topics['topic_count']}")

    # Validate 7 books + third-party exclusion + asset images
    book_validator = validators["book.schema.json"]
    book_files = sorted((DATA / "books").glob("*.json"))
    book_chapters = 0
    for bf in book_files:
        bid = bf.stem
        if bid in EXCLUDED_BOOK_IDS:
            errors.append(f"excluded third-party book present: {bid}")
            continue
        bdoc = json.loads(bf.read_text(encoding="utf-8"))
        errors.extend(validate_json(book_validator, bdoc, f"data/books/{bf.name}"))
        if len(bdoc["chapters"]) != bdoc["chapter_count"]:
            errors.append(f"book {bid}: chapter_count mismatch")
        book_chapters += len(bdoc["chapters"])
        for img_rel in bdoc["images"]:
            if not (ROOT / img_rel).is_file():
                errors.append(f"book {bid}: missing image asset {img_rel}")
    if len(book_files) != manifest["counts"]["books"]:
        errors.append(f"book count mismatch: {len(book_files)} != {manifest['counts']['books']}")

    stats = {
        "canons": len(manifest["canons"]),
        "suttas": sutta_count,
        "glossary_notes": len(note_ids),
        "topics": topic_total,
        "books": len(book_files),
        "book_chapters": book_chapters,
        "cross_refs_checked": len(sutta_cross_refs),
    }
    return errors, stats


def check_boundary() -> list[str]:
    errors: list[str] = []
    text_files = [
        *sorted(DATA.rglob("*.json")),
        *sorted(DATA.rglob("*.jsonl")),
        *sorted(SCHEMAS.glob("*.json")),
        ROOT / "datapackage.json",
        ROOT / "CITATION.cff",
        ROOT / "NOTICE",
        ROOT / "README.md",
        ROOT / "README.en.md",
        ROOT / "CHANGELOG.md",
    ]
    for p in text_files:
        if not p.is_file():
            continue
        txt = p.read_text(encoding="utf-8")
        for pat in FORBIDDEN_PATTERNS:
            m = pat.search(txt)
            if m:
                rel = p.relative_to(ROOT).as_posix()
                errors.append(f"{rel}: matched forbidden pattern `{pat.pattern}`")
    return errors


def main() -> int:
    all_errors: list[str] = []

    c_errs = check_checksums()
    print(f"{'PASS' if not c_errs else 'FAIL'} checksums (SHA256SUMS.txt)")
    all_errors.extend(c_errs)

    dp_errs = check_datapackage()
    print(f"{'PASS' if not dp_errs else 'FAIL'} Frictionless manifest (datapackage.json)")
    all_errors.extend(dp_errs)

    s_errs, stats = check_corpus_and_schemas()
    print(f"{'PASS' if not s_errs else 'FAIL'} JSON Schemas & cross-file referential integrity")
    all_errors.extend(s_errs)

    b_errs = check_boundary()
    print(f"{'PASS' if not b_errs else 'FAIL'} public boundary hygiene")
    all_errors.extend(b_errs)

    if all_errors:
        for err in all_errors[:25]:
            print(f"ERROR: {err}", file=sys.stderr)
        if len(all_errors) > 25:
            print(f"... and {len(all_errors) - 25} more error(s)", file=sys.stderr)
        return 1

    print(
        f"SUMMARY: canons={stats['canons']}, suttas={stats['suttas']}, "
        f"glossary_notes={stats['glossary_notes']}, topics={stats['topics']}, "
        f"books={stats['books']}, book_chapters={stats['book_chapters']}, "
        f"cross_refs_checked={stats['cross_refs_checked']}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
