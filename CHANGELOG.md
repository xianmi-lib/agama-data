# Changelog

All notable releases of `agama-data` are documented in this file.

## v1.0.0 (2026-12-30)

Initial public archival snapshot preserving Upasaka Zhuang Chunjiang's complete CC BY-NC-SA 4.0 Agama & Pāli corpus from `https://agama.buddhason.org/` (archived 2026-12-30):

- **24 canons / 7,348 suttas** (`data/suttas/*.jsonl`): Four Chinese Agamas (`SA`, `MA`, `DA`, `AA`) with North-South parallel alignments and comparative annotations, Pāli Nikāyas (`SN`, `MN`, `DN`, `AN`, `Ud`, `It`), thirteen Khuddaka texts (`Kh`, `Dh`, `Su`, `Vi`, `Pv`, `Th`, `Ti`, `Ap`, `Bv`, `Cp`, `Ps`, `Ni`, and 2023–2025 `Ja` translations up to 117 suttas), plus `Milindapañha` (`Mi`). Includes recovery of `Su/Su48.htm` (`su/48`, 《經集·在崩解前經》), previously orphaned by a missing-dot typo in `Su.js`.
- **999 shared Agama glossary notes** (`data/glossary-notes.json`): Full cross-linked terminology lexicon covering 215,902 in-text calls with zero missing references.
- **4 Agama subject indexes** (`data/topics.json`): `SA`, `MA`, `DA`, `AA` seven-category thematic indexes (1,165 topics).
- **7 original books** (`data/books/*.json`, 279 UTF-8 chapters + 15 original illustrations in `assets/book-img/`): `bb`, `buhis`, `ann`, `as`, `nn20`, `mn12`, `tb`. Original book PDFs (7 files, ~11 MiB total) attached to GitHub Release `v1.0.0` with `PDF-SHA256SUMS.txt`.
- **Pali self-study & supplementary texts** (`data/study-and-misc.json`): 4 Pali self-study lessons, Daily Reflection (`anf`), and SA structural guide (`SA/S.htm`).
- **Provenance & Validation**: Per-sutta `source.raw_sha256` pointing to the 2026-12-30 verbatim archival capture, 6 Draft 2020-12 JSON Schemas (`schemas/`), `datapackage.json`, `SHA256SUMS.txt`, and offline CI validation (`scripts/validate.py`).
- **Third-party exclusions verified**: Strictly excludes `/ccc/`, `/d.htm`, `/video/`, `book/aps/`, `/pa/`, and `study/dic.php`.
